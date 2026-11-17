"""Package the benchmark dataset as an identified research version (docs/benchmark/03_data_card.md).

For each campaign root it writes, under ``--out`` (versioned in git; the Parquet data stay in results/datasets/):

* ``index.csv``: one row per scenario (release version, campaign, scenario id, split, twin group, factors, episode
  summary) and ``files.csv``: every data file with view, table, rows and SHA-256 (from the index sidecars, re-hashed);
* ``CHECKSUMS.sha256``: ``sha256  <path relative to results/datasets/>`` for every Parquet file;
* ``class_distribution.csv``: scenarios and windows per split / profile / condition;
* ``smoke/``: a small subset (one scenario per condition and profile of one seed) copied with the observable views
  under ``observable/`` and ground truth under ``ground_truth/`` (G0, labels), plus ``example_load.py``;
* ``rebuild.md``: the commands that regenerate every scenario by key, and the verification result of a regeneration
  sample (``--verify N`` regenerates N scenarios into a scratch tree and compares the file hashes).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

import pandas as pd  # noqa: E402

from qra.benchmark import data as D  # noqa: E402
from qra.framework.spec import twin_group  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OBSERVABLE = ("G1", "G2", "G3", "features")
TRUTH = ("G0", "labels")


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def scenario_rows(root: Path, version: str) -> tuple[list, list]:
    rows, files = [], []
    for sid in D.list_scenarios(root):
        side = json.loads((root / "_index" / f"scenario={sid}.json.manifest.json").read_text(encoding="utf-8"))
        s = side["spec"]
        tr = D.load_truth(root, sid)
        hw = s["hardware"]["params"]
        rows.append(dict(version=version, campaign=s.get("campaign"), scenario_id=sid, split=s["runner"]["split"],
                         twin_group=twin_group(s), seed=s["seed"], family=s["topology"]["family"],
                         n_nodes=s["topology"]["n"], profile=hw["name"], p_swap=hw["swap_success_prob"],
                         condition=tr.condition, kind=tr.kind, intensity=s["attack"]["intensity"],
                         target_share=s["traffic"].get("target_share"),
                         target_dest=s["traffic"].get("target_dest", "uniform"),
                         routing=(s.get("routing") or {}).get("policy", "shortest"),
                         n_requests=s["traffic"]["n_requests"], n_actions=tr.n_actions,
                         code_sha256=side.get("qra_src_sha256"),
                         generator_code_sha256=side.get("qra_generator_src_sha256"), content_key=side.get("key")))
        for p in sorted(root.glob(f"view=*/table=*/scenario={sid}/*.parquet")):
            rel = p.relative_to(root.parent).as_posix()
            files.append(dict(scenario_id=sid, view=p.parts[-4].split("=")[1], table=p.parts[-3].split("=")[1],
                              path=rel, bytes=p.stat().st_size, sha256=sha256(p)))
    return rows, files


def copy_smoke(root: Path, sids: list[str], dst: Path) -> None:
    for sid in sids:
        for p in root.glob(f"view=*/table=*/scenario={sid}/*.parquet"):
            view = p.parts[-4].split("=")[1]
            part = "ground_truth" if view in TRUTH else "observable"
            q = dst / part / root.name / p.relative_to(root)
            q.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p, q)


EXAMPLE = '''"""Smoke example: read one scenario of the benchmark smoke subset and run a detector on its observable views.

Run from the repository root:  python <this file>
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = next((p for p in [*HERE.parents, Path.cwd()] if (p / "src" / "qra").is_dir()), Path.cwd())   # repo root
sys.path.insert(0, str(REPO / "src"))
from qra.benchmark import data as D                  # noqa: E402
from qra.benchmark.detectors import ScenarioEngine   # noqa: E402

obs_root = next((HERE / "observable").iterdir())     # observable views only
truth_root = HERE / "ground_truth" / obs_root.name   # evaluation only
sid = D.list_scenarios(truth_root)[0]
level = sorted(p.name.split("__")[1] for p in (obs_root / "view=G3").glob("table=*"))[-1]
obs = D.load_observations(obs_root, sid, level)
eng = ScenarioEngine(obs, window_ps=60 * D.PS, step_ps=5 * D.PS)
score = eng.series("glr_joint_full")
truth = D.load_truth(truth_root, sid)
print(f"scenario {sid} ({truth.condition}); {len(obs.requests)} requests, {len(obs.parities)} measured pairs")
print(f"max GLR before the episode {score[eng.times < truth.t_on].max(initial=0):.1f}, "
      f"during {score[(eng.times >= truth.t_on) & (eng.times < truth.t_off)].max(initial=0):.1f}")
