"""Dataset builder: one scenario's tables -> partitioned Parquet + per-scenario index and manifest.

Layout under ``root`` (docs/ids/02 §1, docs/ids/07 Frente C)::

    view=<view>/table=<table>/scenario=<scenario_id>/part-0.parquet   data (Parquet, zstd), hive partitions
    _index/scenario=<scenario_id>.json                                index: tables, paths, rows, SHA-256
    _index/scenario=<scenario_id>.json.manifest.json                  provenance sidecar (qra.metrics.provenance)
    schema.json                                                       columns, dtypes, units, observability

The view of a table comes from its name prefix: ``g0_*`` -> ``G0``, ``g1_*`` -> ``G1``, ``g2_*`` -> ``G2``,
``g3_*`` -> ``G3``, ``labels_*`` -> ``labels``, ``features_*`` -> ``features``. Identical input gives identical
bytes for every data file and for the index (Parquet carries no timestamp; the only time-stamped file is the
provenance sidecar, which is kept apart for that reason). ``scenario=`` is a directory, so a standard reader
(``pyarrow.dataset(..., partitioning="hive")``, ``pandas.read_parquet``) of a ``table=`` directory gets the
scenario as a ``scenario`` column. Every scenario of a table has the same Arrow schema: all-missing columns are
written with a canonical type (:func:`_canonical_type`), and a table whose schema differs from the one already
on disk for another scenario is refused.

The tree written by :func:`write_dataset` is the *Global/Oracle* product (docs/ids/02 §3): its ids are spec
hashes (:func:`qra.framework.spec.scenario_id`, which anyone can recompute from a published campaign), and its
index and sidecar hold the spec (attack condition included) and the row counts of the G0 tables. It is never
published as is: :func:`write_release` copies the observable views to a separate tree under salted opaque ids
(:func:`release_id`), with an index that carries only allowed metadata.
"""
from __future__ import annotations

import hashlib
import hmac
import json
import os
import re
from collections.abc import Callable, Mapping, Sequence
from pathlib import Path

import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

from ..metrics.provenance import canonical, file_sha256, sidecar_path, write_sidecar

SCHEMA_VERSION = "0.1.0"
INDEX_DIR = "_index"
PART_FILE = "part-0.parquet"
VIEW_PREFIXES = (("g0_", "G0"), ("g1_", "G1"), ("g2_", "G2"), ("g3_", "G3"),
                 ("labels_", "labels"), ("features_", "features"))
OBSERVABILITY = {"G0": "ground_truth", "G1": "controller_observable", "G2": "node_local",
                 "G3": "quantum_measurement", "labels": "label", "features": "derived_controller_observable"}
OBSERVABLE_VIEWS = ("G1", "G2", "G3", "features")
# longest suffix first: "_db_per_km" must not be read as "_km"
UNIT_SUFFIXES = (("_db_per_km", "dB/km"), ("_db_per_m", "dB/m"), ("_per_s", "1/s"), ("_prob", "probability"),
                 ("_frac", "fraction"), ("_ps", "ps"), ("_km", "km"), ("_hz", "Hz"), ("_m", "m"), ("_s", "s"))
PARQUET_OPTIONS = dict(compression="zstd", compression_level=3, use_dictionary=True, write_statistics=True,
                       version="2.6", data_page_version="1.0", store_schema=True, write_page_index=False)
_SAFE = re.compile(r"^[A-Za-z0-9_.-]+$")
TWIN_POLICIES = ("refuse", "one", "allow")


def view_of(table: str) -> str:
    """View of a table from its name prefix (raises ``ValueError`` for an unprefixed name)."""
    for prefix, view in VIEW_PREFIXES:
        if table.startswith(prefix):
            return view
    raise ValueError(f"table {table!r} has no view prefix; expected one of {[p for p, _ in VIEW_PREFIXES]}")


def unit_of(column: str) -> str | None:
    """Unit carried by a column-name suffix (``t_event_ps`` -> ``ps``), or ``None``."""
    for suffix, unit in UNIT_SUFFIXES:
        if column.endswith(suffix) and len(column) > len(suffix):
            return unit
    return None


def observability_of(table: str, column: str) -> str:
    """Observability class of a column: ``g0_*`` columns are ground truth wherever they sit."""
    return OBSERVABILITY["G0"] if column.startswith("g0_") else OBSERVABILITY[view_of(table)]


def _check_name(kind: str, name: str) -> None:
    if not _SAFE.match(str(name)):
        raise ValueError(f"{kind} {name!r} must match {_SAFE.pattern}")


def _norm_view(view: str) -> str:
    v = str(view)
    return v.upper() if v.lower() in ("g0", "g1", "g2", "g3") else v.lower()


