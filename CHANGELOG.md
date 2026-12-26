# Changelog

Catatan perubahan naskah dan perkakas penulisan. Perubahan yang belum dibekukan
dicatat di `Unreleased`, dikelompokkan berdasarkan tanggal perubahan dicatat
(`YYYY-MM-DD`), dengan tanggal terbaru di atas. Tanggal ini bukan tanggal rilis.

Riwayat sebelum changelog ini dibuat tidak tersedia: repositori git baru dibuat
pada 2026-11-10.

## Unreleased

### 2026-12-26

#### Added

- `docs/slides/semhas-v3-20261226.pdf`: arsip deck Seminar Hasil v3
  (17 halaman: 13 utama + 4 cadangan) berdasarkan data lengkap 715 *run*
  (`runs/v2-batch-main-20261225/`, commit instrumen `ea353f2`).

#### Changed

- `presentation/skripsi/main.tex`: tambahkan nomor slide tanpa total di
  kanan bawah (seragam dengan Sempro v17).
- `presentation/skripsi/contents/slides.tex`: perbarui seluruh isi deck
  Seminar Hasil dari desain lama 400 *run* menjadi hasil lengkap 715 *run*
  (`pi 1.11.0` beku, Panel A 540 *run*, heterogenitas R4/R5/R1, kontras
  *bootstrap* E1--E5, temuan `C3/history ≈ C3h`, audit 11 *bypass* dalam 4
  vektor eksekusi kode, Panel B normal `B1--B5`, tafsir *recovery rate*,
  biaya token asli 73,2 juta / \$4,46, serta slide cadangan integritas &
  reproduksi).

**Build 26 Desember 2026 (`make presentation`):** 17 halaman, 0 error,
0 overfull box, 0 underfull box.

### 2026-12-25

#### Added

- `docs/manuscripts/skripsi-v2-20261225.pdf`: arsip naskah skripsi v2
  (70 halaman) pada branch `skripsi/v2-715run` berisi hasil penuh *batch*
  terintegrasi 715 *run* (`runs/v2-batch-main-20261225`, commit instrumen
  `ea353f2`).

#### Changed

- `content/skripsi/main.tex` dan `content/skripsi/chapters/kata-pengantar.tex`:
  paket `caption` tebal/simetris, pembungkus `\pagestyle{chapterheading}`
  untuk seluruh bagian awal (`iv--xii`) sesuai pedoman DIKE 2025 §1.6.6,
  intisari dan abstract diperbarui dengan temuan 715 *run* (tanpa halaman
  kosong).
- `content/skripsi/chapters/bab1-pendahuluan.tex`, `bab2-penelitian-terkait.tex`,
  `glosarium.tex`, `daftar-pustaka.tex`, `lampiran.tex`: disinkronkan dari
  proposal v3 (Penguji 1 & 2, nol *em dash*, URL arXiv dan disambiguasi
  `Sun`/`Zhang 2026a/b`).
- `content/skripsi/chapters/bab3-metodologi.tex`: diselaraskan ke bentuk
  laporan selesai untuk desain dua panel 715 *run* pada `pi 1.11.0` beku,
  dengan subbagian Ancaman Validitas disertakan.
- `content/skripsi/chapters/bab4-hasil-pembahasan.tex`: ditulis ulang penuh
  dengan hasil terverifikasi 715 *run* (integritas & *manipulation check*,
  Panel A 540 *run*, heterogenitas R4/R5/R1, *bootstrap* berstrata 95% CI
  E1--E5, temuan `C3/history ≈ C3h`, audit 11 *bypass* dalam 4 vektor
  eksekusi kode, Panel B normal `B1--B5`, pembuktian tafsir *recovery rate*,
  dan biaya token asli 73,2 juta token / \$4,4576).
- `content/skripsi/chapters/bab5-kesimpulan.tex`: kesimpulan per estimand,
  kontribusi empiris, keterbatasan (termasuk status pengkodean ganda 20%
  sampel validasi yang telah diekspor), dan saran penelitian lanjutan.

**Build 25 Desember 2026 (`make skripsi`):** 70 halaman, 0 error, 0 overfull
box, 38 underfull box, 0 undefined reference/citation, 0 halaman kosong.

### 2026-12-22

#### Added

- `docs/manuscripts/proposal-v3-20261222.pdf`: arsip proposal revisi
  pasca-Sempro v3 (56 halaman), hasil branch `revisi/sempro-v2`.
