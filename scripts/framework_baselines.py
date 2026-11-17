"""Train and evaluate the IDS baselines (qra.framework.baselines) on a generated campaign and write a report.

Usage: python scripts/framework_baselines.py results/datasets/smoke [--window 100ms] [--obs d0_l0_b0 ...]
       [--labels attack_active active_and_executed] [--report-dir DIR]

For every observation level (default: all found) and window label: window features of that level
(``features_window_<w>__<obs>``) joined to the window labels (``labels_window_<w>``) by (scenario, window), split
by the scenarios' ``split`` column (one split per seed group, checked); majority, threshold on the failure rate,
logistic regression and the per-(node, source) CUSUM on that level's G1 swap self-reports are fitted on ``train``,
thresholded on ``val`` and reported on every other split (baselines.evaluate). Writes ``baselines.csv`` and
``baselines.md`` to ``--report-dir`` (default ``<root>/_reports``).
"""
from __future__ import annotations

import argparse
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore", category=SyntaxWarning)
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import pandas as pd  # noqa: E402

from qra.framework import baselines as bl  # noqa: E402
from qra.framework import builder, validator  # noqa: E402

LABELS = ("attack_active", "active_and_executed")


def obs_levels(root: Path, window: str) -> list[str]:
    prefix = f"table=features_window_{window}__"
    return sorted(p.name[len(prefix):] for p in (root / "view=features").glob(prefix + "*") if p.is_dir())


def evaluate_level(root: Path, window: str, obs: str, label_cols, split_groups: dict) -> pd.DataFrame:
    feats = builder.read_view(root, "features", f"features_window_{window}__{obs}")
    labs = builder.read_view(root, "labels", f"labels_window_{window}")
    g1 = builder.read_view(root, "G1", f"g1_controller__{obs}")
    indicators = bl.node_src_indicators(g1)
    out = []
    for label in label_cols:
        res = bl.evaluate(feats, labs, "split", label_col=label, indicators=indicators, split_groups=split_groups)
        out.append(res.assign(window=window, obs_id=obs, label=label))
    return pd.concat(out, ignore_index=True)


def report_markdown(df: pd.DataFrame, root: Path, splits: pd.Series) -> str:
    cols = ["obs_id", "label", "model", "split", "n_scenarios", "n_windows", "prevalence", "auc", "precision",
            "recall", "f1", "detection_rate", "false_alarm_rate"]
    lines = [f"# Baselines: `{root.as_posix()}`", "",
             "Scenarios per split: " + ", ".join(f"{k} {v}" for k, v in splits.value_counts().sort_index().items()),
             "", "Fitted on `train`, thresholds on `val` (on `train` when `val` has no positive window).", "",
             "| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for r in df[cols].itertuples(index=False):
        lines.append("| " + " | ".join(f"{v:.3f}" if isinstance(v, float) else str(v) for v in r) + " |")
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("root")
    ap.add_argument("--window", default="100ms")
    ap.add_argument("--obs", nargs="*", default=None)
    ap.add_argument("--labels", nargs="*", default=list(LABELS))
    ap.add_argument("--report-dir", default=None)
    args = ap.parse_args()
    root = Path(args.root)
    levels = args.obs or obs_levels(root, args.window)
    if not levels:
        print(f"no features_window_{args.window}__* table under {root}")
        return 1
    sids = builder.list_scenarios(root)
    split_groups = {sid: validator.scenario_metadata(root, sid)[1] for sid in sids}
    splits = pd.Series({sid: validator.scenario_metadata(root, sid)[2] or
                        validator.scenario_split({"t": builder.read_table(root, sid, f"labels_window_{args.window}")})
                        for sid in sids})
    df = pd.concat([evaluate_level(root, args.window, obs, args.labels, split_groups) for obs in levels],
                   ignore_index=True)
    df = df[["window", "obs_id", "label", *bl.METRIC_COLUMNS]]
    out = Path(args.report_dir) if args.report_dir else root / "_reports"
    out.mkdir(parents=True, exist_ok=True)
    df.to_csv(out / "baselines.csv", index=False)
    (out / "baselines.md").write_text(report_markdown(df, root, splits), encoding="utf-8")
    with pd.option_context("display.width", 200, "display.max_columns", 20):
        print(df[["obs_id", "label", "model", "split", "n_windows", "prevalence", "auc", "f1"]].to_string(index=False))
    print(f"report in {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
