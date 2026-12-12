# Agent instructions

Ringkas. Setiap perubahan naskah atau perkakas penulisan wajib dicatat di
[CHANGELOG.md](CHANGELOG.md).

## Changelog

Tambahkan ringkasan singkat berbahasa Indonesia ke bagian `Unreleased` di
[CHANGELOG.md](CHANGELOG.md). Kelompokkan entri di bawah `### YYYY-MM-DD`
berdasarkan tanggal perubahan dicatat, dengan tanggal terbaru di atas. Gunakan
subbagian `#### Added`, `#### Changed`, atau `#### Fixed` sesuai kebutuhan.

Wajib dicatat:

- perubahan isi bab, intisari, glosarium, dan lampiran (`content/proposal/`)
- perubahan `main.tex`: preamble, identitas, urutan front matter
- perubahan `Makefile` dan cara build
- perubahan laporan progres (`content/progress/`)
- perubahan rujukan di `chapters/daftar-pustaka.tex`

Tidak perlu dicatat: artefak build (`.aux`, `.log`, `.pdf`), format, perbaikan
typo yang tidak mengubah makna.

Kalau perubahan mengubah angka, klaim, atau cakupan penelitian, sebutkan juga
apakah laporan progres perlu disesuaikan.

## Verifikasi sebelum commit

```sh
make rebuild
```

Laporkan hasil kompilasi yang sebenarnya: jumlah halaman, jumlah error, dan
jumlah overfull box. Jangan menyatakan naskah berhasil dikompilasi tanpa
menjalankannya.

## Aturan naskah

- `template/cls/template-ta-2025.cls` adalah kelas resmi. Jangan diubah; kalau
  perlu perilaku berbeda, bungkus di `main.tex`.
- Jangan mengarang fakta, rujukan, atau metadata bibliografi. Daftar pustaka
  memakai `thebibliography` manual; tidak ada `references.bib` yang dibangkitkan.
- Jangan memakai `\cover`; kelas mereset nomor halaman di `\cover` dan
  `\titlepageind`, dan memakai keduanya menghasilkan nomor halaman ganda.
- Jangan menjalankan `make clean` saat `make watch` masih berjalan.
- Kalau `make build` gagal sekali, `latexmk` menolak membangun ulang. Pakai
  `make rebuild`.

## Arsip versi slide dan manuskrip

Setiap kali deck slide atau manuskrip dipublikasikan sebagai versi baru:

- simpan PDF slide di `docs/slides/<deck>-v<N>-<YYYYMMDD>.pdf`;
- simpan PDF manuskrip di `docs/manuscripts/<proposal|skripsi>-v<N>-<YYYYMMDD>.pdf`;
- tambahkan baris ke tabel `Riwayat versi slide` atau
  `Riwayat versi manuskrip` di `README.md` dengan versi, tanggal, tautan PDF,
  dan catatan singkat;
- jangan menimpa PDF arsip versi lama;
- catat perubahan deck atau naskah di `CHANGELOG.md`.

## Batas klaim

Naskah ini menyebut penelitian sebagai replikasi dengan perluasan. Jangan
menaikkan klaim kebaruan tanpa bukti baru, dan jangan menghapus rujukan yang
menjadi pembanding (ARCBench, Compact-Bench, TDAD, HarnessFix) hanya agar
kelihatan belum ada penelitian sebelumnya.
