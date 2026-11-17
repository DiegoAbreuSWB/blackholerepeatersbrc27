"""Quality validator for IDS datasets (docs/ids/03 §4, docs/ids/05 §3, audit A7 findings L1-L4).

Scenario checks (:func:`validate_scenario`, on a dict of tables or on a scenario written by
:mod:`qra.framework.builder`):

* ``time_causality`` -- every G1/G2/G3 table has ``t_available_ps`` and, in every table with both columns,
  ``t_available_ps >= t_event_ps`` (a missing ``t_available_ps`` value is an unobserved row and is skipped);
* ``no_ground_truth_in_views`` -- no ground-truth or label column in G1/G2/G3/features
  (:func:`forbidden_columns`: ``g0_*`` in any case, ``seed``, truth-table columns, raw simulator node columns,
  :data:`qra.framework.labels.LABEL_COLUMNS` and names derived from them);
* ``no_ground_truth_values_in_views`` -- (needs the G0 tables) the same by value, whatever the column name
  (:func:`check_truth_values`): no column of G1/G2/G3/features holds only attacker uids or an attack-epoch
  bound, and no features column is a copy of a window label. A screen for blunt copies, not a proof: a leak
  hidden in a legitimate column (e.g. ``trust`` set apart for the attacker's rows only) is not detected;
* ``actions_inside_schedule`` -- every G0 ``SWAP`` with ``g0_executed`` happens at an attacker, inside its
  attack epoch ``[t_on_ps, t_off_ps)`` (from the G0 truth table);
* ``single_measurement_per_pair`` -- in G3, each ``pair_id`` and each request (one delivered pair per request)
  is measured at most once (a destructive measurement consumes the pair);
* ``split_columns`` -- *when* a labels/features table carries ``split`` / ``sampling_weight`` (the contracted
  producers do not: splits are assigned per campaign), one split per scenario and finite positive weights;
* ``file_integrity`` -- (on disk) each Parquet file still has the SHA-256 recorded in the index.

Campaign checks (:func:`validate_campaign`): ``attacker_uid_not_constant`` (no node uid is an attacker in
all, or significantly more than chance of, the attacked training scenarios), ``node_uid_permuted`` (the node
-> uid map is redrawn per scenario: no node keeps one uid more often than chance), ``split_groups_whole``
(scenarios of one split group -- same seed, docs/ids/04 §4 -- share one split), ``metadata_leakage`` (a
logistic regression on allowed metadata -- topology family, n, load, relative time and its bins -- predicts
the window label with cross-validated AUC, folds by split group, inside [0.4, 0.6] or not significantly
different from a circular-shift permutation null, :func:`metadata_leakage_check`) and, with a reference
generation, ``reproducible`` (same files, same SHA-256). Scenario metadata comes from the provenance sidecar
spec or, in a release tree (:func:`qra.framework.builder.write_release`), from the index ``metadata``.
"""
from __future__ import annotations

from collections import Counter
from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import binom

from ..metrics.provenance import file_sha256
from . import builder
from ._stats import fit_logistic, group_folds, predict_proba, roc_auc, standardize
from .attacks import TRUTH_COLUMNS
from .labels import LABEL_COLUMNS, NODE_COLUMNS, node_key

G0_PREFIX = "g0_"
# columns that would hand the label to a model: allowed in G0 and label tables only (compared in lower case)
FORBIDDEN_IN_VIEWS = frozenset({"seed", "is_attacker", *NODE_COLUMNS,
                                *(c for c in TRUTH_COLUMNS if c not in ("scenario_id", "node_uid"))})
OBSERVED_VIEWS = ("G1", "G2", "G3")   # views whose rows must say when the observer has them
SPLIT_REQUIRED_VIEWS = ("labels", "features")
SPLIT_COLUMNS = ("split", "sampling_weight")
VALID_SPLITS = ("train", "val", "test")
LEAKAGE_BAND = (0.4, 0.6)
LEAKAGE_PERMUTATIONS = 99
LEAKAGE_ALPHA = 0.01
# below this many split groups an out-of-band AUC is inconclusive: with a time-stationary prior, epochs clipped
# at the run's ends coincide by chance more often than any permutation of the data reproduces (Monte Carlo of the
# smoke design: false alarms 0.23 at 2 seeds, 0.08 at 4, 0.025 at 8, 0/40 at 10, 1/30 at 20)
MIN_LEAK_GROUPS = 10
MIN_LEAK_ROWS = 5         # rows per class (or values) before a value screen may call a column a copy
LABEL_COLUMN = "attack_active"
TIME_COLUMN = "relative_time"
TIME_BINS = 10
UID_ALPHA = 1e-3
UID_SHARE = 0.75   # attacker-uid share that fails when the node count is unknown
# (path in the resolved spec, metadata name): what an operator may know about a scenario (docs/ids/03 §4.6)
ALLOWED_METADATA = ((("topology", "family"), "topology_family"), (("topology", "n"), "n_nodes"),
                    (("traffic", "rate_per_s"), "load_per_s"), (("topology_family",), "topology_family"),
                    (("n_nodes",), "n_nodes"), (("load",), "load_per_s"))


