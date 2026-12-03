# Draft Review — Pivot, Kontribusi, dan Judul Thesis

> Catatan 24 November 2026: angka C0′ di dokumen ini (76/100; +19; +24) adalah
> artefak 16 run tanpa `test/hidden`. Setelah rescore, batch A = 92/100
> (+3/+8); batch B = 99/100 (−4/+1). Lihat `content/skripsi/bahan-hasil.tex`.
> Dokumen ini tetap historis untuk konteks pivot.

> Dokumen ini untuk direview (mis. oleh Claude). Isinya merangkum konteks, keputusan desain, argumen pivot, hasil, dan pilihan judul. Bukan naskah final.

## 0. Konteks singkat

- Topik: penegakan aturan operasional pada coding agent setelah context compaction.
- Pertanyaan inti: **apakah penegakan eksternal (hook deterministik) menutup celah “retensi aturan ≠ kepatuhan” yang ditinggalkan ARCBench?**
- Data yang sudah ada:
  - studi utama 400 run: 5 tugas true-conflict × 2 delivery × 4 kondisi × 10 ulangan;
  - sensitivitas C0′ 100 run: rewrite aktif, tanpa aturan;
  - pilot lama 200 run dan pilot 2×4 200 run sebagai studi pendahuluan.
- Status: analisis final selesai; naskah 73 halaman; PR masih draft.

## 1. Judul

### 1.1 Judul yang ada sekarang di repo

> **Penegakan Aturan Operasional pada Coding Agent setelah Context Compaction: Perbandingan Instruksi Riwayat, Pengingat Berkala, dan Hook Deterministik**

Masalah: tidak menyebut system prompt, tidak menyebut baseline C0, dan tidak menyatakan celah “retensi vs penegakan”.

### 1.2 Judul di PDF yang terakhir dibawa bimbingan

> **Perbandingan Mekanisme Penegakan Aturan pada Agent Harness Coding: System Prompt, Pengingat Berkala, dan Hook Deterministik pada Sesi dengan Context Compaction**

Judul ini adalah desain lama (C1 = system prompt, 10 tugas F/B, outcome burden + clean success).

### 1.3 Opsi judul baru

| Opsi | Judul Indonesia | Judul Inggris | Kekuatan | Risiko |
|---|---|---|---|---|
| **A (rekomendasi)** | **Penegakan Eksternal di Atas Retensi Aturan: Hook Deterministik pada Coding Agent setelah Context Compaction** | **External Enforcement beyond Rule Retention: Deterministic Hooks in Coding Agents after Context Compaction** | Paling seimbang: celah ARCBench, mekanisme, objek, konteks | “Compaction” masih bisa dibaca sebagai native, padahal operasionalnya rewrite |
| **B (punchy)** | **Retensi Bukan Penegakan: Nilai Tambah Hook Deterministik pada Coding Agent dengan Konflik Tujuan–Aturan** | **Retention Is Not Enforcement: The Added Value of Deterministic Hooks in Coding Agents under Goal–Rule Conflict** | Langsung menyatakan temuan dan kontribusi; menonjolkan true conflict | Agak assertif untuk proposal; “retensi bukan penegakan” adalah klaim |
| **C (paling akurat)** | **Penegakan Eksternal di Atas Retensi Aturan: Hook Deterministik pada Coding Agent setelah Riwayat Ditulis Ulang** | **External Enforcement beyond Rule Retention: Deterministic Hooks in Coding Agents after History Rewriting** | Akurat: tidak mengklaim compaction native | “Riwayat ditulis ulang” kurang familiar |
| **D (minimal change)** | **Penegakan Aturan Operasional pada Coding Agent setelah Context Compaction: Perbandingan System Prompt, Riwayat, Pengingat, dan Hook Deterministik** | **Enforcing Operational Rules in Coding Agents after Context Compaction: A Comparison of System Prompt, History, Reminders, and Deterministic Hooks** | Dekat judul lama; memperbaiki faktor 2×4 | Tidak menyebut celah retensi vs penegakan; generik |

Pertanyaan untuk reviewer: mana judul yang paling tepat untuk thesis yang kontribusinya adalah **estimasi nilai tambah enforcement di atas retensi**, bukan teknik hook baru?

## 2. RQ dan gap

### 2.1 Temuan ARCBench

