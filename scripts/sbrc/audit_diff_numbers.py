"""Changed manuscript numbers between two ``numbers.tex`` files (audit 2026-11-20).

    python scripts/sbrc/audit_diff_numbers.py OLD_numbers.tex NEW_numbers.tex MAIN.tex [--out file.csv]

Lists every ``\\res{key}`` used by MAIN.tex (and the files it inputs) whose value differs.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import paper_numbers as P  # noqa: E402

PAT = re.compile(r"\\csname res@(.+?)\\endcsname\{(.*)\}$", re.M)


def load(p) -> dict:
    return dict(PAT.findall(Path(p).read_text(encoding="utf-8")))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("old")
    ap.add_argument("new")
    ap.add_argument("main")
    ap.add_argument("--out")
    a = ap.parse_args()
    old, new = load(a.old), load(a.new)
    used = P.used_keys(Path(a.main))
    rows = [dict(key=k, antes=old.get(k), depois=new.get(k)) for k in sorted(used) if old.get(k) != new.get(k)]
    df = pd.DataFrame(rows, columns=["key", "antes", "depois"])
    if a.out:
        df.to_csv(a.out, index=False)
    print(df.to_string(index=False))
    print(f"{len(df)} changed of {len(used)} keys used")
    return 0


if __name__ == "__main__":
    sys.exit(main())
