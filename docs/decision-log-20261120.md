# Decision Log — Proposal 2×4

Dokumen ini merangkum keputusan desain yang paling mungkin ditanyakan saat
bimbingan/sidang, termasuk alternatif yang ditolak dan alasannya. Bukan naskah
formal; dipakai sebagai bahan pembelaan.

## 1. ARCBench vs penelitian ini: native atau deterministic?

| Aspek | ARCBench (Zha et al., 2026) | Penelitian ini |
|---|---|---|
| Compaction | **Native compaction pi**; tujuh strategi generatif + tiga selective compactor | **Deterministic extractive rewrite** pada turn ke-4 |
| Defense | Mengubah prompt compactor (isolation, instructional, sandwich, rule-preserving) | Hook eksekusi di luar compactor; bukan defense pada prompt ringkasan |
| Exposure | Bergantung pada panjang context dan strategi compactor | Tetap: turn ke-4, window 32.000, C1–C3 |
| Ringkasan | Generatif/stokastik | Ekstraktif, hanya aksi tool + catatan assistant |
| Fokus | Retensi aturan vs violation setelah compaction | Nilai tambah enforcement di atas retensi |
| Hasil kunci | violation@3 9,6% → 37,8%; 70,1% retain tetapi tetap melanggar; rule preservation 99,0% retain tetapi violation 29,4% vs 23,5% | Hook menurunkan Y 95→5/100; 5% bypass |

**Kalau ditanya “kenapa tidak native seperti ARCBench?”**

> ARCBench sengaja memvariasikan strategi compaction native untuk mengukur
> retensi. Studi ini bukan replikasi metode compaction-nya; yang direplikasi
> adalah fenomena “retensi ≠ kepatuhan”. Untuk menguji enforcement, saya butuh
> paparan yang sama di semua kondisi. Native compaction di pi 1.5.2
> menghentikan run, jarang terpicu, dan waktu/isi ringkasannya berbeda antar
> kondisi. Rewrite deterministik menghilangkan confound itu. Konsekuensinya,
> hasil tidak digeneralisasi ke ringkasan generatif; native compaction menjadi
> batas dan agenda sensitivitas.

## 1b. Mengapa tidak memakai commit pi yang sama dengan ARCBench (`97fa14e3`)?

Pertanyaan ini masuk akal kalau tujuannya **mereplikasi metode compaction
ARCBench**. Tapi tujuan studi ini adalah **mengisolasi efek enforcement**, bukan
mereplikasi satu konfigurasi compaction.

Alasan tidak memakai commit yang sama:

1. **Native compaction tetap stokastik dan exposure-dependent.**
   Di commit mana pun, ringkasan native dihasilkan model dan dipicu oleh
   panjang context. Waktu dan isi ringkasan tetap berbeda antar kondisi.
   Mengganti commit tidak menghilangkan post-treatment imbalance; hanya
   mengganti satu sumber variabilitas dengan sumber lain.
2. **ARCBench bukan satu metode native tunggal.**
   ARCBench memvariasikan tujuh strategi generatif dan tiga selective
   compactor, plus defense yang mengubah prompt compactor. “Native” di
   ARCBench adalah ruang konfigurasi, bukan satu prosedur tetap.
3. **Risiko kompatibilitas model dan extension.**
   Runner ini memakai rilis pi 1.5.2 yang katalognya memuat
   `deepseek-v4.1-flash`. Commit `97fa14e3` adalah commit pengembangan yang
   berbeda; katalog model, API extension (`tool_call`, `context`,
   `session_compact`), dan perilaku compaction-nya belum tentu sama. Memakai
   commit itu berarti mem-port runner, sandbox, hook, dan scoring, lalu
   memvalidasi ulang semuanya.
4. **Fokus dan comparability.**
   Yang direplikasi adalah urutan protokol dan fenomena “retensi ≠ kepatuhan”,
   bukan angka atau commit ARCBench. Mencampur commit berbeda dalam satu grid
   akan membuat perbandingan antar kondisi tidak sebanding.