'''


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("roots", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--version", required=True)
    ap.add_argument("--configs", nargs="*", default=[])
    ap.add_argument("--verify", type=int, default=0, help="regenerate this many scenarios per campaign and compare")
    ap.add_argument("--verify-roots", nargs="*", default=None, help="campaign roots to verify (default: all)")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    rows, files = [], []
    for r in a.roots:
        rr, ff = scenario_rows(Path(r), a.version)
        rows += rr
        files += ff
    idx, fl = pd.DataFrame(rows), pd.DataFrame(files)
    idx.to_csv(out / "index.csv", index=False)
    fl.to_csv(out / "files.csv", index=False)
    with open(out / "CHECKSUMS.sha256", "w", encoding="utf-8") as fh:
        for p, h in zip(fl.path, fl.sha256):
            fh.write(f"{h}  {p}\n")
    dist = idx.groupby(["campaign", "split", "profile", "p_swap", "condition"]).size().rename("scenarios").reset_index()
    dist.to_csv(out / "class_distribution.csv", index=False)
    for c in a.configs:
        (out / "configs").mkdir(exist_ok=True)
        shutil.copy2(ROOT / c, out / "configs" / Path(c).name)
    # smoke subset: first seed of the first campaign, one scenario per (profile, p_swap, condition)
    first = Path(a.roots[0])
    sub = idx[idx.campaign == idx.campaign.iloc[0]]
    seed0 = sorted(sub.seed.unique())[0]
    pick = sub[(sub.seed == seed0)].drop_duplicates(["profile", "p_swap", "condition"]).scenario_id.tolist()
    smoke = out / "smoke"
    if smoke.exists():
        shutil.rmtree(smoke)
    copy_smoke(first, pick, smoke)
    (smoke / "example_load.py").write_text(EXAMPLE, encoding="utf-8")
    ver = []
    if a.verify:
        for r in (a.verify_roots if a.verify_roots is not None else a.roots):
            root = Path(r)
            cfg = next((c for c in a.configs if Path(c).stem in root.name or root.name.endswith(Path(c).stem)), None)
            if cfg is None:
                continue
            ids = idx[idx.campaign == idx[idx.scenario_id.isin(D.list_scenarios(root))].campaign.iloc[0]]
            ids = ids.drop_duplicates("condition").scenario_id.tolist()[: a.verify]
            scratch = ROOT / "results" / "datasets" / f"_verify_{root.name}"
            if scratch.exists():
                shutil.rmtree(scratch)
            subprocess.run([sys.executable, str(ROOT / "scripts" / "framework_generate.py"), str(ROOT / cfg), "--out",
                            str(scratch), "--workers", "1", "--ids", *[i[:12] for i in ids]], check=False,
                           capture_output=True)
            for sid in ids:
                for p in sorted(root.glob(f"view=*/table=*/scenario={sid}/*.parquet")):
                    q = scratch / p.relative_to(root)
                    ver.append(dict(campaign=root.name, scenario_id=sid, file=p.relative_to(root).as_posix(),
                                    identical=q.exists() and sha256(q) == sha256(p)))
        pd.DataFrame(ver).to_csv(out / "regeneration_check.csv", index=False)
    v = pd.DataFrame(ver)
    with open(out / "rebuild.md", "w", encoding="utf-8") as fh:
        fh.write(f"# Rebuilding dataset version {a.version}\n\n")
        fh.write("Each scenario is regenerated by key from its campaign config (same code tag):\n\n```\n")
        for c in a.configs:
            fh.write(f"python scripts/framework_generate.py {c} --out results/datasets/<campaign> --workers 8\n")
        fh.write("```\n\nRerunning resumes: scenarios whose key and file hashes are valid are skipped. "
                 "Integrity: `CHECKSUMS.sha256` (paths relative to `results/datasets/`).\n\n")
        if len(v):
            fh.write(f"Regeneration sample: {int(v.identical.sum())}/{len(v)} files byte-identical over "
                     f"{v.scenario_id.nunique()} scenarios (`regeneration_check.csv`).\n")
    print(f"{len(idx)} scenarios, {len(fl)} files; smoke {len(pick)} scenarios; "
          f"regeneration {int(v.identical.sum()) if len(v) else 0}/{len(v)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