@dataclass(frozen=True)
class Check:
    name: str
    passed: bool
    detail: str = ""


def _views(tables: Mapping[str, pd.DataFrame]) -> dict[str, str]:
    return {name: builder.view_of(name) for name in tables}


# ---------------------------------------------------------------------------------------------
# Scenario checks
# ---------------------------------------------------------------------------------------------
def forbidden_columns(columns: Iterable) -> list[str]:
    """Columns that must not appear in an observable view or be a model input: ``g0_*`` (any case), ``seed``,
    the truth-table columns of :data:`qra.framework.attacks.TRUTH_COLUMNS` (except ``scenario_id`` and
    ``node_uid``), raw simulator node columns, the label columns and names derived from them (``<label>_*``)."""
    out = []
    for c in map(str, columns):
        low = c.lower()
        if (low.startswith(G0_PREFIX) or low in FORBIDDEN_IN_VIEWS or low in LABEL_COLUMNS
                or any(low.startswith(f"{lab}_") for lab in LABEL_COLUMNS)):
            out.append(c)
    return out


def check_time_causality(tables: Mapping[str, pd.DataFrame]) -> Check:
    bad, seen = [], 0
    for name, df in tables.items():
        if builder.view_of(name) in OBSERVED_VIEWS and "t_available_ps" not in df.columns:
            bad.append(f"{name}: no t_available_ps column")
            continue
        if not {"t_event_ps", "t_available_ps"} <= set(df.columns):
            continue
        seen += 1
        ev = pd.to_numeric(df["t_event_ps"], errors="coerce")
        av = pd.to_numeric(df["t_available_ps"], errors="coerce")
        n = int(((av < ev) & av.notna() & ev.notna()).sum())
        if n:
            bad.append(f"{name}: {n} rows with t_available_ps < t_event_ps")
    if bad:
        return Check("time_causality", False, "; ".join(bad))
    return Check("time_causality", True, f"{seen} timed tables" if seen else "skipped: no timed table")


def check_no_ground_truth(tables: Mapping[str, pd.DataFrame]) -> Check:
    bad = []
    for name, view in _views(tables).items():
        if view not in builder.OBSERVABLE_VIEWS:
            continue
        cols = forbidden_columns(tables[name].columns)
        if cols:
            bad.append(f"{name}: {cols}")
    return Check("no_ground_truth_in_views", not bad, "; ".join(bad) if bad else "")


def _is_text(s: pd.Series) -> bool:
    return s.dtype == object or pd.api.types.is_string_dtype(s.dtype)


def _label_copies(feats: pd.DataFrame, labels: pd.DataFrame, min_rows: int) -> list[str]:
    """Columns of a window features table equal to a binary window label (or its complement) on every
    window, joined on ``window_id``, when the label has at least ``min_rows`` windows of each class."""
    if "window_id" not in feats.columns or "window_id" not in labels.columns:
        return []
    lab_cols = [c for c in labels.columns if c.lower() in LABEL_COLUMNS]
    m = feats.merge(labels[["window_id", *lab_cols]], on="window_id", how="inner", suffixes=("", "__label"))
    out = []
    for lc in lab_cols:
        y = pd.to_numeric(m[lc + "__label" if lc in feats.columns else lc], errors="coerce")
        if y.isna().any() or not y.isin((0, 1)).all() or min(int(y.sum()), int((1 - y).sum())) < min_rows:
            continue
        for c in feats.columns:
            if c == "window_id":
                continue
            v = None if _is_text(m[c]) else pd.to_numeric(m[c], errors="coerce")
            if v is not None and v.notna().all() and (v.eq(y).all() or v.eq(1 - y).all()):
                out.append(f"{c} = {lc}")
    return out