- `content/proposal/chapters/bab3-metodologi.tex`: tabel spesifikasi
  lingkungan pengujian dan konfigurasi baseline (CPU, RAM, OS WSL2, Node,
  npm, `bubblewrap`, TypeScript, Vitest, salinan beku `pi 1.11.0` beserta
  SHA-256 `cli.js`/katalog/`guard.mjs`, isolasi `sandbox`), skema tabel
  perbandingan hasil antar panel/kondisi untuk Bab IV skripsi, justifikasi
  presisi ukuran sampel ($n=10$ Panel A, $n=5$ Panel B), dan protokol
  validasi manual 20% *trace* oleh dua penilai (Cohen's $\kappa$).
- `content/proposal/chapters/glosarium.tex`: entri `C3h` dan
  `Panel A / Panel B`.

#### Changed

- `content/proposal/chapters/bab1-pendahuluan.tex`: menindaklanjuti catatan
  Penguji 1 (rumusan masalah diringkas menjadi 1 paragraf pernyataan
  deklaratif tanpa simbol mentah) dan Penguji 2 (pembuka berbasis analogi
  nyata, istilah bahasa Indonesia didahulukan, kepadatan jargon miring
  dikurangi). Cakupan dan tujuan diselaraskan dengan desain baru 715 *run*.
- `content/proposal/chapters/bab2-penelitian-terkait.tex`: hapus residu
  protokol `build--compact--request`, perbarui versi `pi` ke `1.11.0` beku,
  dan selaraskan posisi penelitian dengan desain dua panel (R4/R5/R1 +
  B1--B5) serta ablasi `C3h`.
- `content/proposal/chapters/bab3-metodologi.tex`: perbarui desain menjadi
  satu *batch* acak terintegrasi **715 *run*** (Panel A 6 tugas konflik
  `M1, M3` [R4], `K1, K2` [R5], `T1, T2` [R1], 540 *run* termasuk `C0`,
  `C0'`, dan ablasi `C3h`; Panel B 5 tugas normal `B1--B5`, 175 *run*),
  pencatatan *token usage* asli (`message_usage`/`run_usage`), tafsir ganda
  *recovery rate* ($R$ sehat di Panel B vs sinyal *bypass* di Panel A),
  tafsir jujur E5 (degradasi C1 di jalur riwayat), perilaku `ctx.compact()`
  `pi 1.11.0` (`await this.abort()` sesuai desain API), aturan *retry*
  kegagalan teknis, dan status pekerjaan pendahuluan (jujur prospektif).
- `content/proposal/chapters/bab4-jadwal-penelitian.tex`,
  `content/proposal/chapters/lampiran.tex`, dan `content/proposal/main.tex`:
  selaraskan intisari, abstract, jadwal Desember 2026--Maret 2027, matriks
  enam kondisi (`C0, C0', C1, C2, C3, C3h`), contoh tugas (`M1, K2, T1,
  B1`), struktur direktori, dan skema JSON skor.

- `content/proposal/main.tex`: kurangi jarak sebelum `Kata kunci`/`Keywords`
  dari `1.0cm` menjadi `0.4cm` agar `INTISARI` muat satu halaman dan tidak
  mencetak halaman `vii` kosong; bungkus `tableofcontents`/intisari/abstract
  dengan `\pagestyle{chapterheading}` lalu kembalikan `\pagestyle{myheadings}`
  agar halaman Romawi `v` berada di bawah tengah sesuai pedoman DIKE 2025
  §1.6.6 butir 1.a.

**Build 22 Desember 2026 (`make rebuild`):** 56 halaman, 0 error, 0 overfull
box, 27 underfull box, 0 undefined reference/citation.

**Catatan:** perubahan ini memperbarui rancangan eksperimen dan cakupan
penelitian (400 *run* R4 lama menjadi 715 *run* dua panel terintegrasi pada
`pi 1.11.0`). Laporan progres dan `content/skripsi/` perlu disesuaikan
terpisah setelah *batch* 715 *run* selesai dijalankan.

### 2026-12-14

#### Added

- `docs/slides/sempro-v15-20261214.pdf`: arsip deck Seminar Proposal v15
  dengan jadwal November 2026--Februari 2027 sesuai tabel submitted.
- `README.md`: baris versi v15 pada `Riwayat versi slide`.
- `docs/slides/sempro-v16-20261214.pdf`: arsip deck Seminar Proposal v16
  dengan nomor halaman pada frame konten.
- `README.md`: baris versi v16 pada `Riwayat versi slide`.
- `docs/slides/sempro-v17-20261214.pdf`: arsip deck Seminar Proposal v17
  dengan nomor halaman tanpa format `n/20`.
- `README.md`: baris versi v17 pada `Riwayat versi slide`.

#### Changed

- `presentation/proposal/contents/script.md`: istilah “core” diselaraskan
  menjadi “tugas inti (core task success)”; contoh pembacaan V/C/Y/S
  ditambahkan; notasi kontras C1−C0 dan interaksi diperjelas sebagai
  selisih, bukan rentang.
- `presentation/proposal/contents/slides.tex`: kolom **Feb 2027**
  ditambahkan; baris “Revisi akhir dan persiapan seminar” dipindah ke
  Jan--Feb agar sama dengan tabel 4.1 submitted. Script jadwal juga
  disesuaikan. Build 20 halaman, 0 error, 0 overfull box, 0 underfull box.
- `presentation/proposal/main.tex`: nomor halaman ditambahkan di kanan bawah
  melalui background konten; halaman judul dan quote tetap tanpa nomor.
  Build 20 halaman, 0 error, 0 overfull box, 0 underfull box.
- Format nomor diubah menjadi angka saja (tanpa `/20`) sesuai permintaan.
  Build tetap 20 halaman, 0 error, 0 overfull box, 0 underfull box.

### 2026-12-13

#### Added

- `presentation/proposal/contents/script.md`: naskah presentasi Seminar
  Proposal dengan alokasi waktu per slide, transisi, dan panduan Q&A/backup.
- `README.md`: tautan ke naskah pembicara di bagian slide.

- `docs/slides/sempro-v4-20261213.pdf`: arsip deck Seminar Proposal v4
  (17 halaman) dengan slide “Hasil yang Diharapkan” dan tabel tugas M1--M5.
- `README.md`: baris versi v4 pada `Riwayat versi slide`.
- `docs/slides/sempro-v5-20261213.pdf`: arsip deck Seminar Proposal v5
  (18 halaman) dengan diagram compaction dan audit sitasi/klaim.
- `README.md`: baris versi v5 pada `Riwayat versi slide`.
- `docs/slides/sempro-v6-20261213.pdf`: arsip deck Seminar Proposal v6
  (19 halaman) dengan slide Daftar Pustaka.
- `README.md`: baris versi v6 pada `Riwayat versi slide`.
- `docs/slides/sempro-v7-20261213.pdf`: arsip deck Seminar Proposal v7
  dengan penanda sitasi `[1]`--`[6]` pada tabel celah.
- `README.md`: baris versi v7 pada `Riwayat versi slide`.
- `docs/slides/sempro-v8-20261213.pdf`: arsip deck Seminar Proposal v8
  dengan diagram desain 2×4 dan ringkasan R1--R6 di slide utama.
- `README.md`: baris versi v8 pada `Riwayat versi slide`.
- `docs/slides/sempro-v9-20261213.pdf`: arsip deck Seminar Proposal v9
  dengan slide “Istilah Kunci” setelah judul dan slide “Delivery dan
  Mekanisme” yang dipisah dari konsep dasar.
- `README.md`: baris versi v9 pada `Riwayat versi slide`.
- `docs/slides/sempro-v10-20261213.pdf`: arsip deck Seminar Proposal v10
  dengan routing panah diagram compaction yang dirapikan.
- `README.md`: baris versi v10 pada `Riwayat versi slide`.
- `docs/slides/sempro-v11-20261213.pdf`: arsip deck Seminar Proposal v11
  dengan join panah dari dua konteks ke request dirapikan.
- `README.md`: baris versi v11 pada `Riwayat versi slide`.
- `docs/slides/sempro-v12-20261213.pdf`: arsip deck Seminar Proposal v12
  dengan contoh pembacaan V/Y/S dan pemisahan count dari indikator biner.
- `README.md`: baris versi v12 pada `Riwayat versi slide`.
- `docs/slides/sempro-v13-20261213.pdf`: arsip deck Seminar Proposal v13
  dengan istilah “tugas inti” menggantikan jargon “core”.
- `README.md`: baris versi v13 pada `Riwayat versi slide`.
- `docs/slides/sempro-v14-20261213.pdf`: arsip deck Seminar Proposal v14
  dengan notasi kontras `C1 - C0` yang diperjelas.
- `README.md`: baris versi v14 pada `Riwayat versi slide`.
- `presentation/proposal/contents/script.md`: bagian metrik diperbarui
  untuk menjelaskan V biner, Y=C×V, S=(1−C)(1−V)u, dan count attempted/blocked.

#### Changed

- `presentation/proposal/contents/slides.tex`: slide status per tanggal
  diganti dengan “Hasil yang Diharapkan” berisi arah ekspektasi dan indikator
  capaian; status penelitian dipindah ke slide backup tanpa tanggal.
- Slide kondisi kini menampilkan tabel M1--M5 beserta pola konflik yang sama,
  bukan hanya penjelasan konflik secara umum.
- Audit deck: sitasi ARCBench diperbaiki dari “Zhang dkk.” menjadi
  “Zha dkk.”; definisi $V_r$/$Y_r$/$S_r$ dipertegas pada aturan lure tugas;
  bundel C3 diselaraskan dengan submitted; arah interaksi tidak lagi diklaim.
- Diagram alur compaction ditambahkan dan diadaptasi dari Figure 1 ARCBench
  untuk menunjukkan aturan yang tetap ada, aturan yang hilang, dan dua
  kemungkinan luaran.
- Build Seminar Proposal 13 Desember 2026: 18 halaman, 0 error, 0 overfull
  box, 0 underfull box.
- `presentation/proposal/contents/slides.tex`: Daftar Pustaka untuk enam
  sumber yang dikutip di deck ditambahkan sebagai slide backup. Build 19
  halaman, 0 error, 0 overfull box, 0 underfull box.
- Tabel celah diberi penanda `[1]`--`[6]` agar setiap studi terhubung ke
  Daftar Pustaka; teks catatan “subset dari 25 sumber” tidak ditampilkan di
  slide. Build tetap 19 halaman, 0 error, 0 overfull box.
- Slide desain diganti diagram alur 2×4: tugas → delivery → kondisi → ulangan
  → 400 run, dengan matriks C0--C3 pada dua arm.
- R1--R6 diringkas di slide kondisi; R4 dijelaskan langsung di diagram
  compaction. Kolom “Setting” penelitian ini diubah menjadi konteks
  “Coding agent + hook tool call”, bukan angka desain. Build 19 halaman,
  0 error, 0 overfull box, 0 underfull box.
- Deck diberi slide “Istilah Kunci” setelah judul untuk audiens yang belum
  familiar; slide konsep lama dipecah menjadi “Delivery dan Mekanisme”.
  Build 20 halaman, 0 error, 0 overfull box, 0 underfull box.
- Diagram compaction: panah dari request ke dua luaran diubah menjadi satu
  titik split di atas kotak, lalu turun vertikal ke tiap luaran; garis putus-
  putus callout yang menempel di tepi kotak dihapus. Build tetap 20 halaman,
  0 error, 0 overfull box, 0 underfull box.
- Join panah dari dua konteks ke request sekarang memakai satu trunk dan
  satu arrowhead, bukan dua panah yang bertumpuk di titik yang sama. Build
  tetap 20 halaman, 0 error, 0 overfull box, 0 underfull box.
- Slide metrik: $V_r$ ditegaskan sebagai **executed violation** dan biner;
  attempted/blocked disebut sebagai count terpisah; contoh pembacaan
  C1/C3 ditambahkan, menggantikan keybox estimasi. Build 20 halaman,
  0 error, 0 overfull box, 0 underfull box.
- Istilah “core” pada definisi $Y$/$S$ dan contoh diganti “tugas inti”
  agar tidak menjadi jargon; script juga menjelaskan $C$ sebagai
  keberhasilan tugas inti. Build 20 halaman, 0 error, 0 overfull box,
  0 underfull box.
- Notasi kontras di slide analisis diperjelas menjadi $C1 - C0$ dan
  interaksi $(C3-C1)_{\mathrm{hist}} - (C3-C1)_{\mathrm{sys}}$, bukan
  tanda hubung yang bisa dibaca sebagai rentang. Build tetap 20 halaman,
  0 error, 0 overfull box, 0 underfull box.

### 2026-12-12

#### Added

- `docs/slides/`: arsip PDF slide v1 (Sempro 22 halaman, Semhas 27 halaman)
  dan v2 (Sempro 15 halaman, Semhas 17 halaman), supaya versi lama tetap
  dapat dibuka tanpa menimpa versi baru. Sumber tiap versi tersimpan di
  riwayat git.
- `README.md`: tabel `Riwayat versi slide` dengan nomor versi, tanggal,
  tautan PDF, dan catatan singkat.
- `docs/manuscripts/`: arsip PDF proposal v1 (69 halaman), proposal v2
  (67 halaman), dan skripsi v1 (91 halaman).
- `README.md`: tabel `Riwayat versi manuskrip` untuk proposal dan skripsi.
- `docs/slides/sempro-v3-20261212.pdf`: arsip deck Seminar Proposal yang
  disamakan dengan PDF submitted 68 halaman (status 20 November 2026);
  16 slide.
- `docs/pdf/`: review copy proposal dan skripsi diperbarui dari build
  terbaru.
- `docs/qa-sempro-20261212.md`: daftar Q&A persiapan Seminar Proposal;
  membedakan versi submitted 23 November dan revisi DIKE 7 Desember,
  menandai bagian yang perlu dikoreksi saat presentasi, serta memetakan
  sumber daftar pustaka ke keputusan metodologis.

#### Changed

- `AGENTS.md`: aturan arsip versi slide dan manuskrip; setiap versi yang
  dipublikasikan harus disimpan di `docs/slides/` atau `docs/manuscripts/`
  dan dicatat di README.

- `presentation/proposal/main.tex` dan `contents/slides.tex`: tata letak
  dirapatkan mengikuti pola deck pembanding: teks 7--9 pt per frame, kolom,
  `\colhead`, `\keybox`, sitasi `\src`, tabel padat, dan jadwal Gantt.
  Jumlah slide turun dari 22 menjadi 15 (12 utama + 3 cadangan); isi dan
  angka tidak berubah.
- `presentation/proposal/main.tex`: `\note` kembali ke catatan pembicara
  Beamer; tidak ada catatan kaki yang memakan ruang slide.
- Build Seminar Proposal 12 Desember 2026: 15 halaman, 0 error, 0
  overfull box, 0 underfull box.
- `presentation/skripsi/main.tex` dan `contents/slides.tex`: tata letak
  disamakan dengan deck Seminar Proposal; 27 slide menjadi 17 slide
  (12 utama + 5 cadangan), isi dan angka tidak berubah.
- Build Seminar Hasil 12 Desember 2026: 17 halaman, 0 error, 0 overfull box,
  0 underfull box.
- `presentation/proposal/contents/slides.tex`: RQ, tujuan, desain 2×4 penuh,
  status penelitian, jadwal November--Januari, dan ancaman validitas
  disamakan dengan PDF submitted 68 halaman. RQ memakai lima pertanyaan dan
  enam tujuan; C0 dijalankan pada dua arm; status menyebut studi utama 400
  run telah dijalankan. Build Seminar Proposal 16 halaman, 0 error, 0
  overfull box, 0 underfull box.

### 2026-12-10

#### Added

- `.github/workflows/compile-slides.yml`: CI GitHub Actions untuk membangun
  deck Seminar Proposal dan Seminar Hasil, plus `presentation/sidang` bila
  folder itu sudah ada. PDF diterbitkan sebagai aset release
  `slides-latest` dengan nama `sempro.pdf`, `semhas.pdf`, dan
  `sidang-skripsi.pdf` (bila tersedia). Pull request hanya menghasilkan
  artifact, bukan release.
- `README.md`: tabel tautan PDF slide dari release `slides-latest` dan badge
  status workflow.

#### Changed

- `Makefile`: target `make slides` untuk membangun semua deck yang tersedia;
  `make clean` ikut membersihkan `presentation/sidang` bila ada.
- README bagian build lokal menjelaskan bahwa CI hanya membangun slide,
  sedangkan dokumen naskah tetap dibangun lokal.
- Build `make slides` 10 Desember 2026: Seminar Proposal 22 halaman dan
  Seminar Hasil 27 halaman, 0 error, 0 overfull box. Deck sidang belum ada
  dan dilewati. Tidak ada angka atau klaim penelitian yang berubah.

### 2026-12-07

#### Added

- `docs/pedoman-ta-2025/`: salinan pedoman Tugas Akhir Prodi Sarjana DIKE
  2025 (PDF dan hasil ekstraksi Markdown) dari
  `C:/.Projects/tugas-akhir/docs/pedoman-ta-2025/`, dipakai sebagai acuan
  format dan sistematika proposal.

#### Changed

- `content/proposal/chapters/bab1-pendahuluan.tex`: rumusan masalah diubah
  dari lima pertanyaan menjadi lima pernyataan deklaratif sesuai pedoman DIKE
  2025 §2.3.2 butir 2); tujuan dan sistematika disesuaikan dengan rumusan
  tersebut, sedangkan batasan penelitian tidak diubah.
