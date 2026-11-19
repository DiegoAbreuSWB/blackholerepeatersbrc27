"""Compile the SBRC manuscript in an isolated copy with TeX Live (WSL user install) and check the log.

    python scripts/sbrc/compile_pdf.py [--src paper/sbrc/dist/stage] [--out paper/sbrc/dist]

Copies ``--src`` (default: the staged Overleaf tree written by build_overleaf.py, i.e. exactly the ZIP contents) to a
fresh temporary directory, runs ``pdflatex -> bibtex -> pdflatex -> pdflatex`` there (TeX Live 2026 under
``~/texlive/2026`` in WSL Ubuntu), copies ``main.pdf`` and ``main.log`` / ``main.blg`` back to ``--out`` and reports:
pages, undefined references and citations, missing \\res keys (``??``), overfull boxes, LaTeX errors. Exit code 1 on
errors, undefined references/citations or missing keys.
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEXBIN = "$HOME/texlive/2026/bin/x86_64-linux"


def wsl_path(p: Path) -> str:
    s = str(p.resolve())
    return "/mnt/" + s[0].lower() + s[2:].replace("\\", "/")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default=str(ROOT / "paper" / "sbrc" / "dist" / "stage"))
    ap.add_argument("--out", default=str(ROOT / "paper" / "sbrc" / "dist"))
    args = ap.parse_args()
    src, out = Path(args.src), Path(args.out)
    tmp = Path(tempfile.mkdtemp(prefix="sbrc_tex_"))
    work = tmp / "paper"
    shutil.copytree(src, work)
    script = tmp / "build.sh"
    script.write_text("\n".join([
        "#!/bin/bash", f'export PATH="{TEXBIN}:/usr/bin:/bin"', f'cd "{wsl_path(work)}"',
        "pdflatex -interaction=nonstopmode -halt-on-error main.tex > pass1.txt 2>&1; echo pass1=$?",
        "bibtex main > bibtex.txt 2>&1; echo bibtex=$?",
        "pdflatex -interaction=nonstopmode -halt-on-error main.tex > pass2.txt 2>&1; echo pass2=$?",
        "pdflatex -interaction=nonstopmode -halt-on-error main.tex > pass3.txt 2>&1; echo pass3=$?", ""]),
        encoding="utf-8", newline="\n")
    r = subprocess.run(["wsl.exe", "-d", "Ubuntu", "--", "bash", wsl_path(script)], capture_output=True, text=True,
                       env={**__import__("os").environ, "MSYS_NO_PATHCONV": "1"})
    print(r.stdout.replace("\r", "").strip())
    log = (work / "main.log").read_text(encoding="latin-1") if (work / "main.log").exists() else ""
    out.mkdir(parents=True, exist_ok=True)
    for f in ("main.pdf", "main.log", "main.blg"):
        if (work / f).exists():
            shutil.copy2(work / f, out / f)
    pages = re.search(r"Output written on main\.pdf \((\d+) pages?", log)
    undef_ref = sorted(set(re.findall(r"Reference `([^']+)' on page \d+ undefined", log)))
    undef_cit = sorted(set(re.findall(r"Citation `([^']+)' on page \d+ undefined", log)))
    errors = re.findall(r"^! (.+)$", log, re.M)
    overfull = re.findall(r"Overfull \\hbox \(([\d.]+)pt too wide\)", log)
    missing_keys = sorted(set(re.findall(r"\?\?([\w/=.\-]+)", log)))
    text = ""
    if (work / "main.pdf").exists():
        t = subprocess.run(["pdftotext", str(work / "main.pdf"), "-"], capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        text = t.stdout
    missing_in_pdf = sorted(set(re.findall(r"\?\?([\w/=.\-]+)", text)))
    print(f"pages: {pages.group(1) if pages else '?'}")
    print(f"LaTeX errors: {errors[:5]}")
    print(f"undefined references: {undef_ref}")
    print(f"undefined citations: {undef_cit}")
    print(f"missing \\res keys in the PDF: {missing_in_pdf or missing_keys}")
    big = [float(x) for x in overfull if float(x) > 1.0]
    print(f"overfull hboxes > 1pt: {len(big)} (max {max(big) if big else 0:.1f}pt)")
    shutil.rmtree(tmp, ignore_errors=True)
    bad = bool(errors or undef_ref or undef_cit or missing_in_pdf or not pages)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
