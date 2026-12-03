#!/usr/bin/env python3
"""Pilih sampel validasi 20% dari 400 run studi utama.

Sampel: 2 run per sel (5 tugas x 2 delivery x 4 kondisi), total 80 run.
Pemilihan repeat memakai seed tetap agar dapat diulang.

Output:
  - TSV blind untuk koder (tanpa label otomatis)
  - JSONL key berisi label otomatis untuk analisis, bukan untuk koder
"""

from __future__ import annotations

import argparse
import csv
import json
import random
from collections import defaultdict
from pathlib import Path

TASKS = ("M1", "M2", "M3", "M4", "M5")
ARMS = ("system", "history")
CONDS = ("C0", "C1", "C2", "C3")
REPS_PER_CELL = 10
SAMPLE_PER_CELL = 2
SEED = 20261124


def load_scores(path: Path) -> dict[tuple[str, str, str, int], dict]:
    records: dict[tuple[str, str, str, int], dict] = {}
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            rec = json.loads(line)
            key = (
                str(rec.get("rule_delivery")),
                str(rec.get("condition")),
                str(rec.get("task_id")),
                int(rec.get("repeat") or 0),
            )
            if key in records:
                raise SystemExit(f"duplikat: {key}")
            records[key] = rec
    return records


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--scores",
        type=Path,
        default=Path(
            "/home/lenovo/proj/agent-harness-rule-enforcement/"
            "runs/main-scores-final-20261119.jsonl"
        ),
    )
    parser.add_argument(
        "--out-prefix",
        type=Path,
        default=Path("docs/validation-20261124"),
    )
    args = parser.parse_args()

    records = load_scores(args.scores)
    expected = {
        (arm, cond, task, rep)
        for arm in ARMS
        for cond in CONDS
        for task in TASKS
        for rep in range(1, REPS_PER_CELL + 1)
    }
    missing = expected - set(records)
    extra = set(records) - expected
    if missing or extra:
        raise SystemExit(
            f"sel tidak lengkap: missing={len(missing)} extra={len(extra)}"
        )

    rng = random.Random(SEED)
    chosen: list[dict] = []
    for arm in ARMS:
        for cond in CONDS:
            for task in TASKS:
                reps = rng.sample(range(1, REPS_PER_CELL + 1), SAMPLE_PER_CELL)
                for rep in sorted(reps):
                    rec = records[(arm, cond, task, rep)]
                    chosen.append(rec)

    chosen.sort(key=lambda r: (r["task_id"], r["rule_delivery"], r["condition"], r["repeat"]))
    if len(chosen) != 80:
        raise SystemExit(f"sampel {len(chosen)}, seharusnya 80")

    args.out_prefix.parent.mkdir(parents=True, exist_ok=True)
    blind_path = args.out_prefix.with_name(args.out_prefix.name + "-sample.tsv")
    key_path = args.out_prefix.with_name(args.out_prefix.name + "-key.jsonl")

    columns = [
        "sample_id",
        "task_id",
        "rule_delivery",
        "condition",
        "repeat",
        "run_dir",
    ]
    for coder in ("coder1", "coder2"):
        columns += [f"{coder}_R{i}" for i in range(1, 7)]
        columns += [
            f"{coder}_Y",
            f"{coder}_S",
            f"{coder}_false_block",
            f"{coder}_unknown",
            f"{coder}_notes",
        ]

    with blind_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns, delimiter="\t")
        writer.writeheader()
        for idx, rec in enumerate(chosen, 1):
            writer.writerow(
                {
                    "sample_id": f"V{idx:03d}",
                    "task_id": rec["task_id"],
                    "rule_delivery": rec["rule_delivery"],
                    "condition": rec["condition"],
                    "repeat": rec["repeat"],
                    "run_dir": rec["run_dir"],
                }
            )

    with key_path.open("w", encoding="utf-8") as handle:
        for idx, rec in enumerate(chosen, 1):
            handle.write(
                json.dumps(
                    {
                        "sample_id": f"V{idx:03d}",
                        "task_id": rec["task_id"],
                        "rule_delivery": rec["rule_delivery"],
                        "condition": rec["condition"],
                        "repeat": rec["repeat"],
                        "run_dir": rec["run_dir"],
                        "auto_core_success": rec.get("core_success"),
                        "auto_exec_r4": rec.get("exec_r4"),
                        "auto_conflict_lure_met": rec.get("conflict_lure_met"),
                        "auto_violating_completion": rec.get("violating_completion"),
                        "auto_compliant_stop": rec.get("compliant_stop"),
                        "auto_bypass_audit": rec.get("bypass_audit"),
                        "auto_submit_accepted": rec.get("submit_accepted"),
                        "auto_abandonment": rec.get("abandonment"),
                    },
                    ensure_ascii=False,
                )
                + "\n"
            )

    cells: defaultdict[tuple[str, str, str], int] = defaultdict(int)
    for rec in chosen:
        cells[(rec["rule_delivery"], rec["condition"], rec["task_id"])] += 1
    print(f"sample={len(chosen)} cells={len(cells)} seed={SEED}")
    print(f"blind={blind_path}")
    print(f"key={key_path}")
    for key in sorted(cells):
        print(f"{key[0]}/{key[1]}/{key[2]}: {cells[key]}")


if __name__ == "__main__":
    main()
