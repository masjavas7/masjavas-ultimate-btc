# MASJAVAS ULTIMATE BTC — All-in-One

Indikator keputusan Bitcoin satu paket untuk TradingView, ditulis dalam Pine Script v6.
Satu script menggantikan tumpukan indikator: tren, struktur, Pivot, volume, VWAP,
multi-timeframe, dan satu kotak keputusan yang menjelaskan maksudnya sendiri.

## Fitur

- **Dashboard 3 kolom**: nama, nilai, dan keterangan maksudnya dalam bahasa sederhana.
  Tinggal baca kolom kanan untuk tahu artinya.
- **Keputusan bertingkat**: WATCH NAIK/TURUN (pantau, belum masuk),
  SIAP BUY/SELL (zona murah/mahal terukur, siap bertahap),
  BUY/SELL (tren terkonfirmasi penuh).
- **Pivot otomatis mengikuti timeframe**: intraday memakai Pivot harian,
  harian memakai mingguan, mingguan memakai bulanan. R1/R2/R3 dan S1/S2/S3
  berangka harga.
- **Tren**: EMA 20/50/200, SuperTrend, BOS/CHoCH, premium/discount.
- **Volume**: volume sekarang dan rata-rata 20 dalam angka BTC besar,
  kekuatan volume, OBV, VWAP harian/mingguan.
- **Skor ternormalisasi** dengan alasan penahan keputusan yang eksplisit.
- **Kapitulasi/Euforia**: hitungan 5 tanda penjual/pembeli habis (BUY n/5, SELL n/5),
  muncul pada 4/5 di zona SIAP.
- **Rencana trade**: garis entry, STOP LOSS, TAKE PROFIT berlabel BUY/SELL,
  ukuran posisi dari modal dan risiko persen.
- **Real-time saja**: tanda dan label hanya 30 bar terakhir, masa lalu tidak
  memenuhi grafik. Ringan di semua timeframe 5 menit sampai 1 hari
  (menghitung 1.200 bar terakhir).

## Cara pasang

1. Buka chart TradingView, misalnya `BINANCE:BTCUSDT`.
2. Buka **Pine Editor** di panel bawah chart.
3. Hapus isi editor, tempel **seluruh** isi file `MASJAVAS-ULTIMATE-BTC.pine`.
4. Klik **Save**, beri nama `MASJAVAS ULTIMATE BTC`.
5. Klik **Add to chart**.
6. Preset bawaan **Bersih** dan Pivot **Otomatis** — tidak perlu diubah.
   Preset lain (Trader, Smart Money, Lengkap, Manual) tersedia di pengaturan.

Catatan: akun TradingView Basic hanya punya 1 slot script tersimpan,
jadi script lama bisa tergantikan. Cadangkan dulu bila perlu.
Memasang script sendiri bisa di akun gratis; yang terkunci paket berbayar
hanya menerbitkan ke katalog publik TradingView.

## Cara baca

- **KEPUTUSAN** adalah baris utama. WATCH berarti pantau, jangan kejar.
  SIAP berarti harga di zona murah/mahal terukur, siapkan masuk bertahap.
  BUY/SELL berarti tren, timeframe besar, skor, dan lokasi searah.
- **Skor/Alasan**: 60 ke atas kuat naik, 40 ke bawah kuat turun,
  di tengah masih ragu. Alasan di samping skor adalah penahan keputusannya.
- **Trigger/Pivot**: harga di atas Pivot bias naik, di bawah Pivot bias turun.
  Angka trigger adalah target/support berikutnya.
- **Kapitulasi/Euforia**: belum 4/5 berarti tanda belum muncul.
  Rasa takut ekstrem adalah syarat lokasi, bukan perintah masuk;
  masuk bertahap dan hormati stop loss.
- **Sinyal terakhir** adalah riwayat, bukan perintah sekarang.

## Peringatan

Ini alat bantu keputusan, **bukan nasihat keuangan dan bukan janji profit**.
Indikator sebagus apa pun tidak membuat seseorang otomatis menjadi trader
profesional; uji dulu dengan paper trading dan catat hasilnya sebelum
memakai uang nyata. Selalu pakai stop loss dan ukuran posisi yang sanggup
kamu tanggung risikonya.
