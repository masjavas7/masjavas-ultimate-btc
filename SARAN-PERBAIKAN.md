# SARAN PERBAIKAN — MASJAVAS ULTIMATE BTC

Dokumen ini mencatat temuan perbaikan v67 dan v66 (25 Des 2026), apa
yang sudah dikerjakan dan terbukti di chart owner, ide berikutnya
yang **belum** dikerjakan, dan hal yang jujur **belum terbukti**.
Baca `skills/day-trader/SKILL.md` dulu, lalu README, baru dokumen ini.

## v67 selesai (25 Des 2026) — display saja

Verdict owner atas v66: tren linear tidak tampak, tabel 3 kolom
Kiri Bawah menutupi candle, terlalu ramai. Sudah diperbaiki tanpa
mengubah logika sinyal/skor/gerbang/tangga entry:

- Tabel 2 kolom (nama + nilai ringkas 2 baris), default Kanan Atas
  memanjang vertikal ke bawah, ukuran Kecil; Lengkap tetap 14
  baris, Ringkas 6 baris inti (ARAH, KEPUTUSAN, Kekuatan/Skor,
  Syarat, Risiko, Tren Linear), Sembunyi tetap ada.
- Panel volume default Kiri Bawah / Kecil, tidak bentrok tabel.
- Garis linear fuchsia linewidth 3 + label ujung
  `LINEAR NAIK/DATAR/TURUN ±x.xxx%/bar`.
- Label Qty/Risiko chart duplikat dihapus, label VOL spike
  diperkecil.
- Bukti: editor TradingView versi 127 tersimpan 13:18 WIB,
  instance Lengkap/Kanan Atas/Kecil + volume Kiri Bawah/Kecil;
  snapshot 1D tabel ±28% lebar kanan, candle bebas kiri-tengah,
  label `LINEAR TURUN -1.307%/bar` tampak.

Sisa sesudah v67: verdict visual owner, backtest tangga entry,
paper record, alert Basic limit 0, Rainbow belum dipasang
(detail di bawah).

## Temuan v66 poin 1–10

1. **Penghambat tidak disebut.** Sesudah retest bertahan dashboard
   tetap `TUNGGU RETEST` walau yang menahan sebenarnya volume chop,
   cooldown, atau skor/ADX. Sudah diperbaiki: `TUNGGU VOLUME/REM/
   GERBANG BUY/SELL` + angka sekarang vs syarat.
2. **Kelas tembus lemah naik oleh retest.** Tembus volume lemah
   (mis. 1h `vol tembus .76x`) tampil seperti tembus penuh sesudah
   retest. Sudah diperbaiki: kelas lemah tetap lemah, vonis kuning,
   status menulis `penuh/lemah`.
3. **Label bertumpuk dan bertentangan.** SIAP SELL lama bisa tampil
   saat vonis naik; label TP/SL kena menumpuk. Sudah diperbaiki:
   sinyal terakhir per arah dalam 12 bar, sinyal berlawanan lebih tua
   dari vonis aktif disembunyikan, label TP/SL terkelola tunggal.
4. **Dashboard terlalu tinggi (poin 4 plan).** Sudah diperbaiki di
   Fase 4 (opsi A, persetujuan owner 25 Des 2026): Skor digabung ke
   `Kekuatan/Skor`, VWAP ke `Level/VWAP`, Update ke
   `Sesi/Asia/Update`, semua info lama tetap tampil. Lengkap
   17 → **14 baris** (Fase 3 menambah Tren Linear, jadi target
   padat yang jujur 14, bukan 13), Ringkas tetap 6 baris. Editor
   v122 compile bersih; snapshot 7 timeframe dibaca sendiri, baris
   bawah bersih, candle lama masih menimpa sebagian tengah
   dashboard di beberapa timeframe tetapi lebih sedikit daripada
   17 baris. Logika sinyal/skor/gerbang/tangga/linear tidak berubah.
5. **Risiko berlawanan arah keputusan.** Harian keputusan BUY tetapi
   baris Risiko menampilkan rencana SELL lama sebagai aktif. Sudah
   diperbaiki: rencana sinkron keputusan, rencana lama jadi riwayat.
6. **ARAH campur LOKASI.** `Naik, zona mahal` mencampur arah dan
   lokasi dalam satu nilai. Sudah diperbaiki: baris `ARAH · TF`
   hanya arah, zona di keterangan `LOKASI ...`.
7. **WaveTrend hanya panah.** `WT▲/▼` tanpa nilai/zona tidak bisa
   dibaca dekat bottom/puncak. Sudah diperbaiki: nilai + zona
   oversold/pulih/naik/jenuh, mis. harian `WT -11▲ pulih`, 1h
   `WT 54▲ jenuh`, mingguan `WT -40▼ pulih` (25 Des 2026).
8. **Dekat bottom tidak disebut.** Mingguan DISCOUNT + RSI 32 +
   kapitulasi 2/5 hanya terbaca "zona murah". Sudah diperbaiki:
   `Dekat bottom, belum berbalik` + syarat sah persis (`Bottom sah
   bila tutup >55,130 atau kap ≥4/5 + WT▲`). Cermin dekat puncak
   terbukti di 1h/4h (`Puncak sah bila tutup <49,130 ...`).
