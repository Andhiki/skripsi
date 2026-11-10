# Changelog

Catatan perubahan naskah dan perkakas penulisan. Perubahan yang belum dibekukan
dicatat di `Unreleased`, dikelompokkan berdasarkan tanggal perubahan dicatat
(`YYYY-MM-DD`), dengan tanggal terbaru di atas. Tanggal ini bukan tanggal rilis.

Riwayat sebelum changelog ini dibuat tidak tersedia: repositori git baru dibuat
pada 2026-11-10.

## Unreleased

### 2026-11-10

#### Added

- `AGENTS.md` dan `CHANGELOG.md` untuk mencatat setiap perubahan naskah dan
  perkakas penulisan.

#### Changed

- Repositori dipindahkan ke `~/proj/skripsi`; `~/skripsi` sekarang berupa symlink
  ke lokasi baru.

### 2026-11-09

#### Added

- Struktur repositori: `content/` untuk naskah, `template/` untuk kelas dan aset
  bersama, `Makefile` untuk build.
- `content/proposal/main.tex` beserta `chapters/bab1-pendahuluan.tex` sampai
  `bab4-jadwal-penelitian.tex`, `glosarium.tex`, `daftar-pustaka.tex`, dan
  `lampiran.tex`. Draf Bab I–IV lengkap, 14 rujukan tersitasi.
- `content/progress/main.tex`: laporan progres penelitian untuk pembimbing,
  berisi status per komponen, progres penulisan, verifikasi rujukan, keputusan
  desain yang berubah, dan daftar yang perlu diputuskan bersama pembimbing.
- `Makefile` dengan target `build`, `rebuild`, `view`, `watch`, dan `clean`.
  `make watch` memakai `latexmk -pvc -view=none`; `make view` membuka PDF di
  SumatraPDF lewat WSL interop.
- Daftar pustaka memakai `thebibliography` manual dengan label author–year
  natbib, bukan BibTeX, karena tidak ada `references.bib` pada bahan sumber dan
  membangkitkannya berarti mengarang metadata.
- Halaman pengesahan versi usulan (`\proposalapprovalpage`) di `main.tex`,
  karena `\approvalpage` bawaan kelas berbunyi "telah dipertahankan di depan Tim
  Penguji" dan mencetak tanggal kompilasi.