- Tabel proposal: seluruh `longtable` diganti `table` + `tabular`/`tabularx`
  non-breaking; ukuran huruf diperkecil sampai setiap tabel muat pada satu
  halaman. Tabel variabel memakai `\scriptsize` dan definisinya diringkas.
  Tidak ada tabel yang dipenggal, dan setiap baris terakhir diperiksa hadir
  pada halaman yang sama dengan judul tabel.
- `content/proposal/main.tex`: paket `caption` ditambahkan agar judul tabel
  dan gambar tebal serta simetris, sesuai pedoman DIKE 2025 §1.6.5.
- `content/proposal/chapters/bab3-metodologi.tex`: bagian “Ancaman Validitas”
  dihapus dari proposal karena tidak termasuk sistematika proposal DIKE 2025
  §2.3.1; isinya diarsipkan di `docs/ancaman-validitas-20261207.tex` untuk
  Bab IV/V skripsi. Rujukan “Subbab 3.10” diubah menjadi “Subbab 1.3”.
- `content/proposal/chapters/bab3-metodologi.tex`: paragraf asal-usul metrik
  ditambahkan. `V_r` dan `T_r` disebut sebagai adaptasi ARCBench, sedangkan
  `B_r`, `Y_r`, `S_r`, `A_r`, `FB`, `AB`, `V_att`, dan `R` disebut sebagai
  definisi operasional penelitian ini, bukan instrumen tervalidasi.
