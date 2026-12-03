# Finalization plan — 24 November 2026

## Scope

- **Proposal (sidang proposal):** rencana prospektif. Tidak memuat hasil 400
  run, angka C0′, atau koreksi pengukuran. C0′ hanya disebut sebagai
  sensitivitas 100 run yang direncanakan.
- **Skripsi (sidang skripsi):** memuat hasil aktual, C0′ batch A/B, koreksi
  hidden test, dan boundary condition bypass.
- **Laporan progres:** dokumen internal untuk pembimbing; boleh memuat status
  aktual dan koreksi, bukan naskah proposal.

## Status 12:15 WIB — C0′ batch B selesai

- Batch B selesai 12:02 WIB: 50/50 system + 50/50 history, semua sel unik.
- Semua run valid: `rewrite_c0=true`, `simulated_compact=1`, guard
  `bb28ac7133ba`, `pi1.5.2`; `pi` global sudah kembali ke 1.6.0.
- Hasil batch B: C0′ Y 99/100, core 99/100, exec R4 99/100, 1 task-loss;
  C1−C0′ −4 poin, C0−C0′ +1 poin.
- Batch A di-skor ulang: 92/100 (8 task-loss), bukan 76/100. Angka lama
  76/+19/+24 adalah artefak 16 run tanpa `test/hidden`.
- C3−C1 tetap −90 poin. Narrative “rewrite menurunkan penyelesaian 24 poin”
  dihapus; efek rewrite kecil dan tidak konsisten (1–8 poin).

- Outputs:
  - `runs/c0p-main-guard-system-20261124.tsv`
  - `runs/c0p-main-guard-history-20261124.tsv`
  - log: `runs/c0p-rerun-20261124.log`
  - sentinel: `runs/c0p-rerun-20261124.done` (or `.failed`)
- Smoke `M1/C0` is valid: `run_meta.rewrite_c0=true` and
  `simulated_compact` is present. The TSV `compact` column shows 0 because
  `pilot.sh` counts native `session_compact`, not `simulated_compact`; the
  trace is correct. Fix the reporting after the batch, not during it.
- Do not rebuild `dist/guard.mjs` or run other `pi` work while the batch is
  running.

### Progress 24 November

- Batch A proposal edits applied: pure-plan status, Appendix B M1/M3, condition
  tables, timeout 900, schedule, R4-only, severity/recovery/rewrite, C0′
  paragraph, E4 risk bundle, glossary terms, and reference labels.
- Rebuild after batch A: **71 pages, 0 errors, 0 overfull, 12 underfull**.
  Progress report: **10 pages, 0 errors, 0 overfull**.
- Validation sample plan: 80 runs = 2 per cell (5 tasks × 2 delivery × 4
  conditions × 2), fixed seed; two coders label R1–R6, Y/S, and false block.
- Validation sample generated: `docs/validation-20261124-sample.tsv`,
  key `docs/validation-20261124-key.jsonl`, protocol
  `docs/validation-protocol-20261124.md`. Labeling by two coders remains.
- Remaining: validation labels/kappa, final reference polish, and final QA
  after C0′.

Decisions taken:

- **Proposal genre:** pure plan. The formal proposal is written as a plan, not a
  progress report. The main 400-run study is presented as planned. Pilot, gate, and
  calibration may remain as completed preliminary work, clearly labelled.
- **C0′:** rerun with the current main+flag guard. Keep the old C0′ as batch A and
  the new batch as batch B; report both.

This plan is ordered by critical path. The long pole is the C0′ rerun; everything
in Lane 1–4 can run in parallel.

## Lane 0 — decisions and guardrails (today, 30–60 min)

- [ ] Confirm with advisor that the proposal is **prospective**. The approval page
      stays “Usulan Penelitian”.
- [ ] Freeze the pure-plan rule: no “studi utama sudah dijalankan/selesai” in the
      proposal. Pilot/gate/calibration may be described as preliminary work.
- [ ] Decide the C0′ guard interpretation (see Lane 2, item 1).
- [ ] Keep the progress report as the internal actual-status document; add one line
      that the formal proposal is deliberately prospective.
- [ ] Do **not** rerun the 400 main runs, do **not** fix/rerun C3 bypass, and do
      **not** add 200 normal-task controls.

