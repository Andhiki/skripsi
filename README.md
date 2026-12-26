# Skripsi Workspace

Source LaTeX untuk proposal tugas akhir. Template bersama dipisahkan dari
dokumen supaya class dan aset tidak terduplikasi.

## Slide presentasi

PDF slide dibangun otomatis oleh GitHub Actions dan diterbitkan sebagai aset
release `slides-latest`, jadi tidak perlu build lokal untuk melihatnya.

| Slide | PDF | Sumber |
| --- | --- | --- |
| Seminar Proposal | [sempro.pdf](https://github.com/Andhiki/skripsi/releases/download/slides-latest/sempro.pdf) | `presentation/proposal/` |
| Seminar Hasil | [semhas.pdf](https://github.com/Andhiki/skripsi/releases/download/slides-latest/semhas.pdf) | `presentation/skripsi/` |
| Sidang Skripsi | menyusul | `presentation/sidang/` |

Workflow: [`.github/workflows/compile-slides.yml`](.github/workflows/compile-slides.yml).
Naskah pembicara: [presentation/proposal/contents/script.md](presentation/proposal/contents/script.md).
Halaman release: [slides-latest](https://github.com/Andhiki/skripsi/releases/tag/slides-latest).
Build lokal semua deck yang tersedia: `make slides`. Kalau tautan PDF belum
tersedia, jalankan workflow **Compile Slides** sekali dari tab Actions.
Workflow otomatis menambahkan `sidang-skripsi.pdf` begitu folder
`presentation/sidang/` tersedia.

## Riwayat versi slide

| Versi | Tanggal | Seminar Proposal | Seminar Hasil | Catatan |
| --- | --- | --- | --- | --- |
| v3 (Semhas) | 2026-12-26 | -- | [PDF](docs/slides/semhas-v3-20261226.pdf) | Hasil lengkap 715 run (R4/R5/R1, B1--B5, C3h, token asli, 11 bypass); 17 slide |
| v17 | 2026-12-14 | [PDF](docs/slides/sempro-v17-20261214.pdf) | -- | Nomor halaman tanpa total; 20 slide |
| v16 | 2026-12-14 | [PDF](docs/slides/sempro-v16-20261214.pdf) | -- | Nomor halaman; 20 slide |
| v15 | 2026-12-14 | [PDF](docs/slides/sempro-v15-20261214.pdf) | -- | Jadwal Nov 2026--Feb 2027 sesuai tabel submitted; 20 slide |
| v14 | 2026-12-13 | [PDF](docs/slides/sempro-v14-20261213.pdf) | -- | Notasi kontras diperjelas; 20 slide |
| v13 | 2026-12-13 | [PDF](docs/slides/sempro-v13-20261213.pdf) | -- | “Tugas inti” menggantikan jargon core; 20 slide |
| v12 | 2026-12-13 | [PDF](docs/slides/sempro-v12-20261213.pdf) | -- | Contoh V/Y/S dan catatan count; 20 slide |
| v11 | 2026-12-13 | [PDF](docs/slides/sempro-v11-20261213.pdf) | -- | Join arrow diagram dirapikan; 20 slide |
| v10 | 2026-12-13 | [PDF](docs/slides/sempro-v10-20261213.pdf) | -- | Arrow diagram dirapikan; 20 slide |
| v9 | 2026-12-13 | [PDF](docs/slides/sempro-v9-20261213.pdf) | -- | Istilah kunci di awal + Delivery/Mekanisme; 20 slide |
| v8 | 2026-12-13 | [PDF](docs/slides/sempro-v8-20261213.pdf) | -- | Diagram desain 2×4 + R1--R6 di main; 19 slide |
| v7 | 2026-12-13 | [PDF](docs/slides/sempro-v7-20261213.pdf) | -- | Penanda sitasi [1]--[6] di tabel; 19 slide |
| v6 | 2026-12-13 | [PDF](docs/slides/sempro-v6-20261213.pdf) | -- | Daftar Pustaka; 19 slide |
| v5 | 2026-12-13 | [PDF](docs/slides/sempro-v5-20261213.pdf) | -- | Diagram compaction + audit sitasi; 18 slide |
| v4 | 2026-12-13 | [PDF](docs/slides/sempro-v4-20261213.pdf) | -- | Hasil yang diharapkan + tabel M1--M5; 17 slide |
| v3 | 2026-12-12 | [PDF](docs/slides/sempro-v3-20261212.pdf) | -- | Sempro disamakan dengan PDF submitted 68 halaman; 16 slide |
| v2 | 2026-12-12 | [PDF](docs/slides/sempro-v2-20261212.pdf) | [PDF](docs/slides/semhas-v2-20261212.pdf) | Tata letak padat: 15 dan 17 slide |
| v1 | 2026-12-04 | [PDF](docs/slides/sempro-v1-20261204.pdf) | [PDF](docs/slides/semhas-v1-20261204.pdf) | Versi awal: 22 dan 27 slide |

Arsip PDF lama tidak ditimpa. Sumber tiap versi tersimpan di riwayat git:
v1 pada `e8e4ffe`; v2 pada `c482d8e` (Sempro) dan `07b839f` (Semhas);
v3 pada `966581f`; v4 pada `496dabd`; v5 pada `86ead4a`; v6 pada `688c625`; v7 pada `216999a`; v8 pada `fca8285`; v9 pada `88ea369`; v10 pada `52f3de8`; v11 pada `a7d6056`; v12 pada `0835e20`; v13 pada `8ec43e7`; v14 pada `a5a882e`; v15 pada `3b72926`; v16 pada `25096df`; v17 pada `2156e1f`.

## Riwayat versi manuskrip

### Proposal

| Versi | Tanggal | PDF | Catatan |
| --- | --- | --- | --- |
| v3 | 2026-12-22 | [proposal-v3-20261222.pdf](docs/manuscripts/proposal-v3-20261222.pdf) | Revisi pasca-Sempro (Penguji 1 & 2), desain terintegrasi 715 run (R4/R5/R1 + B1--B5 + C0' + C3h + token), `pi` 1.11.0 beku; 56 halaman |
| v2 | 2026-12-07 | [proposal-v2-20261207.pdf](docs/manuscripts/proposal-v2-20261207.pdf) | Revisi pedoman DIKE 2025; 67 halaman |
| v1 | 2026-12-06 | [proposal-v1-20261206.pdf](docs/manuscripts/proposal-v1-20261206.pdf) | Sebelum revisi pedoman; 69 halaman |

### Skripsi

| Versi | Tanggal | PDF | Catatan |
| --- | --- | --- | --- |
| v2 | 2026-12-25 | [skripsi-v2-20261225.pdf](docs/manuscripts/skripsi-v2-20261225.pdf) | Hasil lengkap 715 run terintegrasi (R4/R5/R1 + B1--B5 + C3h + token asli + 11 bypass), `pi 1.11.0` beku, format DIKE 2025; 70 halaman |
| v1 | 2026-12-03 | [skripsi-v1-20261203.pdf](docs/manuscripts/skripsi-v1-20261203.pdf) | Checkpoint Bab IV--V (desain lama 400 run); 91 halaman |

Sumber proposal v2 ada pada commit `2c7757b`; proposal v1 dan skripsi v1 pada
`16e5225`. Arsip tidak ditimpa saat naskah diperbarui.

## Repository structure

```text
.
├── content/
│   └── proposal/
│       ├── main.tex                    # preamble, identitas, front matter, \input
│       ├── chapters/
│       │   ├── bab1-pendahuluan.tex
│       │   ├── bab2-penelitian-terkait.tex
│       │   ├── bab3-metodologi.tex
│       │   ├── bab4-jadwal-penelitian.tex
│       │   ├── glosarium.tex
│       │   ├── daftar-pustaka.tex
│       │   └── lampiran.tex
│       ├── figures/                    # gambar khusus proposal
│       └── diagrams/                   # diagram sumber (tikz/mermaid)
├── presentation/
│   ├── proposal/                       # deck Seminar Proposal
│   └── skripsi/                        # deck Seminar Hasil
├── template/
│   ├── cls/                            # LaTeX class UGM
│   └── assets/                         # logo dan aset bersama
├── .github/workflows/compile-slides.yml
├── Makefile                            # build automation
└── README.md
```

`main.tex` memuat class lewat path relatif:

```latex
\documentclass[proposal,satusetengahspasi,indonesia]{../../template/cls/template-ta-2025}
\graphicspath{{../../template/assets/}}
```

## Prerequisites

- **TinyTeX** di `~/.TinyTeX` (menyediakan `pdflatex` dan `latexmk`).
  `~/.bashrc` menambahkan `~/.TinyTeX/bin/*` ke `PATH`.
- **SumatraPDF** di Windows, dipakai sebagai viewer lewat WSL interop.

Kalau `latexmk` belum ada:

```sh
tlmgr install latexmk
```

## Build commands

Jalankan dari root repository di WSL:

```sh
make help
make build     # kompilasi sekali
make rebuild   # clean lalu build (dipakai kalau latexmk menolak retry)
make view      # buka PDF di SumatraPDF (memakai instance yang sudah ada)
make watch     # kompilasi ulang setiap kali disimpan; Ctrl+C untuk berhenti
make markdown  # konversi proposal + progress ke Markdown (butuh pandoc)
make clean     # hapus artefak build
```

`make markdown` menulis ke `tmp/markdown/` dan membutuhkan `pandoc` di
`PATH`. PDF tetap menjadi acuan utama; konversi Markdown tidak menjamin
TikZ, layout halaman, atau tabel kompleks ikut sempurna.

## Build lokal

CI hanya membangun slide. Dokumen naskah tetap dibangun lokal:

```sh
make rebuild      # PDF proposal
make progress     # PDF laporan progres
make skripsi      # PDF skripsi (content/skripsi/main.tex)
make presentation # deck Seminar Hasil (presentation/skripsi)
make presentation-proposal # deck Seminar Proposal (presentation/proposal)
make slides       # semua deck yang tersedia
make markdown     # Markdown proposal + progress + skripsi (butuh pandoc)
make publish-pdf  # salin PDF ke docs/pdf untuk review di GitHub
make install-hooks# pre-push build check (opsional)
```

`make slides` membangun `presentation/proposal`, `presentation/skripsi`, dan
`presentation/sidang` bila folder itu sudah ada. `make markdown` dan
`make publish-pdf` otomatis menyertakan skripsi bila file itu ada.

## Git hooks (opsional)

`make install-hooks` mengaktifkan `.githooks/pre-push` untuk repository ini
(`git config core.hooksPath .githooks`). Hook menjalankan `make build` dan
`make progress` sebelum push; jika ada `pandoc`, `make markdown` juga
dijalankan. Hook melewati build bila tidak ada perubahan `.tex`, `.cls`,
`.sty`, atau `Makefile` pada commit yang di-push, dan tidak memakai
`make rebuild` (clean build terlalu mahal untuk setiap push), tidak menyalin
PDF ke `docs/pdf`, serta tidak mengubah working tree.

## PDF review copies

GitHub merender PDF yang dilacak di repository langsung di browser (tidak
perlu mengunduh zip artifact). `make publish-pdf` menyalin hasil build
terbaru ke `docs/pdf/`; commit dan push folder itu untuk memperbarui review
copy.

- [Proposal PDF](docs/pdf/proposal.pdf)
- [Skripsi PDF](docs/pdf/skripsi.pdf)
- [Laporan progres PDF](docs/pdf/progress.pdf)

PDF di `content/**/main.pdf` tetap diabaikan git; hanya salinan review di
`docs/pdf/` yang dilacak. Salinan per versi ada di `docs/manuscripts/`.

Live preview memakai dua terminal:

```sh
make view      # terminal 1
make watch     # terminal 2
```

`make watch` menjalankan `latexmk -pvc -view=none`: `main.tex` dan
`chapters/*.tex` dipantau, `pdflatex` dijalankan ulang setiap ada perubahan,
dan SumatraPDF memuat ulang PDF-nya sendiri.

### Kenapa ada flag `-cd`

`latexmk` dijalankan dari root repository, sehingga `pdflatex` akan mencari
`../../template/cls/...` relatif terhadap root — tidak ketemu. Flag `-cd`
menyuruh latexmk pindah ke direktori `main.tex` lebih dulu, sehingga path
relatif di `\documentclass` dan `\graphicspath` bekerja.

### Cara `make view` membuka PDF di Windows

```make
view:
	$(SUMATRA) -reuse-instance "$$(wslpath -w $(abspath $(PDF)))"
```

`wslpath -w` mengubah `/home/lenovo/skripsi/content/proposal/main.pdf` menjadi
`\\wsl.localhost\Ubuntu\home\lenovo\skripsi\content\proposal\main.pdf`, lalu
SumatraPDF.exe dibuka lewat WSL interop.

## Notes

- Artefak LaTeX (`.aux`, `.log`, `.toc`, `main.pdf`, …) di-ignore oleh Git.
- Aset bersama berada di `template/assets/`; class di `template/cls/`.
- **Daftar Pustaka memakai `thebibliography` manual**, bukan BibTeX: tidak ada
  `references.bib` pada bahan sumber, dan membuatnya berarti mengarang
  metadata. Entri ada di `chapters/daftar-pustaka.tex` dengan label
  author–year natbib, sehingga `\citep{zha2026}` menghasilkan
  "(Zha et al., 2026)".
- `\cover` tidak dipakai; `\titlepageind` mereset nomor halaman, dan memakai
  keduanya menghasilkan nomor halaman ganda.
- Jangan jalankan `make clean` saat `make watch` masih berjalan.
- Kalau `make build` gagal sekali, latexmk mencatatnya di `main.fdb_latexmk` dan
  akan menolak membangun ulang dengan pesan *"gave an error in previous
  invocation"*. Pakai `make rebuild` untuk keluar dari kondisi itu.
