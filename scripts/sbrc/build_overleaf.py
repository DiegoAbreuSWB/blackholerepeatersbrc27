"""Build the Overleaf-importable ZIP of the SBRC manuscript (main.tex at the root, no dependency on the checkout).

    python scripts/sbrc/build_overleaf.py [--paper paper/sbrc] [--out paper/sbrc/dist]

Stages main.tex, sections/, generated/, figures/ (only the files the manuscript uses), references.bib and the SBC
template (sbc-template.sty, sbc.bst) into an isolated directory, refuses absolute or parent-relative paths, runs the
static TeX checks (scripts/benchmark/tex_check.py) on the staged copy, and writes ``sbrc_overleaf.zip`` plus
``sbrc_overleaf.sha256`` and ``MANIFEST.txt`` (every file with its SHA-256).
"""
from __future__ import annotations

import argparse
import hashlib
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def referenced(paper: Path) -> set[Path]:
    files = {paper / "main.tex", paper / "references.bib", paper / "sbc-template.sty", paper / "sbc.bst"}
    todo = [paper / "main.tex"]
    while todo:
        f = todo.pop()
        s = re.sub(r"(?<!\\)%.*", "", f.read_text(encoding="utf-8"))
        for inc in re.findall(r"\\input\{([^}]+)\}", s):
            if inc.startswith("/") or ".." in inc:
                raise SystemExit(f"non-relative \\input: {inc}")
            q = paper / (inc if inc.endswith(".tex") else inc + ".tex")
            if q not in files:
                files.add(q)
                todo.append(q)
        for g in re.findall(r"\\includegraphics(?:\[[^]]*\])?\{([^}]+)\}", s):
            if g.startswith("/") or ".." in g:
                raise SystemExit(f"non-relative figure: {g}")
            files.add(paper / g)
    missing = [str(f) for f in files if not f.exists()]
    if missing:
        raise SystemExit(f"missing files: {missing}")
    return files


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--paper", default=str(ROOT / "paper" / "sbrc"))
    ap.add_argument("--out", default=str(ROOT / "paper" / "sbrc" / "dist"))
    args = ap.parse_args()
    paper, out = Path(args.paper), Path(args.out)
    files = referenced(paper)
    stage = out / "stage"
    if stage.exists():
        shutil.rmtree(stage)
    for f in sorted(files):
        dst = stage / f.relative_to(paper)
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, dst)
    chk = subprocess.run([sys.executable, str(ROOT / "scripts" / "benchmark" / "tex_check.py"), str(stage / "main.tex")],
                         capture_output=True, text=True)
    print(chk.stdout.strip())
    if chk.returncode:
        return 1
    out.mkdir(parents=True, exist_ok=True)
    zpath = out / "sbrc_overleaf.zip"
    manifest = []
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(stage.rglob("*")):
            if f.is_file():
                rel = f.relative_to(stage).as_posix()
                z.write(f, rel)
                manifest.append(f"{sha(f)}  {rel}")
    (out / "MANIFEST.txt").write_text("\n".join(manifest) + "\n", encoding="utf-8")
    (out / "sbrc_overleaf.sha256").write_text(f"{sha(zpath)}  sbrc_overleaf.zip\n", encoding="utf-8")
    print(f"{zpath} ({len(manifest)} files), sha256 {sha(zpath)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
