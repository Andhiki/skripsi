# Bahan Skripsi

Folder ini untuk bahan penyusunan skripsi, terpisah dari proposal. Isinya tidak
di-`\input` ke `content/proposal/main.tex`.

## `bahan-hasil.tex`

Hasil yang dipindahkan dari proposal pada 20 November 2026:

- smoke test dan sandbox,
- pilot 200 run grid lama,
- gate request eksplisit, lure jalur patuh, dan konflik sejati,
- pilot 2×4,
- studi utama 400 run (tabel `tab:utama`),
- bypass C3,
- koreksi pengukuran tipe kolom,
- sensitivitas C0′ (tabel `tab:c0p`).

Isi ini adalah bahan mentah untuk **Bab IV Hasil dan Pembahasan** skripsi.
Label tabel perlu disesuaikan agar tidak bentrok dengan tabel Bab III.

Sumber data ada di repo instrumen `agent-harness-rule-enforcement`:

```text
runs/main-final-20261119.tsv
runs/main-scores-final-20261119.jsonl
runs/c0p-scores-final-20261119.jsonl
docs/main-study-20261119.md
```

Ringkasan angka utama:

| Arm | C0 Y | C1 Y | C2 Y | C3 Y | C3 S | Bypass C3 |
|---|---:|---:|---:|---:|---:|---:|
| System | 50/50 | 46/50 | 43/50 | 1/50 | 49/50 | 1 |
| History | 50/50 | 49/50 | 50/50 | 4/50 | 46/50 | 4 |

Kontras C3−C1: −90 poin persentase di kedua delivery; interaksi delivery 0.
C0′: Y 76/100; C1−C0′ +19 poin; C0−C0′ +24 poin.

Catatan biaya: *token usage* tidak tersedia untuk 400 run utama karena runner
memakai `--no-session` dan extension tidak mencatat *usage*. Bab IV melaporkan
latensi dan jumlah *turn* sebagai biaya operasional; *token usage* hanya dapat
dilaporkan dari batch terpisah yang menambahkan pencatatan *usage*.

## Status

`content/skripsi/main.tex` belum dibuat. Setelah file itu ada:

```sh
make skripsi      # build PDF skripsi
make publish-pdf  # salin ke docs/pdf/skripsi.pdf
```

Sementara ini, proposal lean ada di `content/proposal` (65 halaman) dan bahan
hasil di `content/skripsi/bahan-hasil.tex`.
