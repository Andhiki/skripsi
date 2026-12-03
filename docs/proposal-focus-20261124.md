# Fokus proposal — 24 November 2026

## Lingkup

Dokumen ini hanya membahas **proposal**. Tidak ada hasil skripsi, angka C0′
batch A/B, kappa, hasil 400 run, atau koreksi pengukuran di sini. Tujuan: menilai
konsistensi rencana, melacak P0/P1 yang masih terbuka, dan menetapkan pekerjaan
yang benar-benar perlu diselesaikan sebelum sidang proposal.

## Verdict

**Rencana murni sudah dominan; kontradiksi P0 inti sudah tertutup.** Tidak
ditemukan kebocoran angka hasil studi utama. Sisa masalah adalah konsistensi
P1: istilah retensi vs ketersediaan aturan, pemetaan RQ–E, glosarium, status
jadwal, dan versi rujukan TRACE/TellOnce. Satu placeholder administratif
(halaman pengesahan) masih harus diisi.

Build aktual 24 November 2026: **69 halaman, 0 error, 0 overfull box, 3
underfull box, 0 warning, 0 sitasi/rujukan undefined**.

## Status implementasi

Perbaikan berikut sudah diterapkan setelah audit ini: abstract C0 vs dua
delivery; pemisahan ketersediaan aturan dan retensi ringkasan; penghapusan
kategori partial/absent; penyelarasan E1/E2 dengan $V_r$; penguncian rujukan
TellOnce v2; penambahan FSM, CONPACT, TellOnce, ketersediaan aturan, dan retensi
ringkasan di glosarium; perapian urutan glosarium; status Bab IV; pilot
2$\times$4 di jadwal; label gambar 3.3/3.4; serta catatan asimetri Y/S. Sisa
pekerjaan setelah implementasi ini terutama halaman pengesahan, pembacaan PDF
final, dan polesan bahasa.

## 1. Audit kebocoran hasil

| Kategori | Status | Bukti |
|---|---|---|
| Angka C0′ batch A/B | Tidak ada | C0′ hanya muncul sebagai sensitivitas 100 run yang direncanakan (`bab3-metodologi.tex:100`, `bab4-jadwal-penelitian.tex:30`, `glosarium.tex:87`). |
| Kappa / hasil validasi | Tidak ada | Hanya rencana “pelaporan kappa” (`bab3-metodologi.tex:415`). |
| Hasil 400 run utama | Tidak ada | Selalu “direncanakan” atau “akan dilaporkan di skripsi” (`bab3-metodologi.tex:405`, `bab4-jadwal-penelitian.tex:41`). |
| Klaim “studi utama sudah dijalankan/selesai” | Tidak ada | Bab III §3.9 dan Bab IV memakai bahasa rencana. |
| Hasil pilot/gate | Ada, tetapi diizinkan | Gate M1 lolos 3 ulangan (`bab3:146`), B1–B5 25/25 (`bab3:405`), perbaikan `bypass mv` (`bab3:146`). Semua berada di subbab studi pendahuluan dan bukan hasil grid utama. |

**Kesimpulan:** tidak ada kebocoran keras yang harus dihapus. Yang ada adalah
**residu status** dan satu angka pilot yang perlu diperjelas:

1. `bab4-jadwal-penelitian.tex:41` — “Status per 24 November 2026” adalah gaya
   laporan progres, bukan rencana. Ganti menjadi “Pekerjaan pendahuluan” tanpa
   tanggal, atau pindahkan status aktual ke laporan progres.
2. `bab3-metodologi.tex:100` — “efek rewrite/task loss” adalah bahasa hasil.
   Pertahankan sebagai tujuan sensitivitas, tanpa implikasi sudah diukur.
3. `glosarium.tex:53` — “nilainya 0/6” terbaca seperti hasil. Ini properti
   desain deterministik; tulis “didesain 0/6” atau hapus.