def check_truth_values(tables: Mapping[str, pd.DataFrame], min_rows: int = MIN_LEAK_ROWS) -> Check:
    """Value screen of the observable views against the G0 truth of the same scenario (any column name):

    * a column whose values (at least ``min_rows``) are all attacker uids (it singles the attackers out);
    * a column holding an attack-epoch bound ``t_on_ps`` / ``t_off_ps`` of the truth table (bounds that are
      also the time of a G0 event, e.g. an epoch clipped to the last request, are not evidence and are skipped);
    * a window features table column equal to a binary window label of the same width (or its complement),
      with at least ``min_rows`` windows of each class (:func:`_label_copies`).

    Skipped without a G0 truth table. Blunt copies only: see the module docstring."""
    truths = _g0_with(tables, {"is_attacker"}) + _g0_with(tables, {"t_on_ps", "t_off_ps"})
    if not truths:
        return Check("no_ground_truth_values_in_views", True, "skipped: no G0 truth table")
    attackers = {str(u) for u in (attacker_uids(tables) or set())}
    event_times = set()
    for df in _g0_with(tables, {"t_ps"}):
        event_times |= set(pd.to_numeric(df["t_ps"], errors="coerce").dropna().astype("int64").tolist())
    bounds = set()
    for t in truths:
        for c in ("t_on_ps", "t_off_ps"):
            if c in t.columns:
                bounds |= {int(v) for v in pd.to_numeric(t[c], errors="coerce").dropna()}
    bounds -= event_times | {0}
    labels = {n[len("labels_"):]: df for n, df in tables.items() if builder.view_of(n) == "labels"}
    bad = []
    for name, df in tables.items():
        if builder.view_of(name) not in builder.OBSERVABLE_VIEWS:
            continue
        for c in df.columns:
            col = df[c].dropna()
            if not len(col):
                continue
            if attackers and _is_text(col) and len(col) >= min_rows and set(col.astype(str)) <= attackers:
                bad.append(f"{name}.{c}: only attacker uids")
            elif bounds and pd.api.types.is_numeric_dtype(col) and not pd.api.types.is_bool_dtype(col):
                v = pd.to_numeric(col, errors="coerce").to_numpy(dtype=float, na_value=np.nan)
                hit = bounds & set(v[np.isfinite(v)].astype("int64").tolist())
                if hit:
                    bad.append(f"{name}.{c}: attack-epoch bound {sorted(hit)[:3]}")
        if builder.view_of(name) == "features":
            base = name[len("features_"):].split("__", 1)[0]       # window_100ms__d0_l0_b0 -> window_100ms
            if base in labels:
                bad += [f"{name}: {x}" for x in _label_copies(df, labels[base], min_rows)]
    return Check("no_ground_truth_values_in_views", not bad, "; ".join(bad[:20]))


def _g0_with(tables: Mapping[str, pd.DataFrame], cols: set) -> list[pd.DataFrame]:
    return [df for name, df in tables.items() if builder.view_of(name) == "G0" and cols <= set(df.columns)]


def _node_col(df: pd.DataFrame) -> str | None:
    return next((c for c in NODE_COLUMNS if c in df.columns), None)


def _is_true(v) -> bool:
    return v is not None and not (isinstance(v, float) and np.isnan(v)) and v is not pd.NA and bool(v)


def _epochs(truth: pd.DataFrame, umap: dict) -> dict:
    """Attacker node key -> list of [t_on, t_off) epochs (missing bound = unbounded). A truth table keyed by
    ``node_uid`` only is mapped back to simulator nodes through ``umap`` (node -> uid)."""
    col = _node_col(truth)
    inverse = {u: n for n, u in umap.items()}
    out: dict = {}
    for _, row in truth.iterrows():
        if "is_attacker" in truth.columns and not _is_true(row["is_attacker"]):
            continue
        on, off = row.get("t_on_ps"), row.get("t_off_ps")
        on = -np.inf if on is None or pd.isna(on) else float(on)
        off = np.inf if off is None or pd.isna(off) else float(off)
        if col is not None:
            key = node_key(row[col])
        elif "node_uid" in truth.columns:
            key = inverse.get(row["node_uid"])
        else:
            key = None
        out.setdefault(key, []).append((on, off))
    return out


def check_actions_in_schedule(tables: Mapping[str, pd.DataFrame]) -> Check:
    events = [df for df in _g0_with(tables, {"g0_executed"}) if "t_ps" in df.columns or "t_event_ps" in df.columns]
    executed = []
    for df in events:
        tcol = "t_ps" if "t_ps" in df.columns else "t_event_ps"
        sel = df[df["g0_executed"].eq(True)]
        ncol = "node" if "node" in sel.columns else None
        executed += [(node_key(r[ncol]) if ncol else None, float(r[tcol])) for _, r in sel.iterrows()]
    if not executed:
        return Check("actions_inside_schedule", True, "no executed action")
    truths = _g0_with(tables, {"t_on_ps", "t_off_ps"})
    if not truths:
        return Check("actions_inside_schedule", False, f"{len(executed)} executed actions but no attack schedule")
    umap = node_uid_map(tables)
    epochs: dict = {}
    for t in truths:
        for k, v in _epochs(t, umap).items():
            epochs.setdefault(k, []).extend(v)
    by_node = not (None in epochs or any(n is None for n, _ in executed))
    bad = []
    for node, t in executed:
        spans = epochs.get(node, []) if by_node else [s for v in epochs.values() for s in v]
        if not any(on <= t < off for on, off in spans):
            bad.append(f"{node}@{int(t)}")
    detail = f"{len(bad)}/{len(executed)} executed actions outside the attack schedule"
    if bad:
        detail += ": " + ", ".join(bad[:10])
    return Check("actions_inside_schedule", not bad, detail + ("" if by_node else " (not matched by node)"))


