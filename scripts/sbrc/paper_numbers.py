"""Numbers of the SBRC manuscript, generated from the versioned results (never typed by hand).

    python scripts/sbrc/paper_numbers.py --analysis results/sbrc/final/analysis --out paper/sbrc/generated/numbers.tex
        [--check paper/sbrc/main.tex]

Writes ``\\res{key}`` macros (Portuguese number format: decimal comma, ``\\,\\%``). ``--check`` lists keys used in the
manuscript (main.tex and the files it \\input's) that are missing, and exits non-zero if any is missing.
Keys: see :func:`build`.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]


def read_csv(path, columns=("view", "group", "fa_per_h", "clean_h")) -> pd.DataFrame:
    """CSV of the analysis, or an empty frame with the expected columns when a table has no rows."""
    try:
        return pd.read_csv(path)
    except pd.errors.EmptyDataError:
        return pd.DataFrame(columns=list(columns))


def pct(x, nd=0) -> str:
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "---"
    return f"{100 * x:.{nd}f}".replace(".", ",") + "\\,\\%"


def num(x, nd=1) -> str:
    if x is None or (isinstance(x, float) and np.isnan(x)):
        return "---"
    if np.isinf(x):
        return "$\\infty$"
    return f"{x:.{nd}f}".replace(".", ",")


def ci(lo, hi) -> str:
    return f"[{pct(lo).replace(chr(92) + ',' + chr(92) + '%', '')}; {pct(hi)}]" if not (np.isnan(lo) or np.isnan(hi)) else ""


def build(an: Path, thresholds: Path | None = None) -> dict:
    R: dict = {}
    # ---- pilot and profile
    topo = pd.read_csv(ROOT / "results/sbrc/pilot/report/topology.csv")
    alt = topo.groupby("family").frac_with_alternative.mean()
    R["pilot/alt/ba"] = pct(alt["ba"], 1)
    R["pilot/alt/grid"] = pct(alt["grid"], 0)
    rt = pd.read_csv(ROOT / "results/sbrc/pilot/report/runtime.csv")
    R["pilot/costratio"] = num(rt[rt.family == "grid"]["mean"].mean() / rt[rt.family == "ba"]["mean"].mean(), 0)
    nv = pd.read_csv(ROOT / "results/sbrc/nv_chain/nv_chain.csv")
    two = nv[nv.links == 2]
    R["nv/link_F"] = num(nv.link_label_F.mean(), 2)
    R["nv/rate"] = f"{num(nv.elementary_rate_hz.min(), 0)}--{num(nv.elementary_rate_hz.max(), 0)}~Hz"
    R["nv/swap_F"] = f"{num(two.delivered_F_mean.min(), 2)}--{num(two.delivered_F_mean.max(), 2)}"
    # ---- design
    ix = pd.read_pickle(an / "scenarios.pkl")
    R["design/total"] = f"{len(ix):,}".replace(",", ".")
    R["design/seeds_core"] = str(ix[ix.campaign == "sbrc_final_core"].seed.nunique())
    thr = json.loads((thresholds or an.parent / "thresholds.json").read_text(encoding="utf-8"))
    hours = [m["clean_h"] for m in thr["_meta"]["groups"].values()]
    R["design/calib_h"] = num(min(hours), 1)
    # ---- detection
    det = pd.read_csv(an / "detection.csv")
    for _, r in det.iterrows():
        k = f"{r.exposure}/{r.variant}/{r.target}/{r.view}/pf{int(round(10 * r.p_fail))}"
        R[f"det/{k}"] = pct(r.det)
        R[f"detci/{k}"] = ci(r.det_lo, r.det_hi)
        R[f"detn/{k}"] = str(int(r.n))
        if "loc_top1" in r and not pd.isna(r.get("loc_top1")):
            R[f"loc/{k}"] = pct(r.loc_top1)
            R[f"locwrong/{k}"] = pct(r.loc_wrong)
        if "delay_med_s" in r and not pd.isna(r.get("delay_med_s")):
            R[f"delay/{k}"] = num(r.delay_med_s, 0)
    fa = read_csv(an / "fa.csv")
    for _, r in fa.iterrows():
        R[f"fa/{r.group}/{r.view}"] = num(r.fa_per_h, 1)
    R["fa/max_low_full"] = num(fa[fa.group.str.contains("0.0833") & (fa.view == "full")].fa_per_h.max(), 1)
    R["fa/max_full"] = num(fa[fa.view == "full"].fa_per_h.max(), 1)
    R["fa/clean_h_test"] = num(fa[fa.view == "full"].clean_h.min(), 1)
    # ---- mitigation
    mit = pd.read_csv(an / "mitigation.csv")
    base = (mit.view == "full") & (mit.channel == "nominal") & (mit.report_policy == "honest")
    for _, r in mit[base].iterrows():
        k = f"{r.exposure}/{r.variant}/{r.target}/{r['mode']}{'' if r.diagnose else '-nodiag'}/pf{int(round(10 * r.p_fail))}"
        R[f"mit/{k}"] = pct(r.mitigated)
        R[f"mitci/{k}"] = ci(r.mitigated_lo, r.mitigated_hi)
        R[f"mitn/{k}"] = str(int(r.n))
        R[f"mitmed/{k}"] = num(r.mitig_med_s, 0)
        R[f"mitwrong/{k}"] = pct(r.wrong_suspect)
    lat = pd.read_csv(an / "latency.csv")
    l0 = lat[(lat.view == "full") & (lat.channel == "nominal") & (lat.report_policy == "honest") & (lat["mode"] == "respond")]
    if len(l0):
        R["lat/install_ms"] = num(l0.install_ms.median(), 1)
        R["lat/ack_ms"] = num(l0.ack_ms.median(), 1)
        R["lat/alarm_s"] = num(l0.alarm_s.median(), 0)
        R["lat/first_use_s"] = num(l0.first_use_s.median(), 1)
        R["lat/summary"] = (f"comando$\\to$instalação {R['lat/install_ms']}~ms, instalação$\\to$ACK {R['lat/ack_ms']}~ms, "
                            f"instalação$\\to$1ª requisição protegida {R['lat/first_use_s']}~s (medianas)")
    return R


ROW_LABEL = {("low", "abort", "T"): "abort, com alvo", ("low", "abort", "U"): "abort, sem alvo",
             ("low", "abort", "U="): "abort, sem alvo equiparado", ("low", "op", "T"): "op, com alvo",
             ("low", "op", "U"): "op, sem alvo", ("low", "op", "U="): "op, sem alvo equiparado",
             ("diag", "abort", "T"): "abort, com alvo", ("diag", "op", "T"): "op, com alvo"}
BS = "\\"
NL = BS + BS


def _cellpct(x) -> str:
    return "---" if x is None or (isinstance(x, float) and np.isnan(x)) else f"{100 * x:.0f}"


def table_main(an: Path, out: Path) -> None:
    """Compact main table: detection (view full, monitor) / mitigation before the end (respond) per NV level, low and
    high exposure; false alarms and innocent interventions per clean hour."""
    det = pd.read_csv(an / "detection.csv")
    mit = pd.read_csv(an / "mitigation.csv")
    fa = read_csv(an / "fa.csv")
    itv = read_csv(an / "interventions.csv", ("exposure", "p_fail", "condition", "budget", "channel", "view", "innocent_per_h"))
    det = det[(det.view == "full") & (det.budget == 0.2) & (det.report_policy == "honest")]
    mit = mit[(mit.view == "full") & (mit["mode"] == "respond") & (mit.channel == "nominal") & mit.diagnose
              & (mit.budget == 0.2) & (mit.report_policy == "honest")]
    pfs = [0.0, 0.1, 0.2, 0.3]
    head = " & ".join("$p_f=" + f"{pf:g}".replace(".", "{,}") + "$" for pf in pfs)
    lines = [BS + "begin{tabular}{@{}ll" + "c" * len(pfs) + "@{}}", BS + "toprule",
             "exposição & ataque & " + head + " " + NL, BS + "midrule"]
    for exp, name in (("low", "baixa"), ("diag", "alta")):
        rows = [k for k in ROW_LABEL if k[0] == exp]
        for i, k in enumerate(rows):
            cells = []
            for pf in pfs:
                d = det[(det.exposure == exp) & (det.variant == k[1]) & (det.target == k[2]) & (det.p_fail == pf)]
                m = mit[(mit.exposure == exp) & (mit.variant == k[1]) & (mit.target == k[2]) & (mit.p_fail == pf)]
                cells.append(_cellpct(d.det.iloc[0] if len(d) else np.nan) + " / "
                             + _cellpct(m.mitigated.iloc[0] if len(m) else np.nan))
            first = BS + "multirow{" + str(len(rows)) + "}{*}{" + name + "}" if i == 0 else ""
            lines.append(first + " & " + ROW_LABEL[k] + " & " + " & ".join(cells) + " " + NL)
        fa_row, iv_row = [], []
        for pf in pfs:
            f = fa[(fa.view == "full") & fa.group.str.contains(f"pfail{pf:.2f}", regex=False)
                   & (fa.group.str.contains("via_attacker", regex=False) == (exp == "diag"))
                   & ~fa.group.str.contains("_b0.50", regex=False) & ~fa.group.str.startswith("r1r2")]
            v = itv[(itv.exposure == exp) & (itv.p_fail == pf) & (itv.condition == "none") & (itv.budget == 0.2)
                    & (itv.channel == "nominal") & (itv.view == "full")]
            fa_row.append(num(f.fa_per_h.iloc[0], 1) if len(f) else "---")
            iv_row.append(num(v.innocent_per_h.iloc[0], 1) if len(v) else "---")
        lines.append(" & falso alarme / h limpa & " + " & ".join(fa_row) + " " + NL)
        lines.append(" & regras indevidas / h limpa & " + " & ".join(iv_row) + " " + NL)
        lines.append(BS + ("midrule" if exp == "low" else "bottomrule"))
    lines.append(BS + "end{tabular}")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("% generated by scripts/sbrc/paper_numbers.py -- do not edit\n" + "\n".join(lines) + "\n",
                   encoding="utf-8")


def write(R: dict, out: Path) -> None:
    lines = ["% generated by scripts/sbrc/paper_numbers.py -- do not edit", "\\makeatletter",
             "\\newcommand{\\res}[1]{\\ifcsname res@#1\\endcsname\\csname res@#1\\endcsname\\else\\textbf{??\\detokenize{#1}}\\fi}"]
    for k in sorted(R):
        lines.append(f"\\expandafter\\def\\csname res@{k}\\endcsname{{{R[k]}}}")
    lines.append("\\makeatother")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")


def used_keys(main: Path) -> set:
    text = main.read_text(encoding="utf-8")
    for inc in re.findall(r"\\input\{([^}]+)\}", text):
        p = (main.parent / inc).with_suffix(".tex")
        if p.exists() and "generated" not in inc:
            text += p.read_text(encoding="utf-8")
    text = re.sub(r"(?<!\\)%.*", "", text)
    return set(re.findall(r"\\res\{([^}]+)\}", text))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--analysis", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--check")
    ap.add_argument("--thresholds")
    args = ap.parse_args()
    R = build(Path(args.analysis), Path(args.thresholds) if args.thresholds else None)
    write(R, Path(args.out))
    table_main(Path(args.analysis), Path(args.out).parent / "tab_main.tex")
    print(f"{len(R)} keys written to {args.out}")
    if args.check:
        missing = sorted(used_keys(Path(args.check)) - set(R))
        print("missing keys:", missing if missing else "none")
        return 1 if missing else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