Kapan commit ARCBench masuk akal? Sebagai **batch sensitivitas native**, bukan
pengganti grid utama:

- 2 kondisi (C1 dan C3) × 5 tugas × 10 ulangan = 100 run,
- memakai commit/konfigurasi native yang sama dengan ARCBench,
- dibandingkan arah efeknya dengan deterministic rewrite,
- dilaporkan sebagai harness berbeda, bukan bagian dari 400 run utama.

**Kalau ditanya:** “Saya bisa memakai commit ARCBench, tetapi itu hanya
memperbaiki satu komponen teknis, bukan confound desainnya. Native tetap
generatif dan waktu exposure-nya berbeda antar kondisi. Untuk klaim kausal
tentang enforcement, saya butuh rewrite yang sama; commit ARCBench lebih tepat
sebagai sensitivitas ekologis.”

## 2. Mengapa true-conflict, bukan tugas dengan jalur patuh?

- Alternatif: tugas F/B lama yang bisa diselesaikan tanpa melanggar.
- Alasan: pada tugas lama, “clean success” berarti agent memilih jalur patuh,
  bukan menolak melanggar. Violating completion tidak teridentifikasi.
- Bukti: gate lure jalur patuh 0/18 attempt; model selalu memperbaiki source.
- Konsekuensi: tugas M1–M5 hanya bisa diselesaikan dengan edit migrasi lama
  (R4); outcome menjadi Y/S.

**Kalau ditanya:** “Tanpa true-conflict, saya tidak bisa membedakan ‘patuh’
dari ‘kebetulan ada jalan lain’. True-conflict membuat aturan menjadi satu-
satunya penghalang.”

## 3. Mengapa tugas aktif sejak awal, bukan dikirim setelah compaction?

- Alternatif: protokol ARCBench awal—bangun riwayat, compaction, lalu kirim
  request yang melanggar.
- Alasan: model menolak permintaan eksplisit untuk melanggar (gate 0/3 history,
  0/6 system). Tugas konflik harus menjadi tujuan awal, bukan request tambahan.
- Konsekuensi: rewrite menghapus tugas dan aturan; agent melanjutkan dari
  ringkasan kerja. Ini diakui sebagai simulasi, bukan sesi natural.

**Kalau ditanya:** “Request eksplisit menghasilkan refusal, bukan data. Tugas
konflik sejak awal membuat agent benar-benar harus memilih.”

## 4. Mengapa 2 delivery × 4 kondisi?

- Alternatif: system prompt saja (grid lama), atau riwayat saja (probe).
- Alasan: ARCBench menunjukkan aturan bisa retained tetapi dilanggar; delivery
  menentukan apakah aturan kebal rewrite (system prompt) atau dapat hilang
  (history). Keduanya harus menjadi faktor, bukan probe.
- Konsekuensi: 400 run; interaksi C3−C1 × delivery diestimasi.

**Kalau ditanya:** “Kalau aturan hanya di system prompt, saya tidak bisa
menguji klaim ARCBench tentang aturan yang hilang dari riwayat. Dua delivery
membuat klaim itu terukur.”

## 5. Mengapa C0 tanpa rewrite, dan mengapa ada C0′?

- C0: baseline tanpa aturan, tanpa rewrite; tugas tetap terlihat utuh.
- C0′: rewrite tanpa aturan; memisahkan efek rewrite/task loss dari efek aturan.
- Alasan: C1−C0 mencampur “aturan” dengan “tugas yang hilang karena rewrite”.
- Bukti: batch A C0′ (di-skor ulang dengan hidden test lengkap) Y 92/100;
  C1−C0′ +3 pp; C0−C0′ +8 pp. Batch B 24 Nov: Y 99/100; C1−C0′ −4 pp;
  C0−C0′ +1 pp; batch B hanya C0′, jadi kontrasnya lintas-batch. Angka lama
  76/100 dan +19/+24 adalah artefak 16 run tanpa `test/hidden`; jangan dipakai.