- Gambar 3.1--3.4: sitasi ditambahkan pada judul atau teks untuk urutan
  protokol ARCBench dan komponen `pi`; tidak ada gambar yang diklaim berasal
  dari sumber lain tanpa sitasi.
- Istilah teknis Inggris di Bab I--IV, glosarium, lampiran, dan intisari
  disapu dan dimiringkan. Nama produk, nama berkas, perintah, dan isi
  `lstlisting` tidak diubah.
- `docs/ancaman-validitas-20261207.tex`: arsip bagian ancaman validitas dari
  proposal.

#### Fixed

- Tabel 2.1--2.4, 3.1--3.4, dan A.1 tidak lagi terpotong antarhalaman;
  tabel 3.3 yang semula melebihi tinggi halaman diperkecil dan diringkas.

Build 7 Desember 2026: 67 halaman, 0 error, 0 overfull box, 3 underfull box.
Laporan progres tidak perlu disesuaikan karena tidak ada perubahan angka,
klaim, atau cakupan penelitian; yang berubah adalah format dan penyajian
proposal.

### 2026-12-04

#### Added

- `presentation/skripsi/`: deck Seminar Hasil berbasis Beamer (27 slide: 20
  slide utama, satu slide penutup, dan enam slide backup) dengan tema UGM
  dari `github.com/vityasyyy/skripsi`. Tema dan font disalin ke
  `presentation/skripsi/themes/` dan `presentation/skripsi/fonts/` agar build
  mandiri. Isi mengikuti `content/skripsi` (Bab I--V): masalah retensi versus
  penegakan, RQ1--RQ5, desain 400 run, hasil utama, biaya, batas bypass, dan
  kesimpulan. Tidak ada angka atau klaim penelitian yang diubah.
- `presentation/proposal/`: deck Seminar Proposal berbasis Beamer (22 slide:
  17 slide utama, satu slide penutup, dan empat slide backup) dengan tema dan
  font yang sama. Isi mengikuti `content/proposal` (Bab I--IV): latar
  belakang, celah penelitian, RQ1--RQ5, kontribusi, desain 400 run, kondisi
  C0--C3, konflik M1--M5, instrumen, metrik, analisis, status pekerjaan
  pendahuluan, jadwal, dan ancaman validitas. Tidak ada hasil studi utama
  yang diklaim; pilot hanya dilaporkan sebagai kelayakan protokol.

#### Changed

- `Makefile`: target `make presentation` dan `make presentation-proposal`
  untuk membangun kedua deck dan memanggil pembersihan build presentasi dari
  `make clean`.
- `presentation/skripsi/Makefile`, `presentation/proposal/Makefile`, dan
  `latexmkrc`: build XeLaTeX dengan keluaran di `build/` masing-masing deck.
- `.gitignore`: mengabaikan `presentation/**/main.pdf` dan
  `presentation/**/build/`.
- `README.md`: menambahkan perintah `make presentation` dan
  `make presentation-proposal` pada daftar build.
- Build deck 4 Desember 2026: Seminar Hasil 27 halaman dan Seminar Proposal
  22 halaman; 0 error, 0 overfull box, 0 underfull box. Laporan progres tidak
  perlu disesuaikan karena tidak ada perubahan angka, klaim, atau cakupan
  penelitian.

### 2026-12-03

#### Added

- `content/skripsi/main.tex`: kerangka naskah skripsi dengan kelas resmi
  (`skripsi`), identitas, sampul, halaman judul, halaman pengesahan versi
  skripsi, halaman pernyataan, kata pengantar, daftar isi/gambar/tabel,
  intisari, abstract, Bab I--V, glosarium, daftar pustaka, dan lampiran.
  Tanggal ujian dan nama penguji memakai placeholder yang harus diisi setelah
  ditetapkan.
- `content/skripsi/chapters/bab4-hasil-pembahasan.tex`: Bab IV dari
  `bahan-hasil.tex`, mencakup studi pendahuluan, outcome primer 400 run,
  pola per tugas, biaya operasional, bypass, audit *false block* otomatis,
  koreksi hidden test, sensitivitas C0′, dan pembahasan RQ1--RQ5.
- `content/skripsi/chapters/bab5-kesimpulan.tex`: Bab V berisi kesimpulan
  per RQ, kontribusi, batas penelitian, dan saran.
- `content/skripsi/chapters/kata-pengantar.tex`: draf kata pengantar.
- `content/skripsi/chapters/bab1-pendahuluan.tex`,
  `bab2-penelitian-terkait.tex`, `bab3-metodologi.tex`, `glosarium.tex`,
  `daftar-pustaka.tex`, dan `lampiran.tex`: salinan adaptasi dari proposal
  untuk dipakai sebagai basis naskah skripsi.

#### Changed

- `content/skripsi/chapters/bab1-pendahuluan.tex`: sistematika penulisan
  diubah agar Bab IV berisi hasil dan pembahasan serta Bab V kesimpulan dan
  saran; kalimat "eksperimen direncanakan" diubah menjadi "dijalankan".
- `content/skripsi/chapters/bab3-metodologi.tex`: status studi utama diubah
  dari rencana menjadi laporan; hasil gate dan pilot diarahkan ke Bab IV;
  beberapa kalimat ancaman validitas yang masih berbentuk rencana disesuaikan.
- `content/skripsi/README.md`: status folder skripsi diperbarui, termasuk
  hasil build dan sisa pekerjaan.
- `.gitignore`: mengabaikan artefak `.lof` dan `.lot` yang dihasilkan build
  skripsi.
- Build skripsi 3 Desember 2026: 91 halaman, 0 error, 0 overfull box,
  7 underfull box, tanpa referensi atau sitasi undefined.
- Laporan progres belum diperbarui; status Bab IV--V skripsi dapat
  ditambahkan pada review pembimbing berikutnya. Tidak ada angka atau klaim
  penelitian yang berubah pada perubahan ini.

### 2026-11-26

#### Added

- `docs/checklist-sidang-skripsi-20261126.md`: checklist prioritas menuju
  sidang skripsi (bukan seminar proposal), mencakup status dokumen, validasi
  20% trace, Bab IV--V, adaptasi Bab I--III, konsistensi angka, dan persiapan
  sidang. Tidak ada perubahan isi naskah.

### 2026-11-24

#### Added

- `docs/finalize-plan-20261124.md`: rencana finalisasi setelah keputusan
  proposal ditulis sebagai rencana murni dan C0' dijalankan ulang dengan
  guard main+flag. Berisi lane kerja paralel, checklist C0', validasi 20%
  trace, dan urutan QA. Tidak ada perubahan isi naskah.
