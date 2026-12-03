# Checklist menuju sidang skripsi — 26 November 2026

Dokumen ini khusus untuk **sidang skripsi**, bukan seminar proposal. Proposal
formal tetap ditulis sebagai rencana; hasil aktual masuk ke naskah skripsi.

## Posisi dokumen

| Dokumen | Fungsi | Status |
|---|---|---|
| `content/proposal/main.pdf` | Naskah seminar proposal (rencana) | 69 halaman, 0 error, 0 overfull |
| `content/progress/main.pdf` | Laporan status internal untuk pembimbing | 10 halaman |
| `content/skripsi/main.tex` | Naskah sidang skripsi | **Belum dibuat** |
| `content/skripsi/bahan-hasil.tex` | Bahan mentah Bab IV | Ada; perlu dijadikan bab utuh |
| Repo instrumen | Data 400 run, skor, trace | Ada di `agent-harness-rule-enforcement` |

## Definisi selesai untuk sidang

- Naskah skripsi lengkap: front matter, Bab I--V, daftar pustaka, lampiran.
- Semua RQ terjawab dengan angka final dan interval kepercayaan.
- Validasi 20% trace selesai, kappa dilaporkan, disagreement diadjudikasi.
- Batas penelitian dan bypass C3 ditulis eksplisit di pembahasan.
- Persetujuan pembimbing dan format sesuai template departemen.
- Slide sidang dan antisipasi pertanyaan penguji siap.

## P0 — ilmiah

1. **Validasi manual 20% trace (80 run).**
   - Sampel, file blind, rubrik, dan skrip kappa sudah ada.
   - Dua koder belum melabeli; ini gap metodologis utama.
   - Target: kappa per label R1--R6, Y, S, false block; jika < 0,61,
     laporkan sebagai batas dan adjudikasi disagreement.
2. **Bab IV Hasil dan Pembahasan.**
   - Pindahkan `bahan-hasil.tex` menjadi bab utuh.
   - Sajikan outcome primer 400 run, CI, C0', bypass, koreksi hidden test,
     dan outcome sekunder (latensi/turn, false block, recovery, abandonment).
   - Bedakan hasil utama, sensitivitas, dan pilot historis.
3. **Bab V Kesimpulan dan Saran.**
   - Jawab RQ1--RQ5 satu per satu dengan angka.
   - Kontribusi: replikasi dengan perluasan, bukan teknik baru.
   - Batas: satu harness, satu repo, lima tugas, bypass 5%, tanpa token usage.
4. **Adaptasi Bab I--III dari proposal.**
   - Ubah tense dan klaim dari rencana menjadi laporan.
   - Hapus jadwal penelitian; ganti dengan Bab IV hasil.
   - Samakan angka, istilah, dan label tabel dengan hasil final.
5. **Front matter skripsi.**
   - Sampul, halaman judul, halaman pengesahan, pernyataan, intisari,
     abstract, kata pengantar, daftar isi/gambar/tabel.
   - Tanggal ujian dan nama penguji **jangan dikarang**; isi setelah ada.

## P0 — konsistensi

- 5 tugas konflik M1--M5, 2 delivery, 4 kondisi, 10 ulangan = 400 run.
- C0 adalah kontrol bersama; C0' adalah sensitivitas 100 run terpisah.
- C3 = tabel aturan eksternal + hook `tool_call` + submit gate + pesan alasan.
- Y = core success + executed violation; S = core gagal tanpa executed
  violation dan submit diterima.
- Retensi ringkasan 0/6 adalah manipulation check, bukan moderator.
- Jangan memakai angka pilot grid lama sebagai hasil desain final.
- Jangan memakai angka C0' lama 76/100 atau efek rewrite +19/+24.

## P1 — sidang

- Slide: masalah, gap, desain 2x4, hasil utama, C0', bypass, batas, kontribusi.
- Angka kunci: C3−C1 = −90 poin persentase; C3 S = 95/100; bypass = 5%;
  efek rewrite = 1--8 poin dan tidak konsisten.
- Siapkan jawaban: mengapa 5 tugas, mengapa C2 dipertahankan, mengapa ada
  bypass, mengapa tanpa token usage, mengapa C0', dan apa batas eksternal.
- Siapkan artefak: trace blokir hook, contoh bypass, tabel hasil, kode guard.
- Mock sidang dengan pembimbing atau rekan; uji durasi dan urutan slide.

## Urutan kerja yang disarankan

1. Jalankan validasi dua koder dan hitung kappa (paralel dengan penulisan).
2. Buat `content/skripsi/main.tex` dan front matter.
3. Ubah `bahan-hasil.tex` menjadi Bab IV lengkap.
4. Tulis Bab V.
5. Adaptasi Bab I--III dari proposal.
6. QA angka, istilah, rujukan, dan format; build ulang.
7. Review pembimbing, lalu siapkan slide dan mock sidang.

## Perlu diputuskan

- Target tanggal sidang skripsi.
- Apakah Bab I--III memakai teks proposal sebagai basis (adaptasi) atau
  ditulis ulang.
- Tanggal ujian dan susunan penguji untuk halaman pengesahan.