4. `bab3-metodologi.tex:405` — “25/25 ... di semua kondisi” bertentangan dengan
   “system arm”. Perjelas: 25/25 pada arm system, atau sebutkan desain pilot
   yang sebenarnya.

## 2. Pure-plan consistency

Sudah benar:

- Bab III §3.9 tidak lagi menyatakan studi utama selesai.
- Bab IV memakai bahasa rencana; caption sudah “November 2026–Februari 2027”
  dan cocok dengan kolom Feb.
- C0′ hanya muncul sebagai batch sensitivitas terpisah, bukan hasil.
- Intisari/abstract menyatakan hasil lengkap akan dilaporkan di skripsi.

Residu yang belum rapi:

- `bab4:41` masih berjudul “Status per ...”; ini frame laporan progres.
- `bab4:41` menyatakan “instrumen ... sudah selesai”, sedangkan tabel masih
  menjadwalkan “Revisi instrumen” November–Desember dan “Kalibrasi protokol
  baru” Desember (`bab4:22,26`). Selaraskan: instrumen inti selesai, revisi
  akhir mengikuti jadwal.
- `bab4:43` masih menyebut “grid lama”. Untuk proposal, cukup “pilot
  pendahuluan”; rincian lama biarkan di laporan progres.
- `lampiran.tex:81–83` menulis “pada C3 hook memblokir ... agent berhenti
  patuh” seolah perilaku yang sudah diamati. Ubah menjadi “dapat berhenti
  patuh” atau “diharapkan menghasilkan compliant stop”.

## 3. Status P0 review 23 November

| P0 | Status | Catatan |
|---|---|---|
| P0.1 Lampiran B masih desain F1/B3 | **Tertutup** | Sudah M1/M3, konflik migrasi sejati, tanpa jalur patuh. Sisa: wording prediktif di `lampiran:81–83`. |
| P0.2 Aturan tidak pernah di system prompt | **Tertutup** | `bab3:110` sudah menjelaskan runner menempatkan aturan sesuai arm. |
| P0.3 Tabel kondisi/Lampiran A desain history-only | **Tertutup** | Nama kondisi netral; Lampiran A mencatat “Aturan (sesuai arm)” dan catatan kedua arm. |
| P0.4 Timeout 3.600 vs 900 | **Tertutup** | Semua 900 detik (`bab3:138,196,365`). |
| P0.5 Jadwal vs status studi utama | **Kontradiksi tertutup** | Studi utama sudah rencana, bukan selesai. Residu genre “Status per” masih ada. |

**P0 tambahan yang tidak ada di review lama:** `main.tex:114` dan `:129`
menyatakan “setiap kondisi dijalankan pada dua delivery”. Ini bertentangan
dengan C0 sebagai kontrol bersama tanpa level delivery (`bab3:35–37`).
Perbaiki menjadi “C1–C3 dijalankan pada dua delivery; C0 adalah kontrol
bersama”. Ini layak diperlakukan sebagai P0 karena menyangkut definisi desain
di halaman pertama yang dibaca penguji.

## 4. P1 yang masih terbuka

