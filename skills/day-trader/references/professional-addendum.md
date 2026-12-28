# Addendum Profesional — pola adopsi 15 Des 2026

Ditulis ulang dengan kata-kata sendiri dari audit read-only 3 repo publik.
Kode repo TIDAK diinstal dan TIDAK dijalankan; hanya polanya yang diadopsi.

| Repo | Lisensi | Yang diadopsi | Yang ditolak |
|---|---|---|---|
| `Jakeschincariol/trader-skill` | MIT | Screener fundamental, copycat 13F, rebalance, tax-lot (konsep) | Modul broker Alpaca (kredensial+order), skrip Python-nya |
| `samibajwaisking/cipher-trading-skill` | MIT | Grading setup A+/A/B, struktur SMC/ICT sebagai bahasa analisis, kartu rencana entry/TP/SL | Klaim "sinyal elit/institusional", janji akurasi |
| `pyuan07/trading-skills` (trading-agents) | Apache-2.0 | Debat bull vs bear, debat risiko, keputusan akhir terstruktur | Integrasi moomoo, skrip fetch-nya |

## 1. Debat bull vs bear (sebelum tiket paper)

Untuk setiap kandidat yang lolos scan, tulis dua sisi secara eksplisit:
- **Bull:** setup, katalis, struktur harga yang mendukung.
- **Bear:** alasan setup bisa gagal (resistance dekat, berita buruk,
  volume lemah, pasar keseluruhan turun).
- **Debat risiko:** agresif (ukuran penuh), konservatif (ukuran kecil/
  lewati), netral (ukuran tengah) — pilih satu dengan alasan tertulis.
Keputusan akhir hanya: `PAPER-PLAN` / `LEWATI`. Tidak ada "beli".

## 2. Grading setup (bahasa, bukan janji)

- **A+**: setup + katalis + volume + ruang gerak ke target ≥2R bersih.
- **A**: setup + salah satu pendukung kuat.
- **B**: setup saja — default LEWATI kecuali alasan tertulis.
Grade adalah label kualitas rencana, BUKAN peluang menang.

## 3. Struktur harga (SMC/ICT sebagai kosakata)

Boleh menyebut: swing high/low, break of structure, liquidity sweep,
fair value gap, order block — selalu sebagai deskripsi struktur yang
terlihat di chart, tidak pernah sebagai kepastian arah berikutnya.

## 4. Screener fundamental (swing, bukan day-trade)

Filter contoh: kapitalisasi, pertumbuhan revenue/EPS dari filing SEC,
margin, utang. Hasil screener = daftar riset, bukan rekomendasi.
Angka selalu dari filing (EDGAR), sebut periode + tanggal filing.

## 5. Copycat 13F (konsep)

Baca filing 13F-HR investor institusional di EDGAR: posisi, bobot,
perubahan kuartal. Data terlambat ±45 hari — selalu sebut keterlambatan
itu. Meniru portofolio orang lain bukan strategi yang terbukti.

## 6. Rebalance & tax-lot (konsep edukasi)

- Rebalance: bandingkan bobot aktual vs target, hitung selisihnya;
  keputusan eksekusi selalu milik user di brokernya sendiri.
- Tax-lot: konsep FIFO/LIFO/specific-ID dan wash sale (AS) sebagai
  edukasi umum, bukan nasihat pajak; arahkan ke konsultan pajak.

## 7. Jurnal paper trade (wajib)

Setiap rencana paper dicatat: tanggal, ticker, setup, grade, entry,
stop, target, ukuran, alasan bull/bear, hasil paper, pelajaran.
Review mingguan: hit rate paper, R rata-rata, kesalahan berulang.
Jurnal adalah alat belajar; angka paper tidak menjanjikan hasil riil.

## Pagar keras (berlaku di semua modul)

- Paper trading default. Order nyata: TIDAK PERNAH oleh Muse; hanya
  user sendiri di brokernya, di luar skill ini.
- Risiko per trade maks 1–2% modal paper; stop ditetapkan sebelum entry.
- Tidak ada kredensial broker diminta/disimpan/diulang.
- Bukan nasihat keuangan; tidak ada prediksi harga; tidak ada janji untung.
