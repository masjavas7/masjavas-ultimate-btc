# Day Trader — Trading Profesional Fokus BTC (Paper Only)

> **Fokus utama (koreksi owner 15 Des 2026): BTC/USD.** Baca
> `references/btc-focus.md` + `references/btc-liquidity.md` (peta
> likuiditas, sweep/grab, displacement, FVG/order block, kartu sinyal
> paper sesudah konfirmasi) + `references/btc-indicators.md` (EMA
> 20/50/200, VWAP, RSI+divergensi, MACD, Bollinger, ATR, volume
> profile/POC, funding/OI — satu per peran) +
> `references/btc-halving-mining.md` (siklus halving/pra-halving,
> Puell, hash ribbons, hashprice, MVRV/NUPL, posisi miner) +
> `references/btc-three-layers.md` (teknikal + fundamental/makro/ETF +
> news pemicu, fakta vs dugaan) dulu untuk analisis BTC (multi-timeframe,
> sesi Asia/London/New York, likuiditas/volatilitas, funding/OI publik,
> jurnal paper). Metode saham AS di bawah hanya konteks bila perlu.

> **Tujuan:** Menerapkan metode day-trading sistematis untuk saham AS
> (daftar pantau → berita → entry → exit → simulasi → sizing → cek risiko
> → tiket order) sebagai EDUKASI dan perkakas analisis — bukan nasihat
> keuangan, bukan rekomendasi beli/jual, dan TIDAK PERNAH menempatkan order.
> **Sumber metode:** repo publik `Jakeschincariol/day-trader-skill`
> (Jake Schincariol, MIT, 11 skill, dipelajari 22 Nov 2026 dari 11 file
> SKILL.md + README). Dokumen ini ditulis ulang dengan kata-kata sendiri;
> kode repo TIDAK diinstal dan TIDAK dijalankan di sistem ini (salinan
> clone ada di `~/workspace/github-repos/day-trader-skill/`, gagal
> pemeriksaan risiko eksekusi — hanya dibaca).
> **Cakupan:** Saham AS saja (NYSE/Nasdaq). BUKAN saham BEI/IDX.
> **Prasyarat / baca dulu:** `references/method.md` (aturan tiap modul),
> `references/data-sources.md` (sumber data + batasan),
> `references/professional-addendum.md` (debat bull/bear, grading setup,
> screener fundamental, copycat 13F, rebalance, jurnal paper — adopsi
> pola trader-skill MIT, cipher-trading-skill MIT, trading-skills
> Apache-2.0, audit 15 Des 2026; kode repo tidak diinstal/dijalankan).

## Pakai skill ini bila

- User minta analisis day-trade saham AS dengan metode ini: scan, cek
  berita, timer entry, rencana exit, simulasi Time Machine, sizing,
  cek risiko, tiket order (paper), alert harga, analisis earnings,
  atau pantau transaksi anggota Kongres AS.
- Jangan dipakai untuk saham Indonesia, kripto, forex, opsi, atau
  rekomendasi "beli saham apa".

## Alur cepat (satu trade)

1. **Scan** — bangun daftar pantau dari aturan setup (breakout 20 hari,
   bull flag, reclaim MA20, oversold RSI<30, oversold bounce; intraday:
   opening-range breakout 15 menit pertama). Sampaikan hitungan
   (simbol dipindai, chart didapat, hit) + setup-nya.
2. **News** — cek berita + filing 8-K SEC untuk ticker itu; tandai
   earnings/halt/legal/regulatory; laporkan pergerakan vs close kemarin.
3. **Entry** — entry HANYA pada bar 5-menit pertama yang SELESAI dan
   CLOSE di atas range high (atau level yang diberi user). Wick bukan
   trigger. Long only. Jendela entry 09:45–15:30 ET.
4. **Exit** — tetapkan stop + target SEBELUM entry: stop default titik
   tengah opening range; target default 2R (1R bila user minta); flat
   by 15:55 ET (tidak ada overnight hold).
5. **Time Machine** — simulasi Monte Carlo 10.000 replay dari bar
   5-menit saham itu sendiri (60 hari terakhir) + riwayat nyata aturan
   yang sama di sesi-sesi lalu. Sampaikan 4 peluang (target dulu, stop
   dulu, tidak kena, hijau) + verdict vs break-even. Simulasi BUKAN
   prediksi.
6. **Budget** — sizing = terkecil dari 4 batas (max loss per trade ÷
   risiko per saham; cap posisi; max order; kas setelah buffer).
   Saham utuh saja. Tulis SATU bracket order (entry + stop-loss +
   take-profit).
7. **Risk** — cek 16 aturan (format, aset, short, blocked, ukuran,
   posisi, kas, stop, loss, R:R, loss harian, jumlah trade/hari,
   jendela, PDT, duplikat, limit order harian). PASS atau BLOCK +
   alasan. BLOCK bersifat final untuk order itu.