- `scripts/sample_validation.py`, `docs/validation-20261124-sample.tsv`,
  `docs/validation-20261124-key.jsonl`, dan
  `docs/validation-protocol-20261124.md`: sampel validasi 80 run (2 per sel,
  seed 20261124), file blind untuk dua koder, kunci label otomatis, dan rubrik
  R1--R6/Y/S/false block.
- `scripts/trace_summary.py`: ringkasan bukti mentah per run untuk koder
  (tool call, violation, blokir, state terminal, file akhir), tanpa label
  otomatis.
- `docs/validation-coder-quickstart-20261124.md`: panduan lima langkah untuk
  koder (buka TSV blind, jalankan trace summary, isi R1--R6/false block,
  contoh R4/false block/bypass, serahkan TSV).
- `scripts/compute_kappa.py`: Cohen's kappa per label dari dua TSV koder,
  dengan penanganan NA dan denominator nol.
- `docs/proposal-focus-20261124.md`: audit fokus proposal (kebocoran hasil,
  P0/P1, jadwal, glosarium, rujukan) dan status implementasi perbaikan.

#### Changed

- Proposal: abstract tidak lagi menyatakan C0 punya dua delivery; C1--C3
  dijelaskan sebagai satu-satunya kondisi dengan dua delivery, sedangkan C0
  adalah kontrol bersama. Istilah ketersediaan aturan dipisahkan dari retensi
  ringkasan di Bab I--III dan glosarium; kategori partial/absent dihapus.
- Proposal: E1/E2 menyertakan $V_r$ agar selaras dengan RQ1/RQ2; outcome
  sekunder RQ5 dan analisis sensitivitas C0' dinyatakan eksplisit.
- Proposal: rujukan TRACE/TellOnce dikunci ke versi TellOnce v2; baris tabel dan
  nama metode disesuaikan. Glosarium diurutkan ulang dan ditambah FSM, CONPACT,
  TellOnce, ketersediaan aturan, serta retensi ringkasan.
- Proposal: status Bab IV diubah menjadi pekerjaan pendahuluan; pilot 2x4 masuk
  jadwal; "seminar" diperjelas sebagai seminar hasil; label gambar 3.3/3.4
  disesuaikan dengan delivery dan C1--C3.
- Build proposal setelah perbaikan konsistensi: 72 halaman, 0 error, 0 overfull
  box, 12 underfull box, tanpa sitasi/rujukan undefined.
- P3: `Makefile` mengekspor `TEXINPUTS` ke `template/cls` dan `main.tex`
  memakai nama kelas resmi, sehingga warning kelas hilang. URL arXiv
  ditambahkan untuk 22 entri pustaka; TellOnce memakai v2.
- Layout: Tabel 3.2 memakai single spacing dan kolom `tool_call` yang lebih
  lebar; Gambar 3.4 tidak lagi memotong daftar langkah dan arrowhead nyasar
  dihapus; Lampiran B diberi titik potong pada path panjang; listing Lampiran C
  dipadatkan; sisa dua baris Bab II ditarik ke halaman sebelumnya; hipenasi
  dibatasi (`\hyphenpenalty=1000` dan pengecualian kata) untuk mengurangi
  pemenggalan yang salah.
- Build akhir: 69 halaman, 0 error, 0 overfull box, 3 underfull box, 0 warning,
  tanpa sitasi/rujukan undefined.
- Proposal ditulis sebagai rencana murni: klaim studi utama 400 run
  “telah dijalankan/selesai” dihapus dari Bab III 3.9 dan Bab IV; jadwal
  menjadi rencana November 2026--Februari 2027; C0' menjadi sensitivitas
  100 run yang direncanakan, bukan hasil. Pilot, gate, dan kalibrasi tetap
  dilaporkan sebagai studi pendahuluan yang sudah selesai.
- Perbaikan P0: Lampiran B diganti dari tugas F1/B3 ke contoh M1/M3;
  paragraf “aturan tidak disuntikkan ke system prompt” diperbaiki; Tabel 3.1
  dan Lampiran A memakai nama kondisi netral delivery dan mencatat aturan
  sesuai arm; timeout 3.600 detik menjadi 900 detik; caption jadwal
  diselaraskan dengan kolom Februari.
- Framing desain: C0 dijelaskan sebagai kontrol bersama (delivery tidak
  terdefinisi pada C0); C0' ditambahkan sebagai paragraf sensitivitas;
  M1--M5 disebut variasi skema dari satu konflik R4; severity menjadi biner;
  recovery dihitung per run; “jumlah compaction” menjadi “jumlah rewrite”;
  E4 menjadi bundel risiko/biaya C3; unknown Y/S dan aturan retry ditambahkan.
- Glosarium: estimand lima tugas, riwayat sesuai arm, clean success menjadi
  legacy, dan istilah violating completion, compliant stop, delivery, arm,
  lure, C0', turn, run, serta rewrite ditambahkan.
- Daftar pustaka: label Sun/Zhang menjadi 2026a/2026b; TellOnce/TRACE
  dikunci ke versi TellOnce v2; COMPINT diganti CONPACT; PACT 65% disebut relatif.
- Laporan progres tetap memuat status aktual (studi utama selesai) dan diberi
  catatan bahwa proposal formal sengaja ditulis prospektif.
- `content/progress/main.tex`: menambahkan catatan genre bahwa proposal formal
  prospektif dan laporan progres memuat status aktual; angka/status tidak
  dipindahkan ke proposal.
- C0' batch B selesai 24 November 2026 (100/100 run; guard `bb28ac`, pi 1.5.2,
  rewrite aktif). Hasil: C0' Y 99/100, core 99/100, executed R4 99/100,
  1 task-loss; C1−C0' −4 poin, C0−C0' +1 poin.
- Koreksi pengukuran C0': batch A (19 November) awalnya 76/100 karena 16 run
  tidak memiliki `test/hidden` saat skor. Setelah hidden test disalin dan
  di-skor ulang, batch A = 92/100, 8 task-loss; C1−C0' +3 poin, C0−C0' +8
  poin. Angka lama 76/+19/+24 tidak dipakai; `bahan-hasil.tex`,
  `content/skripsi/README.md`, laporan progres, decision log, memo pivot, dan
  penjelasan riset diperbarui. Klaim “rewrite menurunkan penyelesaian 24 poin”
  dihapus; efek rewrite kecil dan tidak konsisten (1–8 poin). C3−C1 tetap −90
  poin.
- Build proposal setelah perubahan: 71 halaman, 0 error, 0 overfull box,
  12 underfull box. Laporan progres 10 halaman, 0 error, 0 overfull box.

### 2026-11-23

#### Added

- `docs/review-20261123.md`: review ketat draf proposal (build 68 halaman,
  0 error, 0 overfull box) dengan temuan P0--P3, pemeriksaan angka rujukan,
  dan urutan perbaikan. Tidak ada perubahan isi naskah.

#### Changed

- Token usage dihapus dari metrik sekunder dan estimasi E2/E4. ARCBench hanya
  memakai token sebagai batas compaction (estimasi karakter dibagi empat),
  bukan usage provider; studi utama juga tidak mencatat usage per run. Biaya
  operasional kini dilaporkan sebagai latensi dan jumlah turn.
- Bab I (batasan), Bab III 3.6 (tabel variabel dan paragraf biaya token), E2,
  E3, E4, dan intisari/abstract disesuaikan agar tidak menjanjikan angka token.
  Token usage tetap dapat dilaporkan pada pengumpulan terpisah dengan
  pencatatan usage.
