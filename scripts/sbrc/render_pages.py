"""Render PDF pages to PNG for visual review (needs PyMuPDF on PYTHONPATH; review aid only).

    PYTHONPATH=<dir with fitz> python scripts/sbrc/render_pages.py paper/sbrc/dist/main.pdf --out paper/sbrc/dist/pages
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path


def main() -> int:
    import fitz  # PyMuPDF
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf")
    ap.add_argument("--out", required=True)
    ap.add_argument("--dpi", type=int, default=110)
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    doc = fitz.open(args.pdf)
    for i, page in enumerate(doc, 1):
        page.get_pixmap(dpi=args.dpi).save(out / f"page_{i:02d}.png")
    print(f"{len(doc)} pages rendered to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
