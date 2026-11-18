"""Smoke example: read one scenario of the benchmark smoke subset and run a detector on its observable views.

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