9. **Menunggu tanpa keputusan (keluhan inti owner).** Berhari-hari
   "menunggu konfirmasi" dari 48,2 ke 49,4. Sudah diperbaiki dengan
   tangga entry bertahap 1/3–2/3–3/3: tiap tahap entry/acuan, gagal,
   target, Qty/risiko tahap, umur/batas N candle, dan keputusan
   berubah eksplisit lewat batas (`BATAL`/`TAHAN`). Gerbang sinyal
   penuh tidak dilonggarkan.
10. **Tidak ada indikator linear arah tren.** Sudah ditambah regresi
    linear default 50 bar: slope %/bar, Naik/Datar/Turun, posisi
    harga vs garis + jarak %, R², dan peringatan `fit lemah, jangan
    baca tren` bila R² < 0,30. Contoh 25 Des 2026: 15m `Datar
    +.002%/bar ... R² .00 | fit lemah`; harian `Turun -1.313%/bar
    ... harga di atas garis +21.7% | R² .86` (linear turun walau
    arah tembus lemah naik — beda arah disebut apa adanya);
    mingguan `Turun -.460%/bar ... R² .10 | fit lemah`.
    **Rainbow dilewati**: konteks pita Rainbow daily/weekly tidak
    muat digabung keterangan ARAH tanpa memotong teks, jadi tidak
    dipasang di v66. Ini keputusan sadar, bukan kelupaan.

## Yang belum terbukti (jujur)

- **Backtest tangga entry belum ada.** Tahap 1/3–3/3 baru terbukti
  tampil benar di snapshot 7 timeframe; belum ada uji historis
  apakah tangga ini memperbaiki hasil dibanding menunggu sinyal
  penuh. Strategi pendamping lama belum memuat tangga entry.
- **Paper record belum berjalan.** Belum ada jurnal paper yang
  mencatat tiap tahap (masuk, gagal, target, hasil) dalam jumlah
  cukup untuk menilai. `JURNAL-PAPER-TRADING.md` masih awal.
- **Rainbow belum dipasang.** Konteks pita Rainbow daily/weekly
  dilewati sejak v66 (keterangan ARAH penuh) dan belum ditambah
  di v67.
- **Alert aktif butuh plan berbayar.** Akun Basic alert aktif 0;
  kondisi alert di script ada, tetapi tidak bisa diaktifkan di plan
  ini. Jangan menjanjikan notifikasi.
- **Cabang yang belum muncul live.** `TUNGGU REM`/`TUNGGU GERBANG`
  sebagai label keputusan, tahap 2/3 dan 3/3, serta `BATAL` lewat
  batas belum terlihat di snapshot verifikasi karena kondisi live
  belum memicunya. Logikanya terpasang dan compile bersih, tetapi
  bukti visualnya belum ada.
- **Verdict visual owner atas v67 belum tercatat.** Snapshot 1D
  membuktikan tabel kanan ±28% dan candle bebas kiri-tengah,
  tetapi owner belum memberi verdict, dan sweep semua timeframe
  (5m/15m/30m/1h/4h/1D/1W) khusus v67 belum terbukti di dokumen
  ini. Keluhan lama dashboard kiri bawah tertutup candle dijawab
  v67 dengan tabel 2 kolom Kanan Atas.
- **Peringatan `STOP: 2 SL beruntun!`** masih tampil sebagai
  keterangan Risiko di 4h/1W walau cooldown arah terkait tidak
  aktif. Itu peringatan kill-switch lama, bukan gerbang yang
  dilanggar — tetapi bunyinya bisa membingungkan dan layak
  diperjelas di versi berikut.

## Ide berikutnya (belum dikerjakan, perlu persetujuan owner)

1. Backtest tangga entry di strategi pendamping: bandingkan masuk
   bertahap vs sinyal penuh saja, termasuk biaya dan slippage,
   per timeframe. Hasil apa adanya, termasuk bila lebih buruk.
2. Jurnal paper otomatis/manual per tahap: catat tahap, harga,
   gagal/target, umur, hasil R — minimal 30 kejadian sebelum
   menyimpulkan apa pun.
3. Konteks Rainbow daily/weekly satu baris bila dashboard
   diringkas; jangan menambah baris tanpa mengorbankan keterbacaan.
4. Perjelas bunyi kill-switch vs cooldown agar tidak bertentangan
   dengan keputusan `RENCANA`.
5. Uji cabang langka dengan bar replay: TUNGGU REM/GERBANG, tahap
   2/3–3/3, BATAL lewat batas, cross oversold WT.
6. ~~Kurangi tertutupnya dashboard oleh candle~~ — selesai di v67
   (tabel 2 kolom Kanan Atas). Berikutnya: verdict visual owner +
   sweep 7 timeframe v67.

## Aturan yang tidak boleh dilonggarkan diam-diam

- Paper-only; indikator bukan perintah order.
- Risiko maks 2% modal per sinyal penuh; tahap = sepertiga risiko.
- Satu vonis tegas; semua baris sinkron arah keputusan.
- Gerbang skor/ADX/cooldown/chop untuk sinyal penuh tetap.
- `calc_bars_count=1200`, satu instance, setting owner utuh.