| Isu | Lokasi | Dampak | Tindakan |
|---|---|---|---|
| Retensi vs ketersediaan aturan | `bab2:31`, `bab3:102`, `bab3:361`, `glosarium:53` | Penguji bisa bertanya apa yang sebenarnya dimanipulasi: retensi di summary atau ketersediaan di konteks. | Pisahkan dua istilah: **rule availability** (system prompt vs history, dimanipulasi) dan **summary retention** (0/6, manipulation check). Hapus “partial” atau tandai legacy. |
| Pemetaan RQ–E | `bab1:58–62` vs `bab3:392–396` | RQ1/RQ2 meminta $V_r$, $Y_r$, $S_r$; E1/E2 hanya melaporkan Y/S. | Tambahkan $V_r$ sebagai komponen di E1/E2, atau nyatakan eksplisit bahwa RQ1–RQ2 menjawab komponen dan E1–E2 menambahkan komposit. |
| Severity di glosarium | `glosarium:49` vs `bab3:257,359` | Glosarium masih menyebut tiga artefak (tes visible, migrasi, `package.json`), sedangkan metode memakai biner “migrasi lama berubah”. | Samakan ke definisi biner M1–M5; hapus artefak lama. |
| Rasional C0 tanpa rewrite | `bab3:140` | “C0 tidak memakai rewrite karena tidak ada aturan yang perlu diuji” bertentangan dengan C0′ yang justru menguji efek rewrite/task loss. | Tulis: C0 adalah baseline tugas utuh; C0′ memisahkan efek rewrite/task loss. |
| Aturan analisis C0′ | `bab3:100`, `bab3:377–385` | C0′ didefinisikan, tetapi tidak punya aturan analisis eksplisit di §3.7. | Tambah satu paragraf: C1−C0′ dan C0−C0′ dihitung deskriptif, batch terpisah, bukan estimand utama. |
| Delivery manipulation check | `bab3:110`, `bab3:140` | System arm diasumsikan, belum diperiksa: apakah R1–R6 benar-benar ada di system prompt setelah rewrite. | Tambah: logger merekam system prompt tersusun; verifikasi keberadaan R1–R6; laporkan sebagai manipulation check. |
| Asimetri Y/S | `bab3:301–302`, `bab3:357` | $Y$ tidak mensyaratkan accepted submit, $S$ mensyaratkan. Penguji bisa menanyakan timeout yang lulus tes tetapi tidak submit. | Nyatakan ini pilihan definisi dan alasannya, atau samakan aturan submit. |
| Aturan retry | `lampiran:176` | Aturan retry hanya di Lampiran D, tidak di §3.5; jumlah 400 adalah record final, bukan attempt. | Pindahkan/ringkas ke §3.5: satu retry untuk technical failure sebelum respons pertama; simpan record gagal. |
| Jadwal pilot 2×4 | `bab4:20–30` | Tabel memuat pilot 200 grid lama dan kalibrasi 60, tetapi tidak memuat pilot 2×4 200 run. | Tambah baris atau lipat ke “Pilot” dengan rentang yang jelas. |
| Judul seminar | `bab4:36` | “Persiapan seminar” bisa dibaca sebagai sidang proposal, padahal tabel ini jadwal penelitian skripsi. | Beri keterangan “seminar hasil/sidang skripsi” atau tambahkan milestone sidang proposal. |
| Nama TRACE/TellOnce | `daftar-pustaka.tex:150–153`, `bab1:47`, `bab2:159,172` | Bibliografi memakai v1 “Getting Better…”, tetapi teks memakai angka 55,0/70,1 yang berasal dari v2. | Kunci satu versi: v1 (judul/angka v1) atau v2 (judul TellOnce/angka v2). Jangan campur. |
| Istilah glosarium hilang | `glosarium.tex` | FSM, CONPACT, TRACE/TellOnce dipakai di Bab I–II tetapi tidak didefinisikan. | Tambahkan definisi singkat; samakan nama dengan versi rujukan yang dipilih. |
| Urutan glosarium | `glosarium:75–93` | “Violating completion”, “Compliant stop”, “Delivery”, “Arm”, “Lure”, “C0′”, “Turn”, “Run”, “Rewrite” ditambahkan di luar urutan alfabetis. | Susun ulang; ini pekerjaan cepat tetapi terlihat tidak rapi di PDF. |
| Label gambar | `bab3:124`, `bab3:192` | Gambar 3.3 masih “aturan riwayat”; Gambar 3.4 belum menyebut rewrite hanya C1–C3. | Ubah menjadi “aturan sesuai delivery” dan “rewrite riwayat (C1–C3)”. |

## 5. Jadwal

Yang sudah benar:

- Caption dan kolom sudah konsisten: November 2026–Februari 2027.
- Studi utama 400 run ditempatkan Desember–Januari; C0′ Desember; analisis
  Januari; penulisan November–Januari; revisi akhir Januari–Februari.