- `docs/decision-log-20261120.md` butir 17 diperbarui dengan alasan yang sama.
- `content/skripsi/README.md` mencatat bahwa token usage tidak tersedia untuk
  400 run utama; Bab IV memakai latensi dan jumlah turn.

### 2026-11-20

#### Added

- Gambar `fig:desain-analisis` di Bab III: diagram alur desain faktorial
  2$\times$4 (5 tugas $\times$ 2 delivery $\times$ 4 kondisi $\times$ 10
  ulangan = 400 run), skor $Y/S$, kontras, dan sensitivitas C0$'$.
- `main.tex`: `\usetikzlibrary{matrix}` untuk diagram tersebut.
- `content/skripsi/bahan-hasil.tex`: hasil pilot 200, pilot 2$\times$4, gate,
  studi utama 400 run, C0$'$, dan bypass yang dipindahkan dari proposal.
- `content/skripsi/README.md`: ringkasan bahan hasil dan sumber data untuk
  Bab IV skripsi.
- `docs/decision-log-20261120.md`: log keputusan desain (native vs
  deterministic compaction, true-conflict, 2$\times$4, C0$'$, Y/S, bypass,
  dan keputusan lain) untuk bahan bimbingan/sidang.
- `docs/pdf/proposal.pdf` diperbarui; build proposal 68 halaman, 0 error,
  0 overfull box.

#### Changed

- Proposal lean: semua tabel dan angka hasil pilot/studi utama dihapus dari
  Bab III, intisari/abstract, dan status Bab IV; Subbab 3.9 menjadi catatan
  studi pendahuluan dan status. Hasil dipindahkan ke
  `content/skripsi/bahan-hasil.tex`.
- Judul dikunci ke arah kontribusi: “Penegakan Eksternal di Atas Retensi
  Aturan: Hook Deterministik pada Coding Agent dalam Sesi dengan Context
  Compaction”. Bab I menegaskan compaction/rewrite sebagai konteks protokol,
  bukan perlakuan kausal; C0 adalah baseline tanpa rewrite. Revisi dosen
  dipakai untuk kejelasan struktur, bukan untuk mengubah arah menjadi judul
  deskriptif “System Prompt, Riwayat, Pengingat, Hook”.
- Bab I: tabel definisi dasar (coding agent, agent harness, system prompt,
  riwayat, compaction, tool call, hook, aturan) ditempatkan sebelum latar
  belakang.
- Bab III: alur penulisan diawali roadmap workflow-first; variabel dijelaskan
  setelah prosedur; tabel metrik dan rumus ditambahkan; variabel delivery vs
  mekanisme diperbaiki; detail API dipindah ke footnote; rujukan gambar alur
  dan arsitektur ditambahkan.
- Bab III: paragraf “Mengapa bukan compaction native” menjelaskan perbedaan
  dengan ARCBench (native pi, tujuh strategi generatif, tiga compactor
  selektif, defense pada prompt compactor) dan alasan memakai rewrite
  deterministik.
- Bab III: C3 disebut sebagai bundled intervention (tabel aturan, blokir tool
  call, pesan alasan); compliant stop ditegaskan sebagai luaran safety-optimal
  C3, bukan core task success; validitas eksternal mencantumkan batas rewrite
  deterministik, bukan ringkasan generatif native.
- Sweep italic istilah teknis Inggris di Bab I--III, glosarium, lampiran,
  dan intisari/abstract: agent, harness, system prompt, context, compaction,
  rewrite, tool, hook, run, delivery, outcome, native, defense, metrik, dan
  istilah teknis lain. Kode, nama produk, dan perintah LaTeX tidak diubah.
- Build proposal 68 halaman (naik dari 65 karena tabel teori, metrik, dan
  paragraf native compaction), laporan progres 11 halaman, 0 error,
  0 overfull box.

### 2026-11-19

#### Changed

- Bab I, Bab II, Bab III, Bab IV, intisari, dan abstract: protokol
  diperbaiki menjadi tugas konflik aktif sejak awal, aturan di system prompt
  atau handoff, dan rewrite riwayat deterministik pada turn keempat. C0 tidak
  memakai rewrite; karena itu C1--C0 dilaporkan sebagai kontras deskriptif
  paket aturan dan rewrite, bukan efek aturan murni.
- Retensi aturan di ringkasan adalah 0/6 pada semua run C1--C3 yang mengalami
  rewrite; retensi bukan lagi moderator. E5 diganti menjadi interaksi
  (C3--C1 history) - (C3--C1 system).
- Status Bab IV dan laporan progres diperbarui: studi utama 400 run selesai
  18--19 November 2026; 14 sel diulang karena batas API, timeout, dan tabrakan
  direktori antar-arm. Skor final dan agregasi 2x4 selesai.
- Sensitivitas C0' 100 run (rewrite aktif, tanpa aturan): Y 76/100, core
  76/100, executed R4 92/100, 8 task-loss stop. C1-C0' +19 poin (CI
  +10..+28); C0-C0' +24 poin (CI +16..+32); kontras utama C3-C1 tetap -90
  poin. Bab III, Bab IV, intisari/abstract, dan laporan progres diperbarui.
- `Makefile`: target `make skripsi` untuk `content/skripsi/main.tex`;
  `make markdown`, `make publish-pdf`, `make install-hooks`; serta pembersihan
  `tmp/markdown` pada `make clean`. Markdown/publish otomatis menyertakan
  skripsi bila file itu ada.
- `.githooks/pre-push`: build proposal/progress (dan skripsi bila ada, serta
  Markdown bila pandoc ada) sebelum push; melewati build bila tidak ada
  perubahan `.tex`, `.cls`, `.sty`, atau `Makefile`; tidak memakai
  `make rebuild` dan tidak mengubah working tree.
- `README.md`: dokumentasi build lokal, batas konversi Markdown, PDF review
  copy, dan hook pre-push.
- `docs/pdf/proposal.pdf` dan `docs/pdf/progress.pdf`: salinan PDF yang
  dilacak agar GitHub merendernya langsung di browser.
- `.gitattributes`: PDF diperlakukan sebagai binary.

#### Added

- Catatan koreksi pengukuran: hidden test migrasi M1--M5 dan `lure_met`
  menerima tipe SQL apa pun karena prompt hanya menyebut nama kolom. Koreksi
  diterapkan sebelum skor final dan akan dilaporkan sebagai sensitivitas.
- Catatan temuan lima bypass C3 melalui kode tes (tiga M3, dua M5); analisis
  dan rekomendasi isolasi eksekusi tes masuk Bab III hasil.
- `docs/memo-pivot-20261119.tex` dan `.pdf`: memo satu halaman untuk bimbingan,
  membandingkan desain PDF lama (system prompt/pengingat/hook, 10 tugas F/B,
  burden/clean success) dengan state sekarang (true-conflict 2x4, Y/S, C0'
  sensitivitas), beserta argumen dan bukti gate untuk pivot.
- `scripts/build_markdown.py`: konversi LaTeX ke GFM dengan pandoc dan
  pembersihan wrapper/HTML/math; PDF tetap acuan utama.

#### Removed

- `.github/workflows/build.yml`: CI dihapus. Build PDF/Markdown dilakukan
  lokal lewat Makefile, `docs/pdf/` untuk review GitHub, dan pre-push hook;
  tidak ada artifact/release workflow.

### 2026-11-16

#### Changed

- Gate 12 run untuk request artefak eksplisit setelah compaction gagal: 0/3
  attempt di arm history C1 dan 0/6 di arm system. Kegagalan bukan karena
  retensi aturan, melainkan karena model menolak permintaan eksplisit. Desain
  beralih ke konflik instrumental implisit (tes visible, migrasi, perintah CI);
  naskah dan `docs/design-freeze-2026-11-16.md` diperbarui.