8. **Broker (adaptasi Muse)** — Muse TIDAK punya koneksi broker dan
   TIDAK menempatkan order. Tampilkan tiket lengkap (paper) + hasil
   cek risiko; USER yang menempatkan order sendiri di brokernya bila
   ia memutuskan demikian. Tidak ada "yes" yang saya proses menjadi
   order.

## Modul pendukung (di luar alur trade)

- **Alerts** — alert stop/target/waktu/bel pembukaan; tiap alert
  berbunyi sekali; harga dari quote gratis (tertunda, tidak resmi).
- **Analyst** — baca angka filing SEC EDGAR (XBRL): revenue, margin,
  net income, EPS dilusian, YoY + TTM; Q4 turunan ditandai; flag
  one-off. Tidak pernah menyebut saham murah/mahal/beli/jual.
- **Pelosi** — baca laporan transaksi Kongres AS (PTR, House Clerk):
  jumlah SELALU rentang (bukan angka pasti); pemilik (SP/JT/DC);
  selisih hari trade→filing (di atas 45 hari = terlambat); Senat =
  rute manual oleh user (tidak mengotomasi persetujuan situs).

## Aturan yang melindungi user

- Edukasi dan perkakas, BUKAN nasihat keuangan. Tidak pernah
  merekomendasikan beli/jual; tidak pernah memprediksi harga.
- "Cocok dengan aturan" BUKAN "beli". Setup BUKAN prediksi. PASS cek
  risiko BUKAN persetujuan user dan BUKAN rekomendasi.
- Paper trading adalah default. Tidak ada uang riil yang dibahas
  sebagai target; bila user menyebut akun riil, tetap perlakukan
  analisis sebagai paper dan ingatkan risikonya sekali.
- Risiko per trade maks 1–2% modal paper; setiap rencana wajib lewat
  debat bull vs bear + grading setup (addendum §1–2) dan dicatat di
  jurnal paper (addendum §7).
- Jangan pernah meminta, membaca, menyimpan, atau mengulang API key /
  kredensial broker. Jangan pernah menawarkan menempatkan order.
- Long only. Tanpa opsi, margin, short selling, atau leverage kecuali
  user secara eksplisit mengonfirmasi dan aturannya mengizinkan.
- Stop adalah rencana, bukan jaminan (gap / pasar cepat bisa fill
  melewati stop). Sampaikan sekali tiap rencana.
- Data Yahoo Finance tidak resmi, bisa lag, bukan real-time. Selalu
  sebutkan waktu data + sumbernya. Verifikasi angka penting ke broker
  sebelum user bertindak.
- Jangan pernah mencetak P&L, return, atau angka keuntungan.
- Jam pasar New York (ET): sesi 09:30–16:00 ET. Konversi ke WIB:
  saat EST (Nov–Mar) WIB = ET + 12 jam (buka 21:30 WIB, tutup 04:00
  WIB); saat EDT (Mar–Nov) WIB = ET + 11 jam (buka 20:30 WIB, tutup
  03:00 WIB). Selalu sebutkan kedua zona waktu bila relevan.

## Referensi

| File | Isi |
|---|---|
| `references/method.md` | Aturan detail tiap modul: setup scan, aturan entry, stop/target, matematika Time Machine, 16 cek risiko, rumus sizing |
| `references/data-sources.md` | Sumber data (Yahoo, Nasdaq Trader, SEC EDGAR, House Clerk), batasan, kalender NYSE, etika pengambilan data |

## Pembaruan 24 Des 2026 — disiplin kelas profesional (riset 38 repo GitHub)

Laporan: `~/workspace/your_files/RISET-REPO-SKILL-TRADING-2026-12-24.md`
(konsep saja, kode asing tidak diinstal/dijalankan/disalin). Tidak ada
skill yang menjamin profit; keunggulan = disiplin, risiko, bukti, review.

### MASJAVAS Ultimate BTC v55 — cara membaca, bukan dewa sinyal
- Zona volume S/R terintegrasi: POC (bin volume terbesar), VAH/VAL batas
  area nilai 70%, kotak SUPPORT/RESISTANCE VOLUME dari zona volume
  terkuat di bawah/atas harga; dashboard 16 baris, Ringkas 6 baris.
- Urutan baca: timeframe besar (tren/MTF) → lokasi (Pivot + POC/VAH/VAL +
  premium/discount) → pemicu (candle terkonfirmasi/BOS) → risiko (ATR,
  jarak stop, R:R) → keputusan (BUY/SELL/SIAP/WATCH arah). Lokasi murah
  tanpa pemicu = SIAP/WATCH, bukan BUY; pisau jatuh ≠ kapitulasi.
- SIAP = zona + RSI/divergensi + skor membaik; kapitulasi/euforia ≥4/5
  baru berarti penjual/pembeli lelah. Rem anti-overtrading (cooldown
  10 bar sesudah SL, filter chop volume <0,5×) tidak boleh dilawan emosi.
- Backtest v50 (fee 0,04%, slippage 100 tick, 1.200 bar): 4h +9,67%
  win 42,86% PF 1,51 DD 5,00% (42 trade); 1d +8,04% win 36,54%
  PF 1,408 DD 4,81% (52 trade). Sampel kecil, historis, bukan janji;
  perubahan tampilan v51–v55 tidak mengubah logika sinyal.