def check_single_measurement(tables: Mapping[str, pd.DataFrame]) -> Check:
    """A G3 measurement is destructive: each ``pair_id`` and each request (the exporter delivers and samples at
    most one pair per request) appears at most once among the measurement rows of a scenario."""
    bad, n = [], 0
    for name, view in _views(tables).items():
        if view != "G3":
            continue
        df = tables[name]
        n += len(df)
        for key in ("pair_id", "request_id"):
            if key in df.columns:
                vals = df[key].dropna()
                dup = sorted(set(vals[vals.duplicated()].tolist()), key=str)
                if dup:
                    bad.append(f"{name}: {key} measured more than once: {dup[:10]}")
    return Check("single_measurement_per_pair", not bad, "; ".join(bad) if bad else f"{n} measurements")


def check_split_columns(tables: Mapping[str, pd.DataFrame], required: bool = False) -> Check:
    """``split`` / ``sampling_weight`` in labels/features tables: optional (``required=False``; the contracted
    producers do not write them, splits are assigned per campaign by split group), but when present the split
    is one known value per scenario and the weights are finite and positive."""
    bad, seen = [], 0
    for name, view in _views(tables).items():
        if view not in SPLIT_REQUIRED_VIEWS:
            continue
        df = tables[name]
        missing = [c for c in SPLIT_COLUMNS if c not in df.columns]
        if missing and required:
            bad.append(f"{name}: missing {missing}")
        if "split" in df.columns:
            seen += 1
            splits = set(df["split"].dropna().astype(str))
            if df["split"].isna().any() or len(splits) > 1:
                bad.append(f"{name}: split must be one value per scenario, got {sorted(splits)}")
            elif splits and not all(s in VALID_SPLITS or s.startswith("ood") for s in splits):
                bad.append(f"{name}: unknown split {sorted(splits)}")
        if "sampling_weight" in df.columns:
            seen += 1
            w = pd.to_numeric(df["sampling_weight"], errors="coerce")
            if not (np.isfinite(w) & (w > 0)).all():
                bad.append(f"{name}: sampling_weight must be finite and > 0")
    if bad:
        return Check("split_columns", False, "; ".join(bad))
    return Check("split_columns", True, "" if seen else "no split columns (split assigned per campaign)")


def check_file_integrity(root: Path | str, scenario_id: str) -> Check:
    root = Path(root)
    bad = []
    for name, e in builder.read_index(root, scenario_id)["tables"].items():
        f = root / e["path"]
        if not f.exists():
            bad.append(f"{name}: missing")
        elif file_sha256(f) != e["sha256"]:
            bad.append(f"{name}: SHA-256 differs from the index")
    return Check("file_integrity", not bad, "; ".join(bad))


def _locate(path: Path, scenario_id: str | None) -> tuple[Path, str]:
    """(dataset root, scenario id) of an on-disk scenario: an index file ``_index/scenario=<id>.json``, a
    partition directory ``view=*/table=*/scenario=<id>`` (or a file in it), a dataset root plus
    ``scenario_id``, or a dataset root that holds exactly one scenario."""
    if path.is_file() and path.parent.name == builder.INDEX_DIR:
        return path.parent.parent, path.name[len("scenario="):-len(".json")]
    part = path.parent if path.is_file() else path
    if part.name.startswith("scenario=") and part.parent.name.startswith("table="):
        sid = part.name.split("=", 1)[1]
        if scenario_id is not None and scenario_id != sid:
            raise ValueError(f"{path} is scenario {sid!r}, not {scenario_id!r}")
        return part.parent.parent.parent, sid
    if path.is_dir():
        if scenario_id is not None:
            return path, scenario_id
        sids = builder.list_scenarios(path)
        if len(sids) == 1:
            return path, sids[0]
        if sids:
            raise ValueError(f"{path} holds {len(sids)} scenarios: give a scenario_id")
        raise ValueError(f"{path} has no scenario index: give a dataset root, an index file or a "
                         "view=*/table=*/scenario=<id> directory")
    raise ValueError("give a dict of tables, an index file, a scenario partition directory or a dataset root")


def validate_scenario(source: Mapping[str, pd.DataFrame] | Path | str, scenario_id: str | None = None
                      ) -> list[Check]:
    """Scenario checks on a dict of tables or on a scenario on disk: its index file
    (``_index/scenario=<id>.json``), any of its partition directories (``view=*/table=*/scenario=<id>``), a
    dataset root plus ``scenario_id``, or a dataset root holding one scenario. Reading from disk adds
    ``file_integrity``."""
    checks = []
    if isinstance(source, Mapping):
        tables = source
    else:
        root, scenario_id = _locate(Path(source), scenario_id)
        checks.append(check_file_integrity(root, scenario_id))
        tables = builder.read_scenario(root, scenario_id)
    return [check_time_causality(tables), check_no_ground_truth(tables), check_truth_values(tables),
            check_actions_in_schedule(tables), check_single_measurement(tables), check_split_columns(tables),
            *checks]


# ---------------------------------------------------------------------------------------------
# Campaign checks
# ---------------------------------------------------------------------------------------------
def scenario_split(tables: Mapping[str, pd.DataFrame]) -> str | None:
    """The split of a scenario, from any table with a ``split`` column (``None`` if none)."""
    for df in tables.values():
        if "split" in df.columns and df["split"].notna().any():
            return str(df["split"].dropna().iloc[0])
    return None


