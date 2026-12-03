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
C0′ batch A (di-skor ulang dengan hidden test lengkap): Y 92/100, 8 task-loss;
C1−C0′ +3 poin, C0−C0′ +8 poin. Batch B (24 Nov): Y 99/100, 1 task-loss;
C1−C0′ −4 poin, C0−C0′ +1 poin. Angka lama 76/100 dan +19/+24 adalah artefak
16 run tanpa `test/hidden`; jangan dipakai.

Catatan biaya: *token usage* tidak tersedia untuk 400 run utama karena runner
memakai `--no-session` dan extension tidak mencatat *usage*. Bab IV melaporkan
latensi dan jumlah *turn* sebagai biaya operasional; *token usage* hanya dapat
dilaporkan dari batch terpisah yang menambahkan pencatatan *usage*.

## Status

`content/skripsi/main.tex` sudah ada dan dapat dibangun dengan:

```sh
make skripsi      # build PDF skripsi
make publish-pdf  # salin ke docs/pdf/skripsi.pdf
```

Build 3 Desember 2026: 91 halaman, 0 error, 0 overfull box, 7 underfull box.

Status isi:

- Front matter: sampul, halaman judul, halaman pengesahan, pernyataan, kata
  pengantar, daftar isi/gambar/tabel, intisari, dan abstract sudah ada.
  Tanggal ujian dan nama penguji masih placeholder dan **harus diisi** setelah
  ditetapkan.
- Bab I--III masih merupakan adaptasi dari proposal. Tense dan klaim sudah
  diubah sebagian, tetapi perlu penyuntingan penuh sebelum sidang.
- Bab IV diambil dari `bahan-hasil.tex` dan dilengkapi outcome sekunder,
  audit *false block*, koreksi pengukuran, sensitivitas C0′, serta pembahasan
  RQ1--RQ5.
- Bab V berisi kesimpulan, kontribusi, batas, dan saran.
- Glosarium, daftar pustaka, dan lampiran masih memakai versi proposal; label
  tabel lampiran perlu dicek ulang.

Validasi manual 20% *trace* oleh dua koder masih belum selesai. Angka
*false block* 0/481 di Bab IV adalah audit otomatis, bukan hasil kappa.
