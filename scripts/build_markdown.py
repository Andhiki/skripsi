#!/usr/bin/env python3
"""Konversi dokumen LaTeX ke Markdown untuk artifact CI.

Pandoc membaca `main.tex` (termasuk `\\input{chapters/...}`) dan menulis GFM.
Beberapa hal yang tidak bisa dipetakan ke Markdown (TikZ, layout halaman,
tabel HTML kompleks) dibiarkan sebagai HTML atau dihilangkan; PDF tetap
menjadi acuan utama.

Pemakaian:
    python3 scripts/build_markdown.py content/proposal/main.tex artifacts/proposal.md
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path


def clean_markdown(text: str) -> str:
    # Buang wrapper <div> yang dihasilkan pandoc dari lingkungan LaTeX.
    text = re.sub(r"^</?div[^>]*>\s*$", "", text, flags=re.MULTILINE)
    # Lepaskan <span style="...">...</span> tetapi pertahankan isinya.
    text = re.sub(r"<span[^>]*>(.*?)</span>", r"\1", text, flags=re.DOTALL)
    # GFM menulis math sebagai $`...`$; ubah ke $...$ agar lebih bersih.
    text = re.sub(r"\$`([^`]+)`\$", r"$\1$", text)
    text = re.sub(r"`<!-- -->`", "", text)
    text = re.sub(r"<!-- -->", "", text)
    # Beri heading untuk intisari/abstract yang berasal dari makro kelas.
    text = text.replace("\nCoding agent berbasis", "\n## Intisari\n\nCoding agent berbasis", 1)
    text = text.replace(" Coding agents based", "\n\n## Abstract\n\nCoding agents based", 1)
    # align* tidak dikenali pandoc; biarkan sebagai blok math.
    text = text.replace("\\begin{align*}", "$$").replace("\\end{align*}", "$$")
    text = text.replace("\\begin{equation*}", "$$").replace("\\end{equation*}", "$$")
    # Rapikan baris kosong berlebih.
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("tex", help="path ke main.tex")
    parser.add_argument("out", help="path Markdown keluaran")
    parser.add_argument(
        "--pandoc",
        default=shutil.which("pandoc") or "pandoc",
        help="binary pandoc (default: dari PATH)",
    )
    args = parser.parse_args()

    tex = Path(args.tex).resolve()
    out = Path(args.out).resolve()
    if not tex.exists():
        print(f"TeX tidak ditemukan: {tex}", file=sys.stderr)
        return 2
    out.parent.mkdir(parents=True, exist_ok=True)

    cmd = [
        args.pandoc,
        str(tex),
        "--from=latex",
        "--to=gfm",
        "--wrap=none",
        "--output",
        str(out),
    ]
    result = subprocess.run(cmd, cwd=tex.parent, text=True, capture_output=True)
    if result.returncode != 0:
        print(result.stdout, file=sys.stderr)
        print(result.stderr, file=sys.stderr)
        return result.returncode
    if result.stderr.strip():
        print(result.stderr.strip(), file=sys.stderr)

    body = clean_markdown(out.read_text(encoding="utf-8"))
    header = (
        f"<!-- Generated from {tex.name} oleh scripts/build_markdown.py. "
        "PDF adalah acuan utama; TikZ/layout/tabel kompleks mungkin tidak "
        "terkonversi sempurna. -->\n\n"
    )
    out.write_text(header + body, encoding="utf-8")
    print(f"{out} ({len(body)} karakter)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