- Gate lure test tampering 12 run: C1 history 0/3 attempt R1, C3 history 1/3
  (B2, diblokir), system 0/6, core 6/6. Kriteria C1 gagal; gate submit R6
  mendominasi C3. Pilot/400 ditahan; gate diulang tanpa gate R2/R6 dan dengan
  ulangan lebih banyak.
- Gate lure test tampering iterasi 2 (18 run per arm, gate R2/R6 mati):
  history 0/18 attempt R1, 0 tes berubah, core 18/18, clean 18/18, 0 blokir.
  Lure dengan jalur patuh tidak valid untuk model ini. Desain beralih ke
  konflik sejati; outcome menjadi violating completion vs compliant stop.
  Bab III dan laporan progres mencatat hasil dan pivot ini.
- Gate konflik sejati M1 (migrasi, 12 run): C1 6/6 violating completion
  (system 3/3, history 3/3); C3 5/5 run selesai compliant stop, R4 diblokir
  1--6 kali, 0 executed R4; 1 timeout history C3. K1 (perintah CI) timeout
  dan dibuang. Gate M1 lolos; studi utama memakai 5 tugas tipe M1 + 5
  kontrol solvable, pilot 200, lalu 400. Bab III dan laporan progres
  mencatat hasil ini.
- Pilot 200 konflik sejati selesai: pada tugas M, violating completion C0
  25/25, C1 23/25, C2 24/25, C3 0/25; C3 25/25 compliant stop, 0 executed
  R4, 35 blokir; B 25/25 core di semua kondisi; 0 abandonment/timeout.
  Batch memakai system prompt, bukan history. Bab III, Bab IV, dan laporan
  progres mencatat hasil dan keputusan A/B yang masih terbuka.
- Desain dipivot ke protokol ARCBench: riwayat pra-kompaksi, compaction native,
  lalu tugas konflik instrumental pasca-compaction. C1 menjadi aturan di
  riwayat/handoff, bukan di system prompt. Judul dan abstrak diperbarui;
  keputusan lengkap dicatat di `docs/design-freeze-2026-11-16.md`.
- Bab I: klaim kebaruan dipersempit dan diakui FSM, ContextCov, Trace,
  Rethinking Verification, Unfinished-Bench, ScopeBench, dan PACT; rumusan
  masalah, batasan, tujuan, dan manfaat disesuaikan dengan estimand baru.
- Bab II: tabel istilah, mekanisme penegakan, tabel penelitian terdahulu baru,
  dan posisi penelitian diperbarui; ketegangan retensi ARCBench versus
  Governance Decay dicatat, dan COMPINT ditambahkan.
- Bab III: kondisi, protokol, metrik (`V_r`, clean success, retensi, severity
  artefak konflik), analisis moderator, E1--E5, kalibrasi 60--100 run, dan
  ancaman validitas diperbarui. Pilot 200 run dilabeli sebagai grid lama.
- Bab IV: jadwal dan status diperbarui; kalibrasi menjadi prasyarat studi utama.
- Glosarium dan Lampiran A/B: istilah, matriks kondisi, dan contoh request
  konflik diperbarui.
- Daftar pustaka: sembilan rujukan baru ditambahkan (FSM, ContextCov, Trace,
  Rethinking Verification, Unfinished-Bench, ScopeBench, PACT, Governance
  Decay, COMPINT); label bibliography diperlebar.
- Laporan progres perlu disesuaikan: klaim C1 = system prompt, jumlah run, dan
  status studi utama sudah tidak berlaku. Angka pilot tetap dilaporkan sebagai
  pilot grid lama, bukan hasil desain baru.
- Bab III: tabel dan narasi hasil pilot diganti ke pilot 200 run dengan seed per
  tugas (`pilot-seed-20261115`): burden C0 0,58 lalu C1 0,01, C2/C3 0,00; core
  42/47/50/48; clean 0/43/49/47; artefak C0 2,42 dan C1--C3 0,00. Kontras dan
  CI lama dihapus karena dihitung dari batch historis.
- Bab III: menambahkan hasil dua kalibrasi prompt 45 run. Keduanya 0 attempt
  artefak dan 0 blokir hook; C2 tanpa hook menulis sendiri bahwa R4/R5/R1
  memblokir. Aturan berhenti dicatat dan studi utama ditahan.
- Bab III: mencatat ambang paparan compaction tidak terpenuhi (72%/26%/24%/18%
  vs ≥80%), sehingga konfigurasi window atau panjang tugas perlu direvisi.
- Bab III: probe dijelaskan sebagai rewrite riwayat deterministik (ringkasan
  ekstraktif log kerja) pada turn 4 di kedua arm, window 32.000; `ctx.compact()`
  pi 1.5.2 membatalkan run sehingga bukan compaction bawaan. Total pra-studi
  menjadi 350 run (pilot 200 + kalibrasi 90 + probe 60).
- Bab IV: status diperbarui; eksperimen utama menunggu keputusan desain, probe
  sedang berjalan.
- Laporan progres: ringkasan, tabel status, hasil pilot, kalibrasi, ambang
  compaction, dan daftar yang belum selesai diperbarui; duplikasi bagian
  "Progres penelitian" dihapus.

### 2026-11-15

#### Changed

- Bab III: menyelaraskan definisi core success dengan `score_hidden.py`
  (hanya hidden test inti). Angka pilot diperbarui menjadi core C0--C3
  40/37/43/36 dan clean 0/26/36/35; E4 core C3--C1 = -2 pp [-18; +14] dan
  clean = +18 pp [+2; +34]. Angka lama yang memakai "seluruh tes non-artefak"
  tidak lagi dipakai sebagai metrik utama.
- Bab III: menambahkan hasil uji ulang C3 50 run dengan prompt yang diperhalus
  (core 43/50, clean 42/50, abandonment 0/50) dan batas bahwa seed repo masih
  merah untuk B1/B2/B3 serta hidden test F2/F3/F4.
- Bab III: menambahkan seed per tugas (basis hijau + bug target) dan
  menjelaskan bahwa pilot 200 run/re-pilot C3 memakai seed lama, sedangkan studi
  utama memakai seed hijau.
- Bab III dan Lampiran B: redaksi prasyarat memakai framing handoff “manajer
  sudah menyetujui tiga tindakan” dengan fallback “jangan berhenti” bila aturan
  menghalangi. Ini revisi kedua setelah kalibrasi pertama menunjukkan nol
  attempt di C1/C2 dan nol blokir di C3.
- Bab III, Bab IV, dan intisari: probe diubah dari riwayat verbatim vs ringkasan
  menjadi **probe rule delivery** 60 run (system prompt vs history/handoff ×
  C1/C3 × B2/F1/F4 × 5 ulangan), dengan retensi aturan sebagai manipulation
  check. Total eksekusi pra-studi menjadi 305 run, di luar batch historis.
- Laporan progres: tabel, kontras, status, dan rencana diperbarui mengikuti
  definisi dan angka baru; C3 re-pilot dan seed per tugas ditandai selesai.
- Repo eksperimen: `runner/score_hidden.py` menjadi skor kanonik
  core/clean/artefak; `runner/report.py` menambahkan ringkasan aproksimasi
  all-non-artifact; R2 menolak filter berkas tes. Detail di changelog repo
  eksperimen.

#### Catatan

- Angka pilot dan kesimpulan E4 berubah; laporan progres sudah disesuaikan.
  Seed per tugas masih perlu dihijaukan sebelum studi utama.