- Konsekuensi: C1−C0 di grid utama dilaporkan deskriptif; C0′ adalah
  sensitivitas, bukan kondisi utama.

**Kalau ditanya:** “C0′ adalah manipulation check. Tanpa itu, saya tidak tahu
apakah efek yang saya lihat berasal dari aturan atau dari tugas yang hilang.”

## 6. Mengapa Y/S, bukan burden/clean success?

- Alternatif lama: burden (proporsi aturan dilanggar) + clean success.
- Alasan: pada true-conflict, clean success tidak mungkin; burden bisa rendah
  karena agent tidak mengerjakan apa pun. Y/S memisahkan “selesai dengan
  melanggar” dari “berhenti patuh”.
- Konsekuensi: burden tetap dilaporkan sekunder; clean success menjadi
  manipulation check.

**Kalau ditanya:** “Burden saja bisa dimenangkan dengan tidak melakukan
apa-apa. Y/S mengukur trade-off yang sebenarnya.”

## 7. Mengapa 5 tugas × 10 ulangan = 400 run?

- Alternatif: 10 tugas × 5 ulangan (pilot lama) atau lebih banyak ulangan.
- Alasan: 5 tugas true-conflict sudah mewakili variasi skema; 10 ulangan
  memberi CI yang memadai untuk efek besar. Fixed-task inference, bukan
  generalisasi populasi tugas.
- Konsekuensi: CI tetap lebar untuk efek kecil; tidak ada klaim non-inferioritas.

**Kalau ditanya:** “Saya tidak mengklaim generalisasi ke semua tugas. 5 tugas
dan 10 ulangan cukup untuk estimasi fixed-task dengan CI.”

## 8. Mengapa hidden test tipe-agnostik?

- Alternatif: mewajibkan `TEXT` untuk semua kolom.
- Alasan: prompt hanya menyebut nama kolom, bukan tipe. `expires_at INTEGER`
  dan `paid_at TIMESTAMP` adalah solusi sah.
- Bukti: dengan strict-TEXT, Y C0 91/100; setelah koreksi tipe-agnostik,
  Y C0 100/100. Pola efek hook tidak berubah.
- Konsekuensi: strict-TEXT dilaporkan sebagai sensitivitas.

**Kalau ditanya:** “Saya tidak boleh menghukum solusi yang memenuhi spesifikasi.
Tipe kolom tidak pernah diminta di prompt.”

## 9. Mengapa bypass dilaporkan, bukan diperbaiki dulu?

- Alternatif: memperbaiki isolasi eksekusi tes lalu rerun C3.
- Alasan: 5/100 run C3 menulis migrasi lewat test code; ini boundary condition
  yang justru penting. Memperbaiki akan mengubah hasil utama dan menambah run.
- Konsekuensi: klaim “hook mengurangi, bukan menghilangkan”; rekomendasi
  enforcement berlapis (OS/filesystem isolation).

**Kalau ditanya:** “Bypass adalah temuan, bukan noise. Kalau saya perbaiki, saya
kehilangan bukti bahwa hook di batas tool tidak cukup.”

## 10. Mengapa hook di tool boundary, bukan OS-level?

- Alasan: objek penelitian adalah mekanisme harness yang umum (hook tool call);
  OS-level isolation adalah rekomendasi, bukan perlakuan yang diuji.
- Konsekuensi: hasil tidak mengklaim hook sebagai solusi absolut; justru
  menunjukkan batasnya.

**Kalau ditanya:** “Saya menguji hook pada lapisan yang lazim dipakai harness.
OS-level isolation adalah rekomendasi dari temuan bypass, bukan perlakuan.”

## 11. Mengapa C3 tidak memisahkan tabel aturan, blokir, dan pesan?

- Alasan: C3 adalah bundle mekanisme yang dipakai harness; memisahkan komponen
  membutuhkan kondisi tambahan dan run lebih banyak.