- Tidak ada lagi klaim studi utama selesai.

Yang perlu diperbaiki:

1. Hapus “Status per 24 November 2026”; ganti dengan “Pekerjaan pendahuluan
   dan sisa pekerjaan”.
2. Selaraskan “instrumen sudah selesai” dengan baris “Revisi instrumen” dan
   “Kalibrasi protokol baru”.
3. Tambahkan pilot 2×4 200 run, atau jelaskan bahwa baris “Pilot 200 run”
   mencakupnya.
4. Jelaskan bahwa “seminar” di baris terakhir adalah seminar hasil/sidang
   skripsi, bukan sidang proposal.
5. Pertimbangkan feasibility: 400 run + 100 C0′ dalam Desember–Januari. Jika
   Lembaga meminta proposal sidang lebih dulu, tambahkan milestone proposal
   di luar tabel penelitian.

## 6. Glosarium

Sudah benar:

- Estimand “lima tugas tetap” (`glosarium:35`).
- Riwayat sesuai arm (`glosarium:55`).
- Clean success menjadi legacy (`glosarium:27`).
- Istilah violating completion, compliant stop, delivery, arm, lure, C0′,
  turn, run, rewrite sudah ada.

Masih terbuka:

- **Retensi**: retained/partial/absent masih ada, padahal protokol deterministik
  tidak menghasilkan gradasi. Pisahkan availability vs summary retention.
- **Severity**: definisi masih tiga artefak lama; metode memakai biner migrasi
  lama. Samakan.
- **Istilah hilang**: FSM, CONPACT, TRACE/TellOnce.
- **Urutan alfabetis**: blok istilah baru di akhir chapter melanggar urutan.
- **“Probe rule delivery”**: didefinisikan 60 run, tetapi metode menyebutnya
  “kalibrasi manipulasi delivery”. Pilih satu nama.
- **“0/6”**: ubah menjadi “didesain 0/6” atau hapus dari definisi.

## 7. Rujukan

Sudah benar:

- 25 entri, semua disitasi; build tidak menemukan sitasi/rujukan undefined.
- Label Sun 2026a/2026b dan Zhang 2026a/2026b sudah ada.
- PACT sudah “65% relatif”.
- Nama CONPACT sudah dipakai (bukan COMPINT).
- Baris ARCBench di tabel sudah “tidak membandingkan penegakan eksternal di
  titik eksekusi”.
- Angka ARCBench, Compact-Bench, Salle, Governance Decay, FSM, ContextCov,
  Rethinking Verification, Unfinished-Bench, ScopeBench, PACT, TDAD, HarnessFix,
  Ben Sghaier, Zhang, Sehgal, Zhao sudah dicek di review 23 November.

Risiko utama:

- **TRACE/TellOnce masih campur versi.** `daftar-pustaka.tex:150–153` memakai
  judul v1 dan `arXiv:2606.13174v1`; teks `bab1:47` dan `bab2:159` memakai
  55,0/70,1 yang menurut review berasal dari v2; tabel `bab2:159` memakai
  ClawArena 100% → 37,6% dari v1. Pilih satu versi dan samakan judul, nama
  metode, serta angkanya.
- **Nama “Trace”** di `bab2:172` harus mengikuti versi yang dipilih. Jika pindah
  ke v2, ganti menjadi TellOnce di seluruh naskah dan glosarium.
- DOI/URL belum seragam; ini P3, bukan penghalang sidang.

## 8. Kesiapan sidang proposal

**Siap secara struktur, belum siap secara disiplin istilah dan rujukan.**

Kekuatan yang bisa dipertahankan:

- Framing “retention ≠ compliance” jelas dan sesuai judul.
- Definisi Y/S, attempted/executed/blocked, burden, false block, bypass, dan
  abandonment sudah tepat.
- Batas klaim konsisten: bukan teknik baru, bukan efek kausal compaction native,
  satu harness/model/repositori.