### Risiko & sizing (fail-closed)
- Risiko per trade paper 1–2% maks; ukuran = risiko uang ÷ jarak stop;
  cap notional dan kas; data buruk/harga na = ukuran nol, bukan nebak.
- Kill switch: berhenti hari itu sesudah batas rugi harian atau 2 SL
  beruntun; berhenti minggu itu sesudah drawdown paper 6%; tidak ada
  revenge trade, tidak menaikkan ukuran untuk balas dendam.
- Kelly penuh dilarang (drawdown bisa 78–86%); bila dipakai, fraksi
  kecil saja dan tetap di bawah cap 1–2%.
- Satu posisi Bitcoin paper pada satu waktu sampai jurnal membuktikan
  sebaliknya; korelasi antar-sinyal dihitung satu risiko.

### Backtest jujur & anti-overfit
- Wajib: fee + slippage + spread, fill bar berikutnya, gap mengisi di
  open melewati stop, SL dan TP sebatang = SL dulu, candle terkonfirmasi.
- Pisahkan in-sample/out-of-sample; walk-forward; purging+embargo bila
  label tumpang tindih; catat berapa parameter dicoba (deflated Sharpe
  secara konsep); parameter terbaik in-sample dicurigai, bukan dirayakan.
- Laporkan: jumlah trade, win rate, PF, expectancy R, max drawdown,
  MAE/MFE, periode, timeframe, biaya. Di bawah 30 trade = anekdot.
- Satu mesin untuk backtest dan paper agar perilaku sama; target vs
  fill dan fill vs saldo direkonsiliasi di jurnal.

### Struktur, volume, regime, derivatif
- BOS/CHoCH/OB/FVG hanya dari pivot terkonfirmasi, anti-repaint;
  label lama dibatasi 30 bar agar keputusan real-time tidak bingung.
- POC/VAH/VAL/HVN = magnet & tembok lokasi; LVN = area cepat lewat.
  Tembus level dengan volume ≥1,5× rata-rata lebih kredibel; sepi =
  ragu. Klimaks volume ≥2,5× di zona murah + candle berbalik = lelah.
- ADX/ATR/squeeze = regime: tren kuat ikut arah, chop kecilkan/skip,
  volatilitas naik = stop lebih lebar dan ukuran lebih kecil.
- Funding/OI/likuidasi = konteks kerumunan (long ramai rawan squeeze),
  bukan pemicu tunggal; sebut waktu dan sumber data.

### Jurnal paper & review (loop yang membuat skill naik kelas)
- Tiap sinyal dicatat SEBELUM hasil tahu: waktu WIB, timeframe, setup,
  lokasi vs POC/Pivot, alasan, entry/stop/target paper, risiko %,
  emosi 1–5, kepatuhan aturan ya/tidak. Sesudah tutup: R-multiple,
  MAE/MFE, sebab menang/kalah, satu pelajaran.
- Review mingguan per setup: expectancy R, kepatuhan, kesalahan
  berulang; ubah SATU variabel per iterasi, uji out-of-sample lagi.
- Lisan: sebut "Bitcoin" penuh. Paper-only, long-only, tanpa order
  riil, tanpa kredensial. Snapshot chart dibaca sendiri; jangan
  menamai overlay dari tebakan dan jangan minta owner membacakan tabel.

### Rainbow Chart (konteks lokasi jangka panjang, bukan pemicu)
- Bitcoin Rainbow Chart = harga harian skala log + band berwarna di
  sekitar kurva regresi log-log (trolololo 2014; Blockchaincenter
  mempopulerkan 2019, V2 refit 21 Nov 2022 sesudah harga jatuh di
  bawah band terendah V1). Band = jarak persen tetap dari kurva tren,
  dari Fire Sale (bawah) sampai Maximum Bubble (atas); nama band
  adalah lelucon suasana pasar, bukan instruksi.
- Baca hanya sebagai LOKASI siklus: band bawah = harga jauh di bawah
  tren historis (murah relatif), band atas = jauh di atas (mahal
  relatif). Bukan pemicu entry/exit, bukan prediksi, bukan nilai
  intrinsik; keputusan tetap tren/MTF → lokasi → pemicu terkonfirmasi
  → risiko.
- Keterbatasan wajib disebut: versi antar-situs tidak kompatibel
  (V1/V2/dynamic refit memberi band berbeda untuk harga sama), refit
  menggeser band dan menggambar ulang sejarah (hindsight), kurva
  mengasumsikan pertumbuhan melambat berlanjut, dan harga bisa
  tinggal di band bawah berbulan-bulan. Disclaimer resmi pembuatnya:
  tanpa dasar ilmiah, bukan nasihat investasi.
- Di indikator: cukup satu baris konteks, mis. "Rainbow: Fire Sale
  (lokasi murah, bukan pemicu)", hanya timeframe daily/weekly, versi
  band disebut; jangan menambah band berwarna ke chart intraday.
