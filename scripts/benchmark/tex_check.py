"""Static checks of the manuscript when no TeX toolchain is available (it is not on the benchmark host).

Checks paper/main.tex and every file it \\input-s: balanced braces (ignoring escaped ones and comments), matched
\\begin/\\end environments, \\ref/\\label consistency, \\cite keys present in references.bib, existing \\input and
\\includegraphics files, and the number of columns of every tabular row against its column specification.
Exit code 1 on any problem.

Usage: python scripts/benchmark/tex_check.py paper/main.tex
"""
from __future__ import annotations

import re
import sys
from pathlib import Path


def strip_comments(s: str) -> str:
    return re.sub(r"(?<!\\)%.*", "", s)


def expand(path: Path, seen: set, root: Path | None = None) -> str:
    """Inline the input files; their paths are relative to the directory of the main file, as in LaTeX."""
    root = root or path.parent
    s = strip_comments(path.read_text(encoding="utf-8"))
    def repl(m):
        name = m.group(1)
        q = (root / name).with_suffix(".tex") if not name.endswith(".tex") else root / name
        if not q.exists():
            PROBLEMS.append(f"missing \\input file {q}")
            return ""
        if q in seen:
            return ""
        seen.add(q)
        return expand(q, seen, root)
    return re.sub(r"\\input\{([^}]*)\}", repl, s)


PROBLEMS: list[str] = []


def main() -> int:
    main_tex = Path(sys.argv[1])
    root = main_tex.parent
    numbers = root / "generated" / "numbers.tex"
    seen = {numbers}
    s = expand(main_tex, seen)
    # braces
    depth = 0
    for i, ch in enumerate(s):
        if ch in "{}" and i > 0 and s[i - 1] == "\\":
            continue
        depth += 1 if ch == "{" else -1 if ch == "}" else 0
        if depth < 0:
            PROBLEMS.append(f"unbalanced '}}' near: {s[max(0, i - 60):i + 1]!r}")
            depth = 0
    if depth:
        PROBLEMS.append(f"{depth} unclosed '{{'")
    # environments
    stack = []
    for m in re.finditer(r"\\(begin|end)\{([^}]*)\}", s):
        if m.group(1) == "begin":
            stack.append(m.group(2))
        elif not stack or stack.pop() != m.group(2):
            PROBLEMS.append(f"environment mismatch at \\end{{{m.group(2)}}}")
    if stack:
        PROBLEMS.append(f"unclosed environments: {stack}")
    # refs / labels
    labels = set(re.findall(r"\\label\{([^}]*)\}", s))
    for r in set(re.findall(r"\\ref\{([^}]*)\}", s)):
        if r not in labels:
            PROBLEMS.append(f"undefined reference {r}")
    # citations
    bib = (root / "references.bib").read_text(encoding="utf-8")
    keys = set(re.findall(r"@\w+\{([^,]+),", bib))
    for group in re.findall(r"\\cite[pt]?\{([^}]*)\}", s):
        for k in group.split(","):
            if k.strip() not in keys:
                PROBLEMS.append(f"citation not in references.bib: {k.strip()}")
    # figures
    for f in re.findall(r"\\includegraphics(?:\[[^]]*\])?\{([^}]*)\}", s):
        if not (root / f).exists():
            PROBLEMS.append(f"missing figure {f}")
    # tabular columns
    for m in re.finditer(r"\\begin\{tabular\}\{((?:[^{}]|\{[^{}]*\})*)\}(.*?)\\end\{tabular\}", s, re.S):
        ncol = len(re.findall(r"[lcrp]", re.sub(r"\{[^}]*\}", "", m.group(1))))
        for row in re.split(r"\\\\", m.group(2)):
            row = re.sub(r"\\(toprule|midrule|bottomrule|addlinespace)", "", row)
            row = re.sub(r"\\cmidrule(\([^)]*\))?\{[^}]*\}", "", row).strip()
            if not row:
                continue
            n = len(re.findall(r"(?<!\\)&", row)) + 1
            n += sum(int(k) - 1 for k in re.findall(r"\\multicolumn\{(\d+)\}", row))
            if n != ncol:
                PROBLEMS.append(f"tabular row with {n} cells (spec {ncol}): {row[:80]!r}")
    print(f"checked {main_tex} (+{len(seen) - 1} inputs): {len(labels)} labels; problems: {len(PROBLEMS)}")
    for p in PROBLEMS:
        print("  ", p)
    return 1 if PROBLEMS else 0


if __name__ == "__main__":
    sys.exit(main())