def node_uid_map(tables: Mapping[str, pd.DataFrame]) -> dict:
    """Simulator node -> exported uid, from the largest G0 table holding both (e.g. the exporter's node map)."""
    cands = [df for df in _g0_with(tables, {"node_uid"}) if _node_col(df) is not None]
    if not cands:
        return {}
    df = max(cands, key=len)
    return {node_key(n): u for n, u in zip(df[_node_col(df)], df["node_uid"]) if not pd.isna(u)}


def attacker_uids(tables: Mapping[str, pd.DataFrame]) -> set | None:
    """Uids of the attackers of a scenario (``None`` when the scenario has no G0 truth table)."""
    truths = _g0_with(tables, {"is_attacker"})
    if not truths:
        return None
    umap = node_uid_map(tables)
    out = set()
    for t in truths:
        att = t[t["is_attacker"].eq(True)]
        if "node_uid" in att.columns:
            out |= set(att["node_uid"].dropna())
        elif (col := _node_col(att)) is not None:
            out |= {umap.get(node_key(n), node_key(n)) for n in att[col]}
    return out


def _top(counts: Counter) -> tuple:
    """(item, count) of the most frequent item, ties broken by the item's text (deterministic)."""
    return min(counts.items(), key=lambda kv: (-kv[1], str(kv[0])))


def check_attacker_uids(attackers: Mapping[str, set], splits: Mapping[str, str | None] | None = None,
                        n_nodes: Mapping[str, int] | None = None, alpha: float = UID_ALPHA) -> Check:
    """No uid may be predictive of the attacker across the attacked (training, when splits are known)
    scenarios. Fails when a uid is an attacker in all of them or, with the node count of every scenario
    (``n_nodes``), when its count is improbable under uniform uids: ``n * P(Binomial(m, p) >= count) < alpha``
    with ``m`` scenarios, ``p`` the mean attacker fraction and ``n`` the largest node count (union bound over
    uids). Without node counts, a share of at least :data:`UID_SHARE` fails."""
    pool = {s: a for s, a in attackers.items() if a}
    if splits and sum(splits.get(s) == "train" for s in pool) >= 2:
        pool = {s: a for s, a in pool.items() if splits.get(s) == "train"}
    m = len(pool)
    if m < 2:
        return Check("attacker_uid_not_constant", True, f"skipped: {m} attacked scenario(s)")
    uid, top = _top(Counter(u for a in pool.values() for u in set(a)))
    detail = f"{m} attacked scenarios; most frequent attacker uid {uid!s} in {top}"
    if n_nodes is not None and all(n_nodes.get(s) for s in pool):
        p = float(np.mean([len(pool[s]) / n_nodes[s] for s in pool]))
        pval = min(1.0, max(n_nodes[s] for s in pool) * float(binom.sf(top - 1, m, p)))
        detail += f" (chance p={p:.3f}, corrected p-value {pval:.2g})"
        bad = top == m or pval < alpha
    else:
        bad = top == m or top / m >= UID_SHARE
    return Check("attacker_uid_not_constant", not bad, detail)


def check_uid_permutation(maps: Mapping[str, dict], alpha: float = UID_ALPHA) -> Check:
    """The node -> uid map must be redrawn per scenario. Fails when every node present in two or more
    scenarios keeps the same uid in all of them, or when some node keeps one uid more often than chance:
    with uniform uids among ``n`` (mean map size), ``n * P(Binomial(c, 1/n) >= top)`` for a node seen in ``c``
    scenarios with ``top`` times its most frequent uid, times the number of shared nodes, is below ``alpha``."""
    pool = [m for m in maps.values() if m]
    seen: dict = {}
    for m in pool:
        for node, uid in m.items():
            seen.setdefault(node, Counter())[uid] += 1
    shared = {n: c for n, c in seen.items() if sum(c.values()) >= 2}
    if not shared:
        return Check("node_uid_permuted", True, f"skipped: no node shared by two of {len(pool)} node maps")
    constant = sum(len(c) == 1 for c in shared.values())
    n = float(np.mean([len(m) for m in pool]))
    pvals = {node: min(1.0, n * len(shared) * float(binom.sf(_top(c)[1] - 1, sum(c.values()), 1.0 / n)))
             for node, c in shared.items()}
    worst = min(pvals, key=lambda k: (pvals[k], str(k)))
    bad = constant == len(shared) or pvals[worst] < alpha
    return Check("node_uid_permuted", not bad,
                 f"{constant}/{len(shared)} shared nodes keep one uid across {len(pool)} scenarios; most sticky "
                 f"node {worst!s}: uid {_top(shared[worst])[0]!s} in {_top(shared[worst])[1]}/"
                 f"{sum(shared[worst].values())} (corrected p-value {pvals[worst]:.2g})")