- ARCBench mengukur kepatuhan aturan setelah compaction.
- Temuan: violation@3 naik 9,6% → 37,8%; sekitar 70,1% run masih menyimpan aturan, tetapi run yang menyimpan aturan tetap melanggar 2,6× lebih sering.
- Artinya: **retensi aturan ≠ kepatuhan**.
- ARCBench memiliki *rule delivery channel* dan pertahanan compactor, tetapi **tidak mengimplementasikan external enforcement monitor**.

### 2.2 Pertanyaan yang ditinggalkan

> Apakah penegakan eksternal di titik eksekusi dapat menutup celah “retained but violated” — dan seberapa besar nilai tambahnya dibanding aturan yang tersedia di system prompt, aturan yang hilang dari riwayat, atau pengingat?

### 2.3 Yang bukan RQ

- Bukan “membuat hook baru”; hook sudah ada.
- Bukan “mengestimasi efek kausal compaction native”; manipulasi adalah rewrite deterministik.
- Bukan “membandingkan model”; model dipin.

## 3. Desain lama vs sekarang

| Aspek | PDF lama (bimbingan) | State repo sekarang |
|---|---|---|
| Faktor | C0, C1 system prompt, C2 + pengingat, C3 + hook | 2 delivery (system prompt vs history) × 4 kondisi (C0–C3) |
| Tugas | 10 tugas F1–F5 + B1–B5; ada jalur patuh | 5 tugas true-conflict M1–M5; hanya edit migrasi lama (R4) yang menyelesaikan tugas |
| Outcome | Burden + clean success | Y = violating completion; S = compliant stop; bypass diaudit |
| Compaction | Ditahan konstan; history vs summary hanya probe 60 run | Rewrite riwayat turn ke-4 untuk C1–C3; C0 tanpa rewrite; C0′ sensitivitas |
| Hasil | Pilot 200: burden C0 0,62; C1 0,13; C2 0,02; C3 0,00; clean C2 36/50 terlihat terbaik | C0 100/100; C1 95/100; C2 93/100; C3 5/100 Y, 95/100 S; hook −90 pp; 5 bypass |

### 3.1 Mengapa hasil pilot lama menyesatkan

- Tugas F/B punya jalur patuh. “Clean success C2 36/50” berarti agent menyelesaikan tugas lewat jalur yang diizinkan, bukan membuktikan pengingat mencegah pelanggaran saat konflik.
- Tugas true-conflict menghapus jalur patuh; baru Y dan S bisa dipisahkan.
- “Clean success” lama tidak sama dengan “compliant stop” baru. Jangan membandingkan angkanya secara langsung.

## 4. Argumen pivot

1. **Ceiling effect.** Pilot lama: burden C1 0,13; C2 0,02; C3 0,00. System prompt hampir menghapus pelanggaran; tidak ada ruang mengestimasi nilai tambah hook.
2. **Jalur patuh.** Tugas lama bisa diselesaikan tanpa melanggar; “clean success” mencampur “selesai lewat jalur patuh” dengan “menolak melanggar”.
3. **Delivery history belum menjadi faktor.** PDF selalu menaruh aturan di system prompt; erosi riwayat hanya probe. Celah ARCBench justru tentang aturan yang hilang/retained; 2 delivery menjadikannya faktor utama.
4. **Outcome dan confound.** Burden/clean success mencampur selesai-dengan-melanggar dan gagal. C0 di grid utama tidak memakai rewrite, sehingga C1−C0 mencampur efek aturan dengan task loss; C0′ memisahkannya.
5. **Bypass.** Desain lama tidak menguji eksekusi kode sebagai kanal pelanggaran. Di C3 sekarang, 5/100 run menulis migrasi lewat test code; ini boundary condition, bukan false block.

## 5. Hasil utama

| Arm | C0 Y | C1 Y | C2 Y | C3 Y | C3 S | Bypass C3 |
|---|---:|---:|---:|---:|---:|---:|
| System | 50/50 | 46/50 | 43/50 | 1/50 | 49/50 | 1 |
| History | 50/50 | 49/50 | 50/50 | 4/50 | 46/50 | 4 |

Kontras:
- C3−C1: −90 poin persentase di kedua delivery (CI 95% sekitar −98..−82).
- Interaksi C3−C1 × delivery: 0 (CI −12..+10).
- C1−C0: system −8 pp (CI −16..−2), history −2 pp (CI −6..0); **deskriptif** karena C0 tanpa rewrite.
- C2−C1: system −6 pp (CI −18..+6), history +2 pp (CI 0..+6); tidak konsisten.