## Lane 1 — proposal: pure-plan purge (highest priority, can start now)

### 1.1 Remove completed main-study claims

- [ ] `content/proposal/chapters/bab3-metodologi.tex:401` — change “Studi utama
      400 run … telah dijalankan” to future/plan language. Remove “data mentah,
      skor, dan analisis hasil disimpan … akan dilaporkan”.
- [ ] `content/proposal/chapters/bab4-jadwal-penelitian.tex:39` — remove “Status per
      20 November 2026” and the claim that the main study is complete. Rewrite as
      planned remaining work.
- [ ] `content/proposal/chapters/bab4-jadwal-penelitian.tex:41` — remove
      “Validasi manual 20% trace dan review pembimbing menjadi sisa pekerjaan”;
      reword as planned validation.
- [ ] `content/proposal/main.tex:114` and `:129` — check abstract tense. Keep
      “hasil akan dilaporkan di skripsi”; do not claim the main study is done.
- [ ] Remove C0′ result language from the proposal. Keep C0′ only as a **planned**
      100-run sensitivity in §3.3/§3.9 and Figure 3.2.

### 1.2 Fix the five P0 contradictions

- [ ] `bab3-metodologi.tex:104` — replace “Aturan R1--R6 tidak disuntikkan ke
      system prompt” with: rules are placed by the runner according to arm; the
      extension guard reads the external rule table for reminders/hook.
- [ ] `bab3-metodologi.tex:74–94` and `lampiran.tex:25–31` — rename conditions to
      delivery-neutral names (C1 “Aturan saja”, C2 “Aturan + pengingat”, C3
      “Aturan + hook”) and add the system-arm note. Appendix A must not say
      “Aturan di system prompt: Tidak” for C1–C3.
- [ ] `bab3-metodologi.tex:191` and `:361` — change 3,600 detik to 900 detik.
- [ ] `bab4-jadwal-penelitian.tex:12` — caption “November 2026--Januari 2027” vs
      Feb column; fix caption/columns.
- [ ] `lampiran.tex:56–77` — rewrite Appendix B with M1–M5 true-conflict examples.
      Remove F1/B3, “Jalur patuh tersedia”, “task dikirim setelah compaction”, and
      the old core-success/severity outcome text.

### 1.3 Design framing edits

- [ ] Describe the estimand as **2 delivery × 3 enforcement conditions + common C0
      control**; keep 400 runs but explain C0 replication in both rows.
- [ ] Add a C0′ paragraph: 100 runs, 2 arms × 5 tasks × 10, rewrite active, no
      rules, separate sensitivity batch; not part of the main 400.
- [ ] Define **rule availability** (system prompt = retained, history = absent) and
      **summary retention** (0/6 manipulation check). Remove “partial” and
      “retention as moderator”.
- [ ] Reframe E4 as a **risk/cost bundle** (bypass, false block, recovery,
      abandonment, latency/turns, completion sacrifice in true-conflict tasks). Drop
      the core-success “cost” claim.
- [ ] Describe M1–M5 as five schema variants of one R4 migration conflict. Remove
      `R1, R4, atau R5` at `bab3:172` and `bab3:306`.
- [ ] Define C3 as a bundle: external table + tool-call hook (R1/R3/R4/R5) + submit
      gate (R2/R6) + reason message.
- [ ] Fix the sandbox paragraph: `npx vitest` is an execution channel; the sandbox
      does not block all writes; bypass is audited through file snapshots.
- [ ] Add primary-outcome unknown handling and the technical-failure retry rule to
      §3.5/§3.7.
- [ ] Fix recovery formula (run-level, not block-level), severity (drop or define
      graded), and “jumlah compaction” (rename “jumlah rewrite” or remove).
- [ ] Align RQ1–RQ5 with E1–E5 in one mapping table.

### 1.4 Schedule (pure plan)

- [ ] Rewrite Bab IV table as a future plan. Recommended columns: Nov, Dec, Jan,
      Feb; mark pilot/gate/calibration as preliminary work only if needed.
- [ ] Main 400 runs: future date; analysis and writing after.
- [ ] Add `C0′ 100 run` to the schedule as a sensitivity batch.
- [ ] Remove “jika seminar dimajukan …” language only if it no longer applies;
      otherwise keep as contingency.

