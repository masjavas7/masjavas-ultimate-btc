# MASJAVAS Ultimate BTC

**Indikator keputusan Bitcoin all-in-one untuk TradingView** — satu vonis
tegas, tangga entry bertenggat, dan risiko terhitung dalam satu script
Pine. Dibangun *paper-first*: alat bantu keputusan dan belajar, bukan
order otomatis dan bukan jaminan profit.

![Versi indikator](https://img.shields.io/badge/indikator-v69-blue)
![Skill](https://img.shields.io/badge/skill_day--trader-v2.0-green)
![Pine](https://img.shields.io/badge/Pine-v6-purple)
![Lisensi](https://img.shields.io/badge/lisensi-MIT-lightgrey)

> Riwayat lengkap tiap versi ada di [CHANGELOG.md](CHANGELOG.md).
> README ini hanya menggambarkan keadaan versi kini (v69 + skill v2.0).

## Urutan wajib untuk agent

Jangan membalik urutan ini — indikator tanpa skill-nya mudah disalahbaca
sebagai perintah order.

1. `git clone https://github.com/masjavas7/masjavas-ultimate-btc.git`
2. Baca [`skills/day-trader/SKILL.md`](skills/day-trader/SKILL.md) **dulu**
   — aturan mainnya: paper-only, long-only, risiko maks 1–2% per rencana,
   keputusan hanya dari candle tertutup.
3. Baca README ini sampai selesai.
4. Baru pasang script ke TradingView (langkah persis di bawah).

## Cara pasang

1. Buka chart TradingView yang sudah login (mis. `BINANCE:BTCUSDT`) di
   browser/profil yang memang dipakai. Jangan membuka profil lain.
2. Buka **Pine Editor**, hapus isi editor, tempel **seluruh** isi
   [`MASJAVAS-ULTIMATE-BTC.pine`](MASJAVAS-ULTIMATE-BTC.pine) apa adanya.
   Jangan memotong atau mengubah logika saat memasang.
3. Klik **Save**, beri nama persis `MASJAVAS ULTIMATE BTC`, lalu
   **Add to chart**. Pastikan tepat **1 instance** di chart; hapus
   duplikat lama dulu bila batas indikator plan menolak.
4. Setting bawaan v69: tabel **Lengkap**, posisi **Kanan Atas**, ukuran
   **Kecil**; panel volume **Kiri Bawah**, ukuran **Kecil**; preset
   **Bersih**, Pivot **Otomatis**.
5. Verifikasi lewat snapshot TradingView dan baca sendiri: dashboard
   terbaca, tidak ada error, baris KEPUTUSAN/ARAH/Risiko masuk akal.
6. Sweep timeframe **5m/15m/30m/1h/4h/1D/1W**; kembalikan chart ke
   timeframe semula dan simpan layout.

Catatan akun Basic: 1 slot script tersimpan (script lama bisa
tergantikan), maks 2 indikator di chart, dan **alert aktif 0** — alert
di script bersifat penanda paper, jangan dijanjikan terkirim. Script
menghitung 1.200 bar terakhir agar ringan di semua timeframe.

## Cara membaca (v69)

Tabel **2 kolom vertikal sempit di kanan** (nama | nilai), 16 baris di
mode Lengkap, 6 baris inti di mode Ringkas, bisa disembunyikan. Panel
volume melayang kiri bawah. Baca berurutan:

1. **KEPUTUSAN** — vonis satu baris: `BUY/SELL` terkonfirmasi,
   `SIAP BUY/SELL` zona siap bertahap, `WATCH NAIK/TURUN` pantau/jangan
   kejar, `TUNGGU RETEST` sesudah tembus. Selalu disertai tangga
   1/3–3/3 dan batas candle — menunggu adalah keputusan bertenggat.
2. **Arah / Lokasi / Pemicu / Penghambat** — empat hal terpisah. Skor
   0–100 adalah ringkasan konfluensi, **bukan probabilitas** naik.
3. **Status (dua lapis, v68)** — lapis **BERJALAN** bergerak per
   tick: `↓ TEMBUS BERJALAN S1 48.659 (-0,24%) • resmi BELUM`
   (atau jarak % ke level terdekat bila belum tembus), dan lapis
   **RESMI** candle tutup: `SAH` (close menembus + volume ≥1,0×),
   `LEMAH` (close menembus, volume sepi — retest tidak
   menaikkannya jadi sah), `DITOLAK`, `GAGAL`, atau `BELUM`.
   Baris KEPUTUSAN diberi awalan `⚡BERJALAN` bila tembus berjalan
   belum/berlawanan vonis resmi. Tembus berjalan adalah peringatan
   dini, **bukan** konfirmasi; keputusan resmi tidak berubah oleh
   tick (anti-repaint).
4. **Risiko** — sinkron keputusan: rencana tahap, batal di mana, target
   tembok berikut, qty, dan risiko uang dari modal/risiko% yang diatur.
5. **Volume** — rasio **berjalan pro-rata waktu** candle (awal
   candle tidak lagi tampil 0,01× menyesatkan) + mentah + tutup
   lalu; gerbang resmi tetap volume candle tutup ≥1,0×. Rasio vs
   rata-rata 20/50: <0,5× chop, ≥1,0× tembus kredibel, ≥1,5×
   kuat, klimaks ≥2,5×. **Kapitulasi/Euforia x/5**
   baru berarti lelah pada ≥4/5 di zona SIAP.
6. **Strip multi-timeframe + skor dua lapis (v68)** — baris
   Tren/MTF memuat status berjalan 5m/15m/30m/1h/4h/1D/1W
   sekaligus (arah candle berjalan + tembus Donchian20 per TF, konteks bukan
   vonis resmi TF itu); baris Kekuatan menulis `Skor resmi X •
   berjalan Y`; label kecil `TEMBUS BERJALAN` muncul di candle
   berjalan sebagai pengganti alert (akun Basic alert aktif 0).
7. **Tren Linear** — regresi linear berlabel arah dan kemiringan %/bar;
   konteks arah, bukan pemicu entry sendiri. Label sesi hanya nama
   (Asia/London/New York), tanda masa lalu dibatasi 30 bar.

Aturan keputusan lengkapnya ada di skill:
[`decision-protocol.md`](skills/day-trader/references/decision-protocol.md)
7. **Siklus + Fundamental (v69, konteks saja)** — baris Siklus
   otomatis: hari sejak halving 20 Apr 2024 + sejak puncak ATH,
   drawdown dari ATH, jarak ke MA200 mingguan (nilai MA manual bertanggal, jarak live), fase peta waktu
   (mis. AKHIR BEAR/ZONA DASAR — bukan vonis). Baris Fundamental
   dari input manual bertanggal (grup 13: ETF/Strategy/miner/
   realized/status kuantum) karena data
   luar itu tidak ada di Pine — bukan live, peringatan basi
   >14 hari; garis levelnya toggle default OFF. Lapisan ini
   konteks/penghambat, tidak mengubah skor/gerbang/keputusan.
dan [`indicator-v69.md`](skills/day-trader/references/indicator-v69.md).

## Fitur

- **Tren & struktur:** EMA 20/50/200, SuperTrend, regresi linear,
  BOS/CHoCH anti-repaint, order block, fair value gap, likuiditas,
  premium/discount, matriks multi-timeframe dari bar HTF tertutup.
- **Level:** Pivot periode berjalan mengikuti timeframe, PDH/PDL/
  PWH/PWL, Asia/London/NY High-Low, smart merging label berdekatan
  (≤0,25 ATR), zona support/resistance berbasis volume (POC/VAH/VAL).
- **Momentum & volatilitas:** RSI + divergensi, MACD, WaveTrend,
  ADX/regime, ATR untuk stop dan sizing, pita VWAP ±1 SD.
- **Keputusan & risiko:** skor ternormalisasi, tangga entry bertahap,
  label entry/stop/target, ukuran posisi dari modal dan risiko%,
  peringatan kill-switch sesudah 2 stop-loss beruntun.
- **Anti-overtrading:** dedup sinyal, cooldown 10 bar sesudah stop-loss,
  filter chop volume <0,5× — alasannya tampil terbaca di dashboard.

## Backtest (jujur, dengan batasnya)

Strategi pendamping [`MASJAVAS-ULTIMATE-BTC-STRATEGY.pine`](MASJAVAS-ULTIMATE-BTC-STRATEGY.pine)
di Strategy Tester, BINANCE:BTCUSDT, 1.200 bar, fee 0,04% + slippage
100 tick, modal 10.000 USDT, risiko 1% (23 Des 2026):

| Metrik | 4 jam | 1 hari |
|---|---|---|
| Net profit | +9,67% | +8,04% |
| Win rate | 42,86% (18/42) | 36,54% (19/52) |
| Profit factor | 1,51 | 1,408 |
| Max drawdown | 5,00% | 4,81% |

Batasnya wajib dibaca: sampel kecil (42/52 trade), satu simbol, logika
sebelum tangga entry v66/v67, dan hasil masa lalu tidak menjamin masa
depan. Standar validasi yang dipakai ada di
[`validation-backtest.md`](skills/day-trader/references/validation-backtest.md).

## Skill & perkakas

[`skills/day-trader/`](skills/day-trader/) adalah skill trading v2.0
yang menjadi dasar aturan indikator: protokol keputusan, risiko &
sizing, validasi anti-overfit, jurnal & review, plus perkakas teruji.

```bash
python3 skills/day-trader/scripts/risk_calc.py \
  --modal 10000 --risiko-pct 1 --entry 50000 --stop 49000 --target 52000
python3 -m unittest discover -s skills/day-trader/tests -v
```

## File repo

| File | Isi |
|---|---|
| `MASJAVAS-ULTIMATE-BTC.pine` | Indikator utama v69 |
| `MASJAVAS-ULTIMATE-BTC-STRATEGY.pine` | Strategi pendamping backtest |
| `skills/day-trader/` | Skill trading v2.0 + referensi + perkakas + tes |
| `CHANGELOG.md` | Riwayat versi v50–v69 + skill v2.0 |
| `SARAN-PERBAIKAN.md` | Roadmap: temuan, yang belum terbukti, ide berikut |
| `JURNAL-PAPER-TRADING.md` | Jurnal paper |

## Batasan & disclaimer

Alat edukasi dan bantu keputusan paper. Bukan nasihat keuangan, bukan
sinyal beli/jual, bukan prediksi harga. Stop adalah rencana, bukan
jaminan fill. Verdict visual pemilik atas v69 dan paper record jangka
panjang belum terbukti — keduanya dicatat terbuka di
[`SARAN-PERBAIKAN.md`](SARAN-PERBAIKAN.md).

## Lisensi & atribusi

Kode repo ini ditulis sendiri, dirilis dengan lisensi [MIT](LICENSE).
Konsep umum dipelajari dari repo publik (awesome-pinescript,
everget/tradingview-pinescript-indicators, pinecoders/pine-utils,
Ahmed-GoCode/Quant-Edge-Indicators, SMC-Marking,
anchored-session-vwap, free-pine-script-indicators,
VwapSupertrend-mtf-indicator, tradingview-key-levels-indicator,
pynecore) — **tidak ada kode asing yang disalin**; lisensi masing-masing
tetap milik pemiliknya.