def table_path(root: Path | str, scenario_id: str, table: str) -> Path:
    return Path(root) / f"view={view_of(table)}" / f"table={table}" / f"scenario={scenario_id}" / PART_FILE


def index_path(root: Path | str, scenario_id: str) -> Path:
    return Path(root) / INDEX_DIR / f"scenario={scenario_id}.json"


def _canonical_type(t: pa.DataType) -> pa.DataType:
    """Type written for a column whatever the scenario: an all-missing object column (Arrow ``null``) is a
    string column without values and ``large_string`` (pandas ``str``) is ``string``, also inside lists
    (``list<null>``, from lists that are all empty in this scenario, becomes ``list<string>``). List items are
    named ``element``, as Parquet stores them, so a frame's schema compares equal to the schema read back."""
    if pa.types.is_null(t) or pa.types.is_large_string(t):
        return pa.string()
    if pa.types.is_list(t) or pa.types.is_large_list(t):
        return pa.list_(pa.field("element", _canonical_type(t.value_type)))
    return t


def _arrow(df: pd.DataFrame) -> pa.Table:
    table = pa.Table.from_pandas(df.reset_index(drop=True), preserve_index=False)
    schema = pa.schema([f.with_type(_canonical_type(f.type)) for f in table.schema],
                       metadata=table.schema.metadata)
    # Arrow type equality ignores list item names: compare the printed types so ``item`` becomes ``element``
    return table if _types(schema) == _types(table.schema, canonical=False) else table.cast(schema)


def _types(schema: pa.Schema, canonical: bool = True) -> dict[str, str]:
    return {f.name: str(_canonical_type(f.type) if canonical else f.type) for f in schema}


def _check_schema(root: Path, scenario_id: str, name: str, schema: pa.Schema) -> None:
    """Refuse a table whose columns or Arrow types differ from those of another scenario already under
    ``root`` (one schema per table, so that a ``table=`` directory reads as one dataset)."""
    tdir = table_path(root, scenario_id, name).parent.parent
    own = f"scenario={scenario_id}"
    other = next((f for f in sorted(tdir.glob(f"scenario=*/{PART_FILE}")) if f.parent.name != own), None)
    if other is None:
        return
    have, want = _types(schema), _types(pq.read_schema(other))
    if have != want:
        diff = [(c, have.get(c), want.get(c)) for c in sorted(set(have) | set(want)) if have.get(c) != want.get(c)]
        raise ValueError(f"table {name!r} of scenario {scenario_id!r} does not match the schema of "
                         f"{other.parent.name} (column, this, existing): {diff}; give the producer fixed dtypes")