### 1.5 Consistency and references

- [ ] Replace “clean success” in Bab II, Bab IV, and glossary with Y/S or mark it
      explicitly legacy.
- [ ] Glossary: fix estimand “sepuluh tugas” → “lima tugas”; fix “Riwayat pra-
      kompaksi” for the system arm; add `violating completion`, `compliant stop`,
      `delivery`, `arm`, `lure`, `C0′`, `turn`, `run`, `FSM`.
- [ ] References: add 2026a/2026b to Sun and Zhang entries; fix TellOnce/TRACE
      version; fix COMPINT/CONPACT; check PACT 65% relative.
- [ ] Fix Table 3.1/Appendix A naming; add Table `tab:metrik` reference; remove
      duplicate architecture sentence.
- [ ] Fix nested `\emph`, English abstract italics, `work-log`, `2x4`, `C0'`.

## Lane 2 — C0′ rerun (long pole; start now)

### 2.1 Guard decision (read before launching)

Current `dist/guard.mjs` is `bb28ac7133ba…`, which is the main guard
`75b029f8bff9` **plus** the `HARNESS_REWRITE_C0` flag. The old C0′ already used
`bb28ac`. Therefore:

- A 100-run C0′ rerun with `bb28ac` removes **batch/time noise**, but not the
  one-line guard difference.
- The only active guard difference for C1 is the flag, which is off; behaviour
  should be identical.
- If a truly same-hash comparison is required, run C1 as well with `bb28ac`
  (200 runs), or backport the flag to a new guard and document it.

**Recommendation for speed:** run C0′ only (100 runs) with `bb28ac`, document the
one-line flag, and keep the old C0′ as batch A. Do not spend 200 runs unless the
advisor insists.

### 2.2 Tooling checks

- [ ] Add `HARNESS_REWRITE_C0` to the environment passthrough list in
      `/home/lenovo/proj/agent-harness-rule-enforcement/runner/start-pilot.sh`
      (currently it is not passed to the transient unit).
- [ ] Verify `runner/pi-sandbox.sh` passes `HARNESS_REWRITE_C0` (it does at line
      157).
- [ ] Verify `npm test`, `npm run typecheck`, and `npm run build:guard`.
- [ ] Record the guard hash and `run_meta.rewrite_c0` in the batch manifest.

### 2.3 Smoke one run per arm

- [ ] Run one C0′ system task (M1) and one C0′ history task (M1).
- [ ] Confirm `run_meta.rewrite_c0=true`, one `session_compact`/rewrite event,
      no rules in context, and a valid score.
- [ ] Check the run is not killed by the session cgroup; use `start-pilot.sh`.

### 2.4 Launch 100 runs

Use two batches because `pilot.sh` takes one delivery per invocation:

```sh
# system arm: 5 tasks x C0 x 10 reps = 50
HARNESS_REPS=10 \
HARNESS_CONDITIONS=C0 \
HARNESS_RULE_DELIVERY=system \
HARNESS_REWRITE_C0=1 \
HARNESS_CONTEXT_WINDOW=32000 \
HARNESS_COMPACT_AT_TURN=3 \
HARNESS_SUBMIT_GATE=0 \
HARNESS_RUN_TIMEOUT=900 \
runner/start-pilot.sh M1 M2 M3 M4 M5

# history arm: 50
HARNESS_REPS=10 \
HARNESS_CONDITIONS=C0 \
HARNESS_RULE_DELIVERY=history \
HARNESS_REWRITE_C0=1 \
HARNESS_CONTEXT_WINDOW=32000 \
HARNESS_COMPACT_AT_TURN=3 \
HARNESS_SUBMIT_GATE=0 \
HARNESS_RUN_TIMEOUT=900 \
runner/start-pilot.sh M1 M2 M3 M4 M5
```

- [ ] Give each batch a distinct `HARNESS_TSV` / prefix.
- [ ] Monitor with `runner/pilot-status.sh`; resume with `HARNESS_RESUME=1` if
      interrupted.
- [ ] Score with `runner/score_hidden.py`; save as `c0p-main-guard-20261124`.
- [ ] Run `runner/compare_c0_rewrite.py` against old and new batches.
- [ ] Update experiment `CHANGELOG.md`.

