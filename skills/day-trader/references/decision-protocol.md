# Protokol Keputusan Bitcoin — arah, lokasi, pemicu, penghambat

Paper only, long-only, risiko maks 1–2%. Protokol ini mencegah empat
kesalahan yang pernah terjadi nyata (25–26 Des 2026): mencampur arah dengan
lokasi, menyebut tembus lemah sebagai sah, menunggu konfirmasi tanpa akhir,
dan label lama berlawanan arah masih tampil.

## Empat kotak wajib (isi semua, jangan digabung)

1. **Arah/regime** — 1W, 1D, 4H, 1H masing-masing: tren naik/turun/datar
   dari struktur (HH/HL vs LH/LL), EMA 20/50/200, SuperTrend, kemiringan
   regresi linear. Nyatakan konflik antar-timeframe apa adanya.
2. **Lokasi** — premium/discount terhadap range, jarak % ke Pivot/POC/
   VAH/VAL/PDH/PDL/PWH/PWL/session High-Low terdekat di atas dan bawah.
   Tembok berikut = level di atas yang membatasi ruang gerak; hitung R:R
   ke tembok itu, bukan ke target impian.
3. **Pemicu** — kejadian teramati yang mengubah rencana jadi aktif:
   candle timeframe rencana TERTUTUP menembus level, retest bertahan
   (close kembali di sisi tembus), sweep+displacement+reclaim, BOS
   terkonfirmasi. Wick, candle berjalan, dan "hampir tembus" bukan pemicu.
4. **Penghambat** — alasan persis kenapa belum/tidak masuk: volume tembus
   <1,0× rata-rata, lokasi premium, tembok <1,5R, funding ekstrem,
   rilis makro <2 jam, bias TF besar berlawanan, data basi.
   Termasuk ringkasan checklist fundamental (halving/siklus, ETF
   cost basis + arus, bandar besar, miner — btc-three-layers.md)
   bertanggal: ≥2 kelompok menekan = grade turun satu tingkat,
   tahap 1 diperkecil; fundamental tidak pernah jadi pemicu.

## Kelas tembus (satu vonis, tidak naik kelas oleh retest)

- **BREAKOUT SAH:** close di atas level + volume tutup ≥1,0× + struktur
  mendukung. Status ditahan persisten sampai gagal/retest/level berikut;
  tidak ditimpa status level lain.
- **BREAKOUT LEMAH:** close di atas level tetapi volume <1,0× atau skor/
  konfluensi rendah. Retest bertahan TIDAK mengubahnya jadi sah; hanya
  mengizinkan tahap 1 tangga dengan risiko diperkecil.
- **DITOLAK:** wick menembus, close kembali di bawah level (sweep bila ada
  pool jelas). **GAGAL:** sesudah sah/lemah, close kembali menembus level
  ke bawah. **BELUM:** belum ada close menembus — jangan sebut breakout.
- Cermin untuk breakdown (dibaca sebagai jangan-kejar/invalidasi, long-only).

## Tangga entry bertenggat

| Tahap | Pemicu | Porsi risiko rencana | Batal bila |
|---|---|---|---|
| 1 | Tembus tertutup (sah/lemah) + retest bertahan | 1/3, risiko diperkecil bila lemah | Close kembali < level tembus |
| 2 | Tembok berikut tembus tertutup vol ≥1,0× + retest | 1/3 | Close kembali < tembok itu |
| 3 | 1D/1W reclaim level penentu, atau kapitulasi ≥4/5 + momentum balik | 1/3 | Close TF besar kembali < level penentu |

- Setiap tahap: entry, stop, target, R:R bersih, **batas candle**
  (mis. 12 candle 1H / 6 candle 4H). Lewat batas tanpa pemicu = rencana
  gugur, tulis ulang dari kotak 1. Menunggu adalah keputusan bertenggat,
  bukan keadaan permanen.
- Total risiko semua tahap ≤ cap rencana (1–2%); tahap berikutnya hanya
  bila tahap sebelumnya tidak invalid. Jangan averaging down di luar tangga.
- Skenario turun wajib ditulis: level retest bawah, syarat skor/konfluensi
  minimum, dan apa yang membatalkan bias naik sepenuhnya.

## Grading & keputusan akhir

A+ / A / B seperti SKILL.md §3. Keputusan akhir hanya tiga:
`PAPER-PLAN` (tangga + sizing + jurnal), `WATCH` (pemicu + tenggat tertulis),
`LEWATI` (alasan satu baris). Tidak ada "beli sekarang" tanpa pemicu tertutup.
Skor indikator bukan probabilitas; kapitulasi/euforia <4/5 = belum muncul.