def _write_json(obj, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(obj, indent=2, sort_keys=True, default=str) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def _write_tables(root: Path, scenario_id: str, tables: Mapping[str, pd.DataFrame]) -> dict:
    """Write the tables of one scenario (every schema checked first, so a mismatch writes nothing), delete the
    tables of an earlier generation that are absent now, and return the index entries."""
    _check_name("scenario_id", scenario_id)
    arrow = {}
    for name in sorted(tables):
        _check_name("table", name)
        arrow[name] = _arrow(tables[name])
        _check_schema(root, scenario_id, name, arrow[name].schema)
    entries = {}
    for name, table in arrow.items():
        path = table_path(root, scenario_id, name)
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_name(path.name + ".tmp")
        pq.write_table(table, tmp, **PARQUET_OPTIONS)
        os.replace(tmp, path)
        entries[name] = {"view": view_of(name), "path": path.relative_to(root).as_posix(),
                         "n_rows": int(table.num_rows), "columns": [str(c) for c in tables[name].columns],
                         "sha256": file_sha256(path)}
    idx_file = index_path(root, scenario_id)
    if idx_file.exists():
        try:
            old = json.loads(idx_file.read_text(encoding="utf-8")).get("tables", {})
        except (OSError, json.JSONDecodeError):
            old = {}
        for name, entry in old.items():
            stale = root / entry["path"]
            if name not in entries and stale.exists():
                stale.unlink()
                if stale.parent.name.startswith("scenario=") and not any(stale.parent.iterdir()):
                    stale.parent.rmdir()
    return entries


def write_dataset(root: Path | str, scenario_id: str, tables: Mapping[str, pd.DataFrame], spec: dict,
                  extra: dict | None = None) -> dict:
    """Write every table of one scenario, then its index and its provenance sidecar; return the index.

    The index (``_index/scenario=<id>.json``) lists, per table, its view, relative path, row count, columns
    and the SHA-256 of the Parquet file, plus the SHA-256 of the canonical spec. It holds no timestamp, so two
    generations of the same scenario have byte-identical indexes. The sidecar written next to it by
    :func:`qra.metrics.provenance.write_sidecar` carries the content key, the spec, versions and the time.
    Tables of an earlier generation of this scenario that are absent now are deleted. A table whose Arrow
    schema differs from that of another scenario under ``root`` raises ``ValueError`` before anything is
    written. This tree is the Global/Oracle product; observable views are published with :func:`write_release`.
    """
    root = Path(root)
    entries = _write_tables(root, scenario_id, tables)
    idx_file = index_path(root, scenario_id)
    index = {"scenario_id": scenario_id, "schema_version": SCHEMA_VERSION,
             "spec_sha256": hashlib.sha256(canonical(spec).encode()).hexdigest(), "tables": entries}
    _write_json(index, idx_file)
    write_sidecar(idx_file, spec, {"scenario_id": scenario_id, "schema_version": SCHEMA_VERSION,
                                   **(extra or {})})
    return index


def _schema_entry(name: str, schema: pa.Schema) -> dict:
    view = view_of(name)
    cols = [{"name": f.name, "dtype": str(_canonical_type(f.type)), "unit": unit_of(f.name),
             "observability": observability_of(name, f.name)} for f in schema]
    return {"view": view, "observability": OBSERVABILITY[view], "columns": cols}


def write_schema(root: Path | str, tables: Mapping[str, pd.DataFrame] | None = None) -> dict:
    """Write ``schema.json``: per table its view, observability class and columns (name, Arrow dtype, unit
    parsed from the suffix, observability class). Without ``tables`` the schema is read from the Parquet files
    already under ``root`` (first scenario file of each table; all scenarios of a table share one schema)."""
    root = Path(root)
    schemas: dict[str, pa.Schema] = {}
    if tables is not None:
        for name, df in tables.items():
            schemas[name] = _arrow(df).schema
    else:
        for tdir in sorted(root.glob("view=*/table=*")):
            files = sorted(tdir.glob(f"scenario=*/{PART_FILE}"))
            if files:
                schemas[tdir.name.split("=", 1)[1]] = pq.read_schema(files[0])
    out = {"schema_version": SCHEMA_VERSION, "units": {u: s for s, u in UNIT_SUFFIXES},
           "tables": {name: _schema_entry(name, schemas[name]) for name in sorted(schemas)}}
    _write_json(out, root / "schema.json")
    return out


def _read_parquet(path: Path) -> pd.DataFrame:
    return pq.read_table(path).to_pandas()


def read_view(root: Path | str, view: str, table: str) -> pd.DataFrame:
    """Every scenario of one table, concatenated in scenario-id order, with a ``scenario_id`` column."""
    tdir = Path(root) / f"view={_norm_view(view)}" / f"table={table}"
    frames = []
    for f in sorted(tdir.glob(f"scenario=*/{PART_FILE}")):
        df = _read_parquet(f)
        if "scenario_id" not in df.columns:
            df.insert(0, "scenario_id", f.parent.name.split("=", 1)[1])
        frames.append(df)
    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()


def read_index(root: Path | str, scenario_id: str) -> dict:
    return json.loads(index_path(root, scenario_id).read_text(encoding="utf-8"))


def list_scenarios(root: Path | str) -> list[str]:
    """Scenario ids that have an index under ``root``, sorted."""
    files = (Path(root) / INDEX_DIR).glob("scenario=*.json")
    return sorted(p.name[len("scenario="):-len(".json")] for p in files if not p.name.endswith(".manifest.json"))


def read_table(root: Path | str, scenario_id: str, table: str) -> pd.DataFrame:
    """One table of one scenario."""
    return _read_parquet(table_path(root, scenario_id, table))


def read_scenario(root: Path | str, scenario_id: str) -> dict[str, pd.DataFrame]:
    """All tables of one scenario, as listed by its index."""
    root = Path(root)
    return {name: _read_parquet(root / e["path"]) for name, e in read_index(root, scenario_id)["tables"].items()}


def read_spec(root: Path | str, scenario_id: str) -> dict:
    """Spec of a scenario from its provenance sidecar (``{}`` without one, e.g. in a release tree)."""
    side = sidecar_path(index_path(root, scenario_id))
    if not side.exists():
        return {}
    spec = json.loads(side.read_text(encoding="utf-8")).get("spec", {})
    return dict(spec) if isinstance(spec, Mapping) else {}


# ---------------------------------------------------------------------------------------------
# Release (Controller-Observable product, docs/ids/02 §3)
# ---------------------------------------------------------------------------------------------
def release_id(scenario_id: str, salt: str | bytes) -> str:
    """Opaque id under which a scenario is published: 16 hex chars of HMAC-SHA256(``salt``, ``scenario_id``).

    Without the (secret, per-release) salt the id cannot be matched to an expanded campaign spec, unlike the
    spec hash :func:`qra.framework.spec.scenario_id`.
    """
    key = salt.encode("utf-8") if isinstance(salt, str) else bytes(salt)
    if not key:
        raise ValueError("release salt must not be empty")
    return hmac.new(key, str(scenario_id).encode("utf-8"), hashlib.sha256).hexdigest()[:16]


def write_release(src_root: Path | str, dst_root: Path | str, salt: str | bytes,
                  views: Sequence[str] = OBSERVABLE_VIEWS, splits: Mapping[str, str] | None = None,
                  metadata: Callable[[Mapping], dict] | None = None, twins: str = "refuse") -> dict[str, str]:
    """Copy the ``views`` of every scenario under ``src_root`` (a :func:`write_dataset` tree) to ``dst_root``
    under :func:`release_id` ids; return ``{scenario_id: release_id}`` (keep it private: it links back).

    The release tree has the same layout, without provenance sidecars. Its index holds, per scenario, the
    released tables (path, rows, columns, SHA-256) and ``metadata``: the allowed scenario metadata
    (``metadata(spec)``, by default :func:`qra.framework.validator.allowed_metadata`: topology family, n, load),
    the split group as an opaque id (``split_group``, from :func:`qra.framework.spec.split_group`) and the split
    when ``splits`` (keyed by source id) gives it. It never holds the spec, its hash, the source id or an entry
    for a table of another view (so no G0 row count). A ``scenario_id`` column is rewritten to the release id.
    G0 cannot be released; ``labels`` are released only when listed in ``views``; a released table that fails
    :func:`qra.framework.validator.check_no_ground_truth` or (against the scenario's own G0 tables)
    :func:`qra.framework.validator.check_truth_values` raises ``ValueError``.

    ``twins``: scenarios of one twin group (:func:`qra.framework.spec.twin_group`: same seed and simulation,
    other attack block) share the simulation seed and the traffic, so diffing two released twins gives which one
    is attacked, when the attack first acted and the attacker's uid. ``refuse`` (default) raises ``ValueError``
    when ``src_root`` holds twins, ``one`` releases one scenario per twin group (the one with the smallest
    release id, which depends on the secret salt), ``allow`` releases them all (an internal release only).
    """
    from . import validator  # validator imports this module
    from .spec import split_group, twin_group

    src_root, dst_root = Path(src_root), Path(dst_root)
    if src_root.resolve() == dst_root.resolve():
        raise ValueError("a release must be written to a tree of its own")
    views = {_norm_view(v) for v in views}
    if "G0" in views:
        raise ValueError("the ground-truth view G0 cannot be released")
    if twins not in TWIN_POLICIES:
        raise ValueError(f"unknown twins policy {twins!r}; expected one of {TWIN_POLICIES}")
    meta_of = metadata or validator.allowed_metadata
    sids = list_scenarios(src_root)
    groups: dict[str, list[str]] = {}
    for sid in sids:
        spec = read_spec(src_root, sid)
        if spec:
            groups.setdefault(twin_group(spec), []).append(sid)
    paired = [m for m in groups.values() if len(m) > 1]
    if paired and twins == "refuse":
        raise ValueError(f"{len(paired)} twin groups (same seed and simulation, other attack) in {src_root}, e.g. "
                         f"{paired[0][:4]}: released together they reveal the attack by diffing; pass twins='one' "
                         "(one scenario per group) or twins='allow' (internal release)")
    if twins == "one":
        dropped = {s for m in paired for s in sorted(m, key=lambda x: release_id(x, salt))[1:]}
        sids = [s for s in sids if s not in dropped]
    mapping = {}
    for sid in sids:
        rid = release_id(sid, salt)
        tables = {}
        for name, e in sorted(read_index(src_root, sid)["tables"].items()):
            if e["view"] not in views:
                continue
            df = _read_parquet(src_root / e["path"])
            if "scenario_id" in df.columns:
                df["scenario_id"] = rid
            tables[name] = df
        leak = validator.check_no_ground_truth(tables)
        if not leak.passed:
            raise ValueError(f"scenario {sid}: ground truth in released tables: {leak.detail}")
        private = {name: _read_parquet(src_root / e["path"]) for name, e in read_index(src_root, sid)["tables"].items()
                   if e["view"] in ("G0", "labels") and name not in tables}
        leak = validator.check_truth_values({**private, **tables})
        if not leak.passed:
            raise ValueError(f"scenario {sid}: ground-truth values in released tables: {leak.detail}")
        spec = read_spec(src_root, sid)
        meta = dict(meta_of(spec))
        if "seed" in spec:
            meta["split_group"] = release_id(split_group(spec), salt)
        if splits is not None and sid in splits:
            meta["split"] = str(splits[sid])
        entries = _write_tables(dst_root, rid, tables)
        _write_json({"scenario_id": rid, "schema_version": SCHEMA_VERSION, "release": True, "metadata": meta,
                     "tables": entries}, index_path(dst_root, rid))
        mapping[sid] = rid
    return mapping
