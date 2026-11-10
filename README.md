# Skripsi Workspace

Source LaTeX untuk proposal tugas akhir. Template bersama dipisahkan dari
dokumen supaya class dan aset tidak terduplikasi.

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
├── template/
│   ├── cls/                            # LaTeX class UGM
│   └── assets/                         # logo dan aset bersama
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
make clean     # hapus artefak build
```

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
