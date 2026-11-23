# Changelog

Catatan perubahan naskah dan perkakas penulisan. Perubahan yang belum dibekukan
dicatat di `Unreleased`, dikelompokkan berdasarkan tanggal perubahan dicatat
(`YYYY-MM-DD`), dengan tanggal terbaru di atas. Tanggal ini bukan tanggal rilis.

Riwayat sebelum changelog ini dibuat tidak tersedia: repositori git baru dibuat
pada 2026-11-10.

## Unreleased

### 2026-11-23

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
