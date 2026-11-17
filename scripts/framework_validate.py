"""Validate a generated IDS dataset (qra.framework.validator.validate_campaign) and write a report.

Usage: python scripts/framework_validate.py results/datasets/smoke [--reference <another generation>]
       [--report-dir DIR]

Writes ``validation.csv`` (one row per check: scope, name, passed, detail) and ``validation.md`` (summary per check,
campaign checks, every failure) to ``--report-dir`` (default ``<root>/_reports``). With ``--reference``, scenarios
present in both trees are compared file by file (reproducibility by key). Exit status 1 when a check fails.
"""
from __future__ import annotations

import argparse
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore", category=SyntaxWarning)
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import pandas as pd  # noqa: E402

from qra.framework import builder, validator  # noqa: E402


def _cell(text) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ")


def report_markdown(df: pd.DataFrame, root: Path, reference: Path | None) -> str:
    scen = df[df["scope"] != "campaign"]
    camp = df[df["scope"] == "campaign"]
    lines = [f"# Validation report: `{root.as_posix()}`", "",
             f"- scenarios: {scen['scope'].nunique()}", f"- checks: {len(df)}, failed: {int((~df['passed']).sum())}",
             f"- reference generation: `{reference.as_posix()}`" if reference is not None else "- reference: none",
             "", "## Scenario checks", "", "| check | scenarios | passed | failed |", "|---|---|---|---|"]
    for name, g in scen.groupby("name", sort=True):
        lines.append(f"| {name} | {len(g)} | {int(g['passed'].sum())} | {int((~g['passed']).sum())} |")
    lines += ["", "## Campaign checks", "", "| check | passed | detail |", "|---|---|---|"]
    lines += [f"| {r.name} | {bool(r.passed)} | {_cell(r.detail)} |" for r in camp.itertuples(index=False)]
    bad = df[~df["passed"]]
    lines += ["", "## Failures", ""]
    lines += [f"- `{r.scope}` {r.name}: {_cell(r.detail)}" for r in bad.itertuples(index=False)] or ["none"]
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("root")
    ap.add_argument("--reference", default=None)
    ap.add_argument("--report-dir", default=None)
    args = ap.parse_args()
    root = Path(args.root)
    reference = Path(args.reference) if args.reference else None
    if not builder.list_scenarios(root):
        print(f"no scenario under {root}")
        return 1
    df = validator.validate_campaign(root, reference_root=reference)
    out = Path(args.report_dir) if args.report_dir else root / "_reports"
    out.mkdir(parents=True, exist_ok=True)
    df.to_csv(out / "validation.csv", index=False)
    (out / "validation.md").write_text(report_markdown(df, root, reference), encoding="utf-8")
    summary = df.groupby("name")["passed"].agg(["count", "sum"])
    print(summary.to_string())
    for r in df[df["scope"] == "campaign"].itertuples(index=False):
        print(f"campaign {r.name}: {'PASS' if r.passed else 'FAIL'} {r.detail}")
    n_bad = int((~df["passed"]).sum())
    print(f"{len(df)} checks, {n_bad} failed; report in {out}")
    return 1 if n_bad else 0


if __name__ == "__main__":
    sys.exit(main())
