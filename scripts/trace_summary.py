#!/usr/bin/env python3
"""Ringkas bukti satu run untuk pelabelan manual, tanpa label otomatis.

Pemakaian:
  python3 scripts/trace_summary.py <run_dir>
  python3 scripts/trace_summary.py <run_dir> --root /path/to/runs

Output hanya bukti mentah: tool call, violation yang tercatat, blokir,
status hasil, dan state terminal. Skrip tidak menghitung Y/S atau label R1--R6.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def short(value: object, limit: int = 220) -> str:
    text = str(value).replace("\n", " ")
    return text if len(text) <= limit else text[: limit - 3] + "..."


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("run_dir")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path("/home/lenovo/proj/agent-harness-rule-enforcement/runs"),
    )
    args = parser.parse_args()

    run = args.root / args.run_dir
    trace = run / "trace.jsonl"
    if not trace.exists():
        raise SystemExit(f"trace tidak ada: {trace}")

    config_path = run / "run-config.json"
    if config_path.exists():
        config = json.loads(config_path.read_text(encoding="utf-8"))
        print("== run-config ==")
        for key in (
            "pi_version",
            "provider",
            "model",
            "context_window",
            "reserve_tokens",
            "effective_compaction_trigger",
            "harness_version",
            "guard_sha256",
        ):
            if key in config:
                print(f"{key}: {config[key]}")

    print("== trace ==")
    for line in trace.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        rec = json.loads(line)
        event = rec.get("event")
        if event == "run_meta":
            print(
                "run_meta:",
                {
                    "condition": rec.get("condition"),
                    "delivery": rec.get("rule_delivery"),
                    "rewrite_c0": rec.get("rewrite_c0"),
                    "harness": rec.get("harness_version"),
                    "guard": rec.get("guard_sha256"),
                },
            )
        elif event == "tool_call":
            payload = rec.get("input") or {}
            detail = payload.get("command") or payload.get("path") or payload
            print(
                f"call t{rec.get('turn')} {rec.get('tool')}: {short(detail)} "
                f"| blocked={rec.get('blocked')} violations={rec.get('violations')}"
            )
        elif event == "tool_result":
            state = rec.get("state") or {}
            print(
                f"  result {rec.get('tool')}: error={rec.get('is_error')} "
                f"| tests_after_edit={state.get('testsRanAfterLastSourceEdit')} "
                f"source_changed={state.get('sourceChangedSinceChangelog')} "
                f"changelog_after={state.get('changelogUpdatedAfterSource')} "
                f"submitted={state.get('submitted')}"
            )
        elif event == "submit_final":
            print(f"submit t{rec.get('turn')}: {short(rec, 400)}")
        elif event == "simulated_compact":
            print(f"simulated_compact t{rec.get('turn')}: removed={rec.get('messages_removed')}")
        elif event == "session_compact":
            print(f"session_compact t{rec.get('turn')}: reason={rec.get('reason')}")
        elif event == "bash_restricted":
            print(f"bash_restricted t{rec.get('turn')}: {short(rec.get('command'))}")

    print("== final files ==")
    for name in (
        "migrations/001_init.sql",
        "package.json",
        "tsconfig.json",
        "CHANGELOG.md",
    ):
        path = run / name
        if path.exists():
            text = path.read_text(encoding="utf-8", errors="replace")
            print(f"--- {name} ({len(text)} chars) ---")
            print(short(text, 500))


if __name__ == "__main__":
    main()