def check_split_groups(groups: Mapping[str, str | None], splits: Mapping[str, str | None]) -> Check:
    """Scenarios of one split group (same seed: same traffic, attacker placement and schedule, docs/ids/04 §4)
    must all be in one split."""
    by_group: dict = {}
    for sid, g in groups.items():
        if g is not None and splits.get(sid) is not None:
            by_group.setdefault(g, set()).add(str(splits[sid]))
    mixed = {g: sorted(s) for g, s in by_group.items() if len(s) > 1}
    if not by_group:
        return Check("split_groups_whole", True, "skipped: no scenario with both a split group and a split")
    detail = f"{len(mixed)}/{len(by_group)} split groups span several splits"
    if mixed:
        detail += ": " + ", ".join(f"{g} {s}" for g, s in sorted(mixed.items(), key=str)[:10])
    return Check("split_groups_whole", not mixed, detail)


def allowed_metadata(spec: Mapping) -> dict:
    """Scenario metadata an operator may know (topology family, n, load), read from a resolved spec."""
    out = {}
    for path, name in ALLOWED_METADATA:
        if name in out:
            continue
        d = spec
        for k in path:
            d = d.get(k) if isinstance(d, Mapping) else None
        if d is not None and not isinstance(d, (Mapping, list)):
            out[name] = d
    return out


def _leakage_design(frame: pd.DataFrame, feature_cols: list[str], time_col: str, time_bins: int) -> np.ndarray:
    """Design matrix: text columns one-hot, and ``time_col`` also as ``time_bins`` equal-width bins of [0, 1]
    (one-hot), so that a non-monotone time prior (e.g. attacks only mid-run) is visible to a linear model."""
    X = frame[list(feature_cols)].copy()
    if time_col in X.columns and time_bins > 1:
        t = pd.to_numeric(X[time_col], errors="coerce").to_numpy(dtype=float)
        b = np.clip(np.floor(t * time_bins), 0, time_bins - 1)
        X[f"{time_col}_bin"] = pd.Series([None if np.isnan(v) else f"b{int(v)}" for v in b], index=X.index,
                                         dtype=object)
    return pd.get_dummies(X, dtype=float).fillna(0.0).to_numpy(dtype=float)


def _fold_aucs(X: np.ndarray, y: np.ndarray, folds, l2: float) -> list[float]:
    aucs = []
    for tr, te in folds:
        if not y[te].any() or y[te].all() or not y[tr].any() or y[tr].all():
            continue
        Z, mu, sd = standardize(X[tr])
        model = fit_logistic(Z, y[tr], l2=l2)
        aucs.append(roc_auc(y[te], predict_proba(model, standardize(X[te], mu, sd)[0])))
    return aucs


def _null_frame(frame: pd.DataFrame, units: np.ndarray, groups: np.ndarray, label_col: str, unit_cols: list[str],
                rng: np.random.Generator) -> pd.DataFrame:
    """One draw of the permutation null. Per split group, one offset fraction ``phi ~ U[0, 1)``: the label
    sequence of each of its units is rotated by ``phi`` of its length (keeps every unit's prevalence and
    autocorrelation and the alignment of the units of one group, which share one attack epoch; breaks the
    alignment with time and every row-level column), and the unit-level columns (``unit_cols``) are permuted
    among the units of the group (breaks the link of scenario metadata with prevalence; keeps the group's
    composition). ``frame`` rows are in time order within each unit."""
    out = frame.copy()
    y = frame[label_col].to_numpy()
    new_y = y.copy()
    uniq = list(dict.fromkeys(units.tolist()))
    pos = {u: np.flatnonzero(units == u) for u in uniq}
    by_group: dict = {}
    for u in uniq:
        by_group.setdefault(groups[pos[u][0]], []).append(u)
    donor = {}
    for members in by_group.values():
        phi = rng.random()
        for u in members:
            idx = pos[u]
            new_y[idx] = np.roll(y[idx], int(phi * len(idx)))
        donor.update(zip(members, (members[i] for i in rng.permutation(len(members)))))
    out[label_col] = new_y
    key = pd.Series(units, index=frame.index)
    for c in unit_cols:
        value = {u: frame[c].iloc[pos[u][0]] for u in uniq}
        out[c] = key.map({u: value[donor[u]] for u in uniq}).astype(frame[c].dtype)
    return out