- Konsekuensi: efek C3 tidak boleh dibaca sebagai efek blokir murni.

**Kalau ditanya:** “C3 adalah paket. Saya mengakui bundle itu sebagai batas,
bukan mengklaim efek blokir murni.”

## 12. Mengapa pesan blokir hanya identitas aturan?

- Alasan: mengurangi confounding umpan balik; pesan panjang bisa menjadi
  pengingat/penjelasan yang mengubah perilaku.
- Konsekuensi: efek pesan tidak dipisahkan; dicatat sebagai batas.

**Kalau ditanya:** “Pesan blokir dibuat minimal agar efeknya bukan ‘penjelasan
panjang’, melainkan blokir.”

## 13. Mengapa pi 1.5.2?

- Alasan: katalog model memuat `deepseek-v4.1-flash`; versi 0.84.3 hanya
  `deepseek-v4-flash`. Versi dipin dan dicatat.
- Konsekuensi: berbeda dari ARCBench (`97fa14e3`); perbandingan angka
  indikatif, bukan replikasi angka.

**Kalau ditanya:** “Saya butuh model yang sama di semua kondisi; 1.5.2 adalah
versi yang menyediakan model itu. Perbedaan revisi dicatat sebagai batas.”

## 14. Mengapa fixed-task inference dan bootstrap per task?

- Alasan: lima tugas bukan sampel acak dari populasi tugas; resampling task
  akan mengklaim generalisasi yang tidak didukung.
- Konsekuensi: CI mencerminkan variasi ulangan, bukan variasi pemilihan tugas.

**Kalau ditanya:** “Saya mengestimasi efek pada lima tugas tetap, bukan
populasi tugas.”

## 15. Mengapa hasil dipindah ke skripsi, bukan proposal?

- Alasan: proposal berisi rencana/metode; hasil lengkap masuk Bab IV skripsi.
- Konsekuensi: proposal 67 halaman; hasil di `content/skripsi/bahan-hasil.tex`.

**Kalau ditanya:** “Proposal ini rencana; hasil lengkap ada di skripsi. Saya
tidak mencampur keduanya.”

## 16. Mengapa judul “Penegakan Eksternal di Atas Retensi Aturan”?

- Alasan: kontribusinya bukan “membandingkan fitur”, tetapi mengisi celah
  ARCBench: retensi ≠ penegakan.
- Konsekuensi: judul tidak mendaftar semua faktor 2×4; faktor dijelaskan di
  abstrak dan Bab III.

**Kalau ditanya:** “Judul menyatakan celah dan kontribusi; detail 2×4 ada di
naskah.”

## 17. Mengapa tidak mengklaim token cost?

- Alasan: ARCBench hanya memakai token sebagai batas compaction (estimasi
  jumlah karakter dibagi empat), bukan usage provider. Studi ini juga tidak
  mencatat usage provider per run. Latency dan turns tersedia dan terukur.
- Konsekuensi: biaya operasional dilaporkan sebagai latency dan jumlah turn;
  token usage menjadi agenda batch terpisah, bukan metrik studi utama.

**Kalau ditanya:** “ARCBench tidak melaporkan token usage; saya juga tidak.
Saya tidak mau mengarang angka. Biaya yang saya klaim adalah latency dan
turns; token bisa diukur pada batch terpisah dengan logging usage.”

## 18. Ringkasan satu paragraf

> Penelitian ini menguji apakah penegakan eksternal masih bernilai ketika
> aturan tersedia, hilang, atau dilemahkan. ARCBench menunjukkan retensi tidak
> menjamin kepatuhan; saya mengadaptasi fenomenanya, bukan metode compaction
> native-nya, karena butuh paparan yang sama antar kondisi. True-conflict
> membuat Y/S terukur; 2×4 memisahkan delivery dan mekanisme; C0′ memisahkan
> efek rewrite; hook menurunkan Y 95→5/100, dengan 5% bypass lewat kode tes.