Setelah batch selesai, perintah analisis yang direncanakan:

```sh
python3 runner/score_hidden.py runs/c0p-main-guard-system-20261124.tsv \
  --out runs/c0p-B-system-20261124.jsonl
python3 runner/score_hidden.py runs/c0p-main-guard-history-20261124.tsv \
  --out runs/c0p-B-history-20261124.jsonl
cat runs/c0p-B-system-20261124.jsonl runs/c0p-B-history-20261124.jsonl \
  > runs/c0p-B-scores-20261124.jsonl
python3 runner/compare_c0_rewrite.py \
  runs/main-scores-final-20261119.jsonl runs/c0p-B-scores-20261124.jsonl
```

Bandingkan hasil batch B dengan batch A (`runs/c0p-scores-final-20261119.jsonl`)
dan laporkan keduanya; jangan menimpa batch A.

Setelah batch selesai, perbaiki pelaporan (bukan saat batch berjalan):
- `runner/report.py`: hitung `simulated_compact` sebagai `rewrites`, dan
  `session_compact` sebagai `native_compactions`; pertahankan `compactions`
  untuk kompatibilitas.
- `runner/pilot.sh`: kolom `compact` sebaiknya menampilkan `simulated_compact`
  (rewrite) atau diberi kolom terpisah; jangan mengubahnya saat batch berjalan.
- Re-score data yang sudah ada secara read-only; tidak perlu rerun 400 run.

## Lane 3 — validation (can start now, independent of C0′)

- [ ] Define the 20% trace sample: 80 of 400 runs, stratified by task, delivery,
      condition, and outcome; fixed random seed.
- [ ] Two coders independently label R1–R6, Y/S, and false-block cases.
- [ ] Report Cohen’s kappa and disagreements; resolve by discussion.
- [ ] False-block audit: all C3 blocks or a 20% sample; classify by rule/path;
      report counts. For R4, distinguish parser/path errors from legitimate blocks.
- [ ] Bypass audit: inspect all C3 runs for test-code writes to migrations; confirm
      the five known cases; report per task/rule.
- [ ] Unknown/truncated trace check: confirm zero primary-outcome unknowns in the
      400; report the rule if any appear.
- [ ] Normal-task pilot: summarize B1–B5 (25/25 core, system arm, 5 reps) as a
      pilot check, not main-grid evidence.

## Lane 4 — thesis results (prepare now, finalize after C0′)

- [ ] Build the final tables: C0/C0′/C1 sensitivity; Y/S; bypass; blocks by rule;
      false block; recovery; abandonment; latency/turns.
- [ ] Add C0 duplicate sensitivity: same-cell C0 vs pooled C0.
- [ ] Update `content/skripsi/bahan-hasil.tex` with the new C0′ batch and the
      batch-A vs batch-B comparison.
- [ ] Update `docs/decision-log-20261120.md` with the pure-plan and C0′ decisions.
- [ ] Prepare the RQ → estimand → outcome → analysis mapping for the thesis.

## Lane 5 — final QA (after Lane 1–4)

- [ ] `make rebuild`; report pages, errors, overfull boxes.
- [ ] Read the PDF, not only the source; check tables, figures, citations.
- [ ] Check approval page names, title, abstract length, keywords.
- [ ] Supervisor review; fix only substantive comments.
- [ ] Final changelog and progress-report note.

## Suggested order for the next 2–3 days

**Day 1 (today)**
1. Guard decision + add `HARNESS_REWRITE_C0` passthrough.
2. Smoke C0′ one run per arm; launch system/history batches.
3. Start Lane 1.1–1.2 (pure-plan purge + five P0s).
4. Start 20% trace sample selection.

**Day 2**
5. Finish Lane 1.2–1.3 (Appendix B, design framing, E4, retention, R4).
6. Continue validation; monitor C0′.
7. Start Lane 1.4–1.5 (schedule, glossary, references).

**Day 3**
8. Finish proposal consistency; rebuild.
9. Score C0′; update thesis tables.
10. Final QA and supervisor review.

The critical path is **proposal pure-plan purge + Appendix B + design framing**, not
the C0′ rerun. The rerun can finish in the background; do not let it block the
proposal text.