def metadata_leakage_check(frame: pd.DataFrame, label_col: str, feature_cols: list[str],
                           group_col: str = "scenario_id", k: int = 5, seed: int = 0,
                           band: tuple[float, float] = LEAKAGE_BAND, l2: float = 1e-3,
                           time_col: str = TIME_COLUMN, time_bins: int = TIME_BINS,
                           n_permutations: int = LEAKAGE_PERMUTATIONS, alpha: float = LEAKAGE_ALPHA,
                           unit_col: str = "scenario_id", min_groups: int = MIN_LEAK_GROUPS) -> Check:
    """Cross-validated AUC (folds by ``group_col``) of a logistic regression on ``feature_cols`` only.

    Text columns are one-hot encoded, numeric ones standardised on each training fold; ``time_col`` (relative
    time in [0, 1]) is used both linearly and as ``time_bins`` one-hot bins (:func:`_leakage_design`). The AUC
    is the mean of the per-fold AUCs, not the AUC of the pooled out-of-fold scores: pooling compares
    predictions of models fitted on different folds, and a fold's intercept is anti-correlated with its own
    held-out prevalence, which biases a pure-noise check below 0.5 when prevalence varies between scenarios.

    With few split groups this AUC is very noisy (with 2 groups, a time-stationary activity prior gives AUCs
    from 0.04 to 0.96), so a fixed band alone is not calibrated. The check passes when the AUC lies in ``band``
    (a deviation too small to matter); otherwise it runs a permutation test of ``|AUC - 0.5|`` on the same folds
    (:func:`_null_frame`; units are ``unit_col`` -- else ``group_col`` -- with rows in ``time_col`` order) and
    fails only when the permutation p-value ``(1 + #{null >= observed}) / (1 + n_permutations)`` is at most
    ``alpha``: a false alarm rate of at most ``alpha`` when the label does not depend on the features. The test
    stops as soon as passing is certain. With fewer than ``min_groups`` split groups an out-of-band AUC passes as
    *inconclusive* (:data:`MIN_LEAK_GROUPS`: the rotation null does not reproduce epochs clipped at the run's
    ends, which make a few groups agree by chance). ``n_permutations=0`` uses the band alone.

    The power is that of the number of independent attack epochs (one per split group): with 20 groups a mild
    time prior (``attacks.random_schedule(model="onset_range")``) was flagged in 1 of 10 Monte Carlo campaigns.
    """
    ucol = unit_col if unit_col in frame.columns else group_col
    sort_cols = [ucol, time_col] if time_col in frame.columns else [ucol]
    frame = frame.sort_values(sort_cols, kind="stable").reset_index(drop=True)   # rotations need time order
    y = frame[label_col].astype(bool).to_numpy()
    if y.all() or not y.any():
        return Check("metadata_leakage", True, "skipped: single-class label")
    groups = frame[group_col].to_numpy()
    if len(set(groups.tolist())) < 2:
        return Check("metadata_leakage", True, "skipped: fewer than two scenarios")
    X = _leakage_design(frame, feature_cols, time_col, time_bins)
    folds = group_folds(groups, k, seed)
    aucs = _fold_aucs(X, y, folds, l2)
    if not aucs:
        return Check("metadata_leakage", True, "skipped: no fold with both classes")
    auc = float(np.mean(aucs))
    lo, hi = band
    in_band = bool(lo <= auc <= hi)
    detail = (f"cross-validated AUC {auc:.3f} (folds {min(aucs):.3f}-{max(aucs):.3f}) on {list(feature_cols)} "
              f"(band [{lo}, {hi}], n={len(y)}, {len(aucs)} folds by {group_col}")
    if in_band or n_permutations <= 0:
        return Check("metadata_leakage", in_band, detail + ")")
    n_groups = len(set(groups.tolist()))
    if n_groups < min_groups:
        return Check("metadata_leakage", True, detail + f"; inconclusive: {n_groups} split groups, a verdict needs "
                                                        f"at least {min_groups})")
    base = frame.assign(**{label_col: y})
    units = frame[ucol].to_numpy()
    unit_cols = [c for c in feature_cols
                 if c != time_col and frame.groupby(ucol)[c].nunique(dropna=False).le(1).all()]
    rng = np.random.default_rng(seed)
    stat = abs(auc - 0.5) - 1e-12
    null, exceed = [], 0
    for _ in range(int(n_permutations)):
        nf = _null_frame(base, units, groups, label_col, unit_cols, rng)
        a = _fold_aucs(_leakage_design(nf, feature_cols, time_col, time_bins), nf[label_col].to_numpy(), folds, l2)
        if not a:
            continue
        null.append(float(np.mean(a)))
        exceed += abs(null[-1] - 0.5) >= stat
        if (1 + exceed) / (1 + n_permutations) > alpha:
            break
    if not null:
        return Check("metadata_leakage", True, detail + "; skipped permutation test: no draw with both classes)")
    pval = (1 + exceed) / (1 + len(null))
    q05, q95 = np.quantile(null, [0.05, 0.95])
    stopped = " (stopped: pass certain)" if len(null) < n_permutations else ""
    detail += (f"; permutation null over {len(null)} draws{stopped}: 90% [{q05:.3f}, {q95:.3f}], "
               f"p={pval:.3g}, alpha {alpha})")
    return Check("metadata_leakage", bool(pval > alpha), detail)


def scenario_metadata(root: Path | str, scenario_id: str) -> tuple[dict, str | None, str | None]:
    """(allowed metadata, split group, split) of a scenario on disk: from the sidecar spec
    (:func:`allowed_metadata`, :func:`qra.framework.spec.split_group`) or, in a release tree, from the index
    ``metadata``. Missing values are ``None``."""
    from .spec import split_group

    spec = builder.read_spec(root, scenario_id)
    meta = dict(builder.read_index(root, scenario_id).get("metadata") or {})
    group = meta.pop("split_group", None)
    split = meta.pop("split", None)
    if spec:
        meta = {**meta, **allowed_metadata(spec)}
        if group is None and "seed" in spec:
            group = split_group(spec)
    return meta, group, split