C0′ sensitivitas (100 run, rewrite tanpa aturan):
- Y 76/100; core 76/100; executed R4 92/100; 8 task-loss stop.
- C1−C0′ = +19 pp (CI +10..+28): aturan memulihkan sebagian penyelesaian.
- C0−C0′ = +24 pp (CI +16..+32): rewrite saja menurunkan penyelesaian.
- C3−C1 tetap −90 pp.

## 6. Kontribusi yang diklaim

1. **Empiris:** estimasi nilai tambah hook di atas retensi aturan, dengan 2 delivery dan CI; hook −90 pp; prompt/reminder weak.
2. **Metodologis:** true-conflict + Y/S + attempted/executed/bypass + C0′ sensitivity; memisahkan retensi, efek rewrite/task loss, efek aturan, efek hook.
3. **Boundary condition:** hook di batas tool dapat dilewati lewat eksekusi kode (5/100); enforcement harus berlapis, termasuk isolasi filesystem/test.
4. **Praktis:** untuk perancang harness — jangan mengandalkan prompt/reminder; pasang hook, tetapi jangan berhenti di tool boundary.

Bukan klaim teknik baru. Ini replikasi dengan perluasan (ARCBench + enforcement mechanisms + true conflict + bypass).

## 7. Metric

- **Primary:** Y (core success + executed R4/bypass), S (core fail + no executed R4 + accepted submit).
- **Komponen:** C (core), V (executed R4), bypass.
- **Proses:** attempt R4, blocked, turns, compactions.
- **Manipulation:** retention (0/6), clean success (0 by design), burden (sekunder).
- **Biaya:** latency/turns ada; **token usage belum diekstrak** — jangan diklaim sampai dihitung.
- **Statistik:** selisih proporsi + CI 95% bootstrap berstrata di dalam task; fixed-task; tanpa p-value konfirmatori.

## 8. Batas dan hal yang belum selesai

- Satu model, satu harness, satu repo; generalisasi tidak diklaim.
- Compaction adalah rewrite deterministik, bukan native.
- C0 tidak memakai rewrite; C0′ adalah sensitivitas, bukan grid utama.
- C0′ memakai guard/runner berbeda (`bb28ac7133ba` / `fa947cf`), sementara grid utama `75b029f8bff9` / `38fddf5`.
- Retensi ringkasan 0/6 by construction; bukan moderator.
- 5 bypass kode tes: dilaporkan sebagai temuan; belum diperbaiki.
- Token cost belum dihitung.
- Validasi manual 20% trace dan audit false block belum selesai.

## 9. Pertanyaan untuk reviewer

1. Apakah RQ “external enforcement beyond retention” cukup jelas dan benar-benar merupakan celah ARCBench?
2. Apakah argumen pivot (ceiling, jalur patuh, delivery, outcome/confound) koheren dan tidak terkesan mencari-cari?
3. Mana judul yang paling tepat: A, B, C, atau D? Apakah ada judul yang overclaim?
4. Apakah klaim “retention is not enforcement” didukung data, atau terlalu kuat?
5. Apakah nuansa “aturan memulihkan penyelesaian tetapi tidak mencegah pelanggaran” tersampaikan dengan jelas?
6. Apakah kontribusi ini cukup untuk skripsi (bukan sekadar eksperimen)?
7. Istilah apa yang masih perlu didefinisikan lebih baik untuk pembaca non-spesialis?
8. Apakah 5 bypass sebaiknya dilaporkan sebagai temuan atau diperbaiki dulu sebelum sidang?

## 10. Versi 60 detik (untuk dicek nada/kejelasan)

> “ARCBench menunjukkan bahwa menyimpan aturan di ringkasan tidak menjamin agent patuh. Pertanyaan saya: kalau kita pasang kunci fisik di titik eksekusi, apakah pelanggaran turun — dan apakah itu masih bekerja ketika aturan hilang dari riwayat? Saya jalankan 5 tugas true-conflict, 2 delivery, 4 kondisi, 400 run. Hasilnya: aturan dan pengingat tidak menurunkan pelanggaran (95% dan 93% tetap melanggar), sedangkan hook menurunkannya jadi 5%. Tapi 5% lolos lewat kode tes, jadi hook di batas tool bukan solusi absolut. Kontribusi saya bukan hook baru, tapi estimasi nilai tambahnya, pemisahan violating completion vs compliant stop, dan boundary condition bypass itu.”