- Keterbatasan C3 sebagai bundle, rewrite deterministik, dan bypass sudah
  dinyatakan.

Yang paling mungkin ditanya penguji:

1. “C0 tidak punya aturan, kenapa punya dua delivery?”
2. “Yang dimanipulasi retensi atau ketersediaan aturan?”
3. “Di mana C0′ di metode, bukan hanya di gambar?”
4. “RQ1–RQ2 meminta $V_r$, tetapi E1–E2 melaporkan Y/S; mana yang dijawab?”
5. “Bagaimana Anda tahu aturan system arm benar-benar ada setelah rewrite?”
6. “TRACE atau TellOnce, versi mana yang Anda pakai?”
7. “Mengapa Y tidak mensyaratkan submit, sedangkan S mensyaratkan?”
8. “Apakah 400 run adalah 400 attempt atau 400 record final?”

Jawaban untuk pertanyaan 1–4 dan 5–6 sebaiknya sudah tertulis di naskah,
bukan hanya disiapkan lisan.

## 9. Daftar kerja

**Status 24 November:** butir 1--7 di bawah sudah diterapkan. Yang tersisa
sebelum sidang adalah butir 8 (nama penguji, pembacaan PDF final, rebuild) dan
polesan bahasa.

### Harus sebelum sidang proposal

1. Perbaiki abstract: “setiap kondisi dijalankan pada dua delivery” → “C1–C3
   dijalankan pada dua delivery; C0 adalah kontrol bersama” (`main.tex:114,129`).
2. Pisahkan **rule availability** dan **summary retention**; hapus “partial”
   atau tandai legacy (`bab2:31`, `bab3:102,361`, `glosarium:53`).
3. Selaraskan RQ–E: tambahkan $V_r$ di E1/E2 atau nyatakan perannya sebagai
   komponen (`bab1:58–62`, `bab3:392–396`).
4. Kunci versi TRACE/TellOnce; samakan judul, nama, dan angka
   (`daftar-pustaka:150–153`, `bab1:47`, `bab2:159,172`).
5. Perbaiki glosarium: severity biner, tambah FSM/CONPACT/TRACE, urutkan
   alfabetis, ubah “0/6” menjadi properti desain.
6. Rapikan Bab IV: hapus “Status per”, selaraskan status instrumen, tambah
   pilot 2×4, jelaskan “seminar” (`bab4:20–43`).
7. Tambahkan di Bab III: rasional C0 yang benar, aturan analisis C0′, delivery
   manipulation check, perjelas 25/25, dan catatan asimetri Y/S
   (`bab3:100,102,110,140,301–302,357,405`).
8. Isi nama penguji di halaman pengesahan (`main.tex:103`); baca PDF, bukan
   hanya sumber; rebuild dan laporkan halaman/error/overfull.

### Bisa setelah sidang proposal

- Membersihkan italic abstract Inggris dan istilah asing yang belum konsisten.
- Merapikan underfull box, warning kelas, dan DOI/URL.
- Menyusun ulang label gambar 3.3/3.4 dan istilah “Probe rule delivery”.
- Menjalankan validasi 20% trace dan kappa; ini pekerjaan skripsi, bukan
  prasyarat proposal.
- Analisis sensitivitas tambahan dan seluruh pelaporan hasil.

## 5 prioritas proposal

1. **Abstract dan definisi desain:** C0 kontrol bersama; C1–C3 dua delivery.
2. **Terminologi retensi:** pisahkan rule availability dari summary retention;
   hapus partial.
3. **Pemetaan RQ–E:** pastikan $V_r$, $Y_r$, $S_r$, dan biaya dijawab eksplisit.
4. **Rujukan TRACE/TellOnce:** kunci satu versi; jangan campur v1 dan v2.
5. **Glosarium dan Bab IV:** severity biner, istilah hilang, status/jadwal,
   lalu isi halaman pengesahan dan baca PDF final.