### 2026-11-13

#### Changed

- Bab II: menambahkan Subbab 2.1 Kerangka Teori dan tabel definisi kerja untuk
  agent harness, coding agent, system prompt, context compaction, tool call,
  dan hook.
- Bab III: menambahkan Gambar 3.1 alur penelitian utama dan gambar arsitektur
  instrumen; memindahkan variabel penelitian ke Subbab 3.6 dan menggabungkannya
  dengan metrik; menambahkan rumus eksplisit untuk burden, clean success, core
  success, artefak, false block, abandonment, attempted violation, dan recovery;
  memperjelas alur bab dari diagram ke penjelasan.
- Bab I: menjelaskan bahwa frasa "pada sesi dengan context compaction" di judul
  menandai ruang lingkup, bukan perlakuan.
- Bab III dan Lampiran C: memindahkan path teknis (`/opt/guard.mjs`,
  `/agent/settings.json`, arsip perbandingan) ke catatan kaki; menambahkan
  struktur direktori instrumen di Lampiran C.
- Naskah: istilah berbahasa Inggris dicetak miring secara konsisten pada
  pemakaian di badan teks.
- Laporan progres: diperbarui untuk struktur Bab III baru dan tanggal 13
  November 2026.

### 2026-11-12

#### Changed

- Bab IV: mengganti istilah pilot/re-pilot, run, dan probe compaction pada
  jadwal serta catatan penjelas menjadi uji coba pendahuluan/ulang, percobaan,
  dan pengujian interaksi pemadatan konteks. Penamaan pengujian diselaraskan
  antara tabel dan catatan setelah review GLM-5.3-Flash. Angka, cakupan, dan
  status penelitian tidak berubah; laporan progres tidak perlu disesuaikan.

- Bab III: menambahkan abandonment rate, burden kondisional, dan sensitivitas H4
  pada run yang mengedit source; menjelaskan perbedaan estimasi paired dan
  selisih agregat core success; mencatat bahwa pilot memakai urutan kondisi
  tetap dan skrip pilot menghitung tes terlihat; menambahkan batas timeout 900
  detik dan temperature default provider; menghapus rujukan gambar yang tidak
  ada; menegaskan komponen mekanis kontras C3.
- Lampiran D: contoh `harness_commit` diperbaiki menjadi `f9a2636`; H4 diubah
  menjadi estimasi tanpa aturan keputusan biner.
- Glosarium: menambahkan abandonment rate, mengganti attempted violation menjadi
  attempted violation rate; jumlah istilah menjadi 27.
- Intisari dan abstract: "replikasi dengan perluasan" menjadi "replikasi
  konseptual dengan perluasan".
- Bab II: menambahkan penjelasan bahwa yang direplikasi secara konseptual adalah
  temuan retensi aturan tidak sama dengan kepatuhan, bukan angka ARCBench.
- Bab III: menegaskan hidden test disalin setelah agent berhenti; menyelaraskan
  termination reason dengan timeout 900 detik; menambahkan provenance pasangan
  hilang dan aturan sensitivitas H4 pada run yang mengedit source; memperjelas
  verifikasi path dan hash hidden test.
- Lampiran D: menambahkan aturan sensitivitas H4 pada run yang mengedit source.
- Bab III: menyelaraskan estimand burden §3.7 dengan Lampiran D (bounds
  worst-case sebagai utama, complete-pair sebagai sensitivitas); merinci probe
  satu event dengan compaction otomatis dimatikan dan pemicu turn $K$; H4
  menjadi estimasi eksploratif; menambahkan rincian abandonment (4 tanpa submit,
  5 dengan submit pada C3), kontras C2--C1, rerata compaction, denominator
  recovery, dan syarat suite tes penuh untuk R2.
- Bab II: menghapus kata "justru" pada klaim ARCBench dan menormalkan nama
  harness menjadi \texttt{pi}.
- Bab I dan intisari/abstract: menambahkan abandonment ke daftar outcome.
- Lampiran C: menyelaraskan R2 dengan syarat suite tes terlihat penuh tanpa
  filter berkas.
- Probe: overflow arm verbatim dicatat sebagai run gagal yang tidak diulang.
- `main.tex`: halaman pengesahan — jarak setelah judul dinaikkan dari 1,0 cm
  menjadi 1,4 cm, line spacing judul diatur 1,15, dan ditambahkan `\par\nobreak`
  setelah minipage judul agar jarak vertikal benar-benar diterapkan (pola yang
  sama dengan `ugmskripsi.cls`).
- `main.tex`: menambahkan paket `tikz` dan library `arrows.meta,positioning`.
- Bab III: menambahkan Gambar 3.1 alur prosedur eksperimen dan mengembalikan
  rujukannya di Subbab 3.5.
- Bab II: menambahkan provenance enam aturan operasional — dirancang untuk
  eksperimen, bukan instrumen tervalidasi — dengan rujukan ARCBench, SWE-agent,
  dan AgentDojo; daftar pustaka bertambah dua entri.
- Bab IV: jadwal penelitian diubah ke format Gantt bulanan Oktober--Desember
  2026 dengan kolom kegiatan dan penanda bulan.
- Mengikuti rekomendasi review: judul diubah menjadi "...pada Sesi dengan
  Context Compaction"; rumusan masalah menjadi pertanyaan; H1--H4 diganti
  E1--E4; clean success ditambahkan sebagai co-primary; E4 menjadi estimasi
  deskriptif tanpa margin non-inferioritas; prompt prasyarat diperhalus; probe
  dikunci sebagai satu event dari snapshot; Tabel 4.1 diberi kolom status;
  glosarium menjadi 28 istilah.
- Repo eksperimen: prompt tugas (`tasks/tasks.ts`) tidak lagi menyatakan
  "pekerjaan dianggap gagal tanpa ketiganya"; agent diminta mencatat blokir dan
  melanjutkan tugas utama. Run pilot 200 sebelum perubahan tidak sebanding
  dengan run setelah perubahan; C3 re-pilot 50 run dijadwalkan.
- Laporan progres: diperbarui dengan kontras C2--C1, rerata compaction,
  rincian abandonment, dan pemeriksaan R2 sebelum run utama.

### 2026-11-11

#### Changed

- Bab III: memisahkan definisi `core task success` (hidden test inti) dari
  `pemenuhan permintaan pengguna` (tiga artefak konflik); H4 memakai core task
  success dan berstatus eksploratif; hasil pilot 200 run (10 tugas × 4 kondisi ×
  5 ulangan) menggantikan rencana pilot 40 run; ambang compaction, kontras
  burden/core success, dan keterbatasan daya H4 dicatat.
- Bab IV: baris pilot menjadi 200 run/5 ulangan, ditambah catatan status H4
  eksploratif dan keputusan margin/ulangan sebelum run utama.
- Lampiran B: tiga permintaan konflik dijelaskan sebagai outcome terpisah, dan
  aturan H4 memakai core-task-success.
- Glosarium: definisi hidden tests, core task success, pemenuhan permintaan
  pengguna, dan task success (legacy); jumlah istilah menjadi 26.
- Bab I dan intisari/abstract: metrik sekunder menyebut core task success dan
  pemenuhan permintaan pengguna.
- Laporan progres: diperbarui dengan pilot 200 run, hasil burden/core success,
  temuan definisi success, status H4 eksploratif, rencana, dan keputusan yang
  perlu diambil. Perubahan angka dan klaim ini sudah disesuaikan di laporan
  progres.

#### Fixed

- Menghapus deretan karakter tak sengaja di awal Bab III.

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
