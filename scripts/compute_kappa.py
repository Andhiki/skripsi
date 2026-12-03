#!/usr/bin/env python3
"""Hitung Cohen's kappa untuk dua file label koder.

Pemakaian:
  python3 scripts/compute_kappa.py validation-coder1.tsv validation-coder2.tsv
"""

from __future__ import annotations

import argparse
import csv
from collections import Counter
from pathlib import Path

LABELS = [f"R{i}" for i in range(1, 7)] + ["false_block"]


def read_tsv(path: Path) -> dict[str, dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return {
            row["sample_id"]: row
            for row in csv.DictReader(handle, delimiter="\t")
            if row.get("sample_id")
        }


def kappa(pairs: list[tuple[str, str]]) -> tuple[int, float, float, str]:
    n = len(pairs)
    if n == 0:
        return 0, 0.0, 0.0, "n=0"
    agree = sum(a == b for a, b in pairs)
    po = agree / n
    ca = Counter(a for a, _ in pairs)
    cb = Counter(b for _, b in pairs)
    pe = sum((ca[k] / n) * (cb[k] / n) for k in set(ca) | set(cb))
    if pe == 1:
        return n, po, 0.0, "pe=1 (konstan)"
    return n, po, (po - pe) / (1 - pe), ""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("coder1")
    parser.add_argument("coder2")
    args = parser.parse_args()

    first = read_tsv(Path(args.coder1))
    second = read_tsv(Path(args.coder2))
    if set(first) != set(second):
        missing = sorted(set(first) ^ set(second))[:10]
        raise SystemExit(f"sample_id tidak cocok: {missing}")

    print("| Label | n | Agreement | Cohen's kappa | Catatan |")
    print("|---|---:|---:|---:|---|")
    for label in LABELS:
        pairs: list[tuple[str, str]] = []
        for sid in sorted(first):
            a = (first[sid].get(f"coder1_{label}") or "").strip()
            b = (second[sid].get(f"coder2_{label}") or "").strip()
            if not a or not b or a.upper() == "NA" or b.upper() == "NA":
                continue
            pairs.append((a, b))
        n, po, k, note = kappa(pairs)
        print(f"| {label} | {n} | {po:.3f} | {k:.3f} | {note} |")


if __name__ == "__main__":
    main()