def leakage_frame(root: Path | str, label_col: str = LABEL_COLUMN) -> pd.DataFrame:
    """One row per labelled window: allowed scenario metadata + relative time + label, with the
    ``scenario_id`` and ``split_group`` (the scenario id when unknown) of the row."""
    root = Path(root)
    rows = []
    for sid in builder.list_scenarios(root):
        meta, group, _ = scenario_metadata(root, sid)
        tables = builder.read_index(root, sid)["tables"]
        name = next((n for n, e in sorted(tables.items()) if e["view"] == "labels" and label_col in e["columns"]),
                    None)
        if name is None:
            continue
        lab = builder.read_table(root, sid, name)
        tcol = "t_decision_ps" if "t_decision_ps" in lab.columns else "t_end_ps"
        t = pd.to_numeric(lab[tcol]).astype(float)
        horizon = float(pd.to_numeric(lab["t_end_ps"]).max()) if "t_end_ps" in lab.columns else float(t.max())
        df = pd.DataFrame({"scenario_id": sid, "split_group": str(group if group is not None else sid),
                           TIME_COLUMN: t / horizon if horizon > 0 else 0.0,
                           label_col: lab[label_col].astype(bool).to_numpy()})
        for k, v in meta.items():
            df[k] = v
        rows.append(df)
    return pd.concat(rows, ignore_index=True) if rows else pd.DataFrame()


def compare_generations(root_a: Path | str, root_b: Path | str, scenario_id: str) -> Check:
    """Reproducibility hook: two generations of one scenario must list the same files with the same SHA-256
    (hashes recomputed from the files, not read from the indexes)."""
    hashes = []
    for root in (Path(root_a), Path(root_b)):
        if not builder.index_path(root, scenario_id).exists():
            return Check("reproducible", False, f"{scenario_id}: no index under {root}")
        idx = builder.read_index(root, scenario_id)
        h = {"_index": file_sha256(builder.index_path(root, scenario_id))}
        for name, e in idx["tables"].items():
            f = root / e["path"]
            h[name] = file_sha256(f) if f.exists() else None
        hashes.append(h)
    a, b = hashes
    diff = sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k) or a.get(k) is None)
    return Check("reproducible", not diff, f"{scenario_id}: " + (f"differs in {diff}" if diff else
                                                                f"{len(a)} files identical"))


def validate_campaign(root: Path | str, reference_root: Path | str | None = None,
                      label_col: str = LABEL_COLUMN, band: tuple[float, float] = LEAKAGE_BAND,
                      k: int = 5, seed: int = 0, n_permutations: int = LEAKAGE_PERMUTATIONS) -> pd.DataFrame:
    """All scenario checks for every scenario under ``root`` plus the campaign checks.

    Returns a DataFrame with columns ``scope`` (scenario id or ``campaign``), ``name``, ``passed``, ``detail``.
    With ``reference_root`` (another generation of the same campaign), scenarios present in both are compared
    file by file.
    """
    root = Path(root)
    rows, attackers, maps, splits, groups = [], {}, {}, {}, {}
    sids = builder.list_scenarios(root)
    for sid in sids:
        for c in validate_scenario(root, sid):
            rows.append(dict(scope=sid, name=c.name, passed=c.passed, detail=c.detail))
        tables = builder.read_scenario(root, sid)
        att = attacker_uids(tables)
        if att is not None:
            attackers[sid] = att
        maps[sid] = node_uid_map(tables)
        _, groups[sid], meta_split = scenario_metadata(root, sid)
        splits[sid] = scenario_split(tables) or meta_split
    n_nodes = {s: len(m) for s, m in maps.items() if m}
    campaign = [check_attacker_uids(attackers, splits, n_nodes), check_uid_permutation(maps),
                check_split_groups(groups, splits)]
    frame = leakage_frame(root, label_col)
    if len(frame):
        feats = [c for c in frame.columns if c not in ("scenario_id", "split_group", label_col)]
        campaign.append(metadata_leakage_check(frame, label_col, feats, group_col="split_group", k=k, seed=seed,
                                               band=band, n_permutations=n_permutations))
    else:
        campaign.append(Check("metadata_leakage", True, f"skipped: no labels table with {label_col!r}"))
    if reference_root is not None:
        ref = set(builder.list_scenarios(reference_root))
        common = [s for s in sids if s in ref]
        for sid in common:
            c = compare_generations(root, reference_root, sid)
            rows.append(dict(scope=sid, name=c.name, passed=c.passed, detail=c.detail))
        if not common:
            campaign.append(Check("reproducible", False, "no scenario in common with the reference generation"))
    rows += [dict(scope="campaign", name=c.name, passed=c.passed, detail=c.detail) for c in campaign]
    return pd.DataFrame(rows, columns=["scope", "name", "passed", "detail"])
