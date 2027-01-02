# MASJAVAS Ultimate BTC

**Indikator keputusan Bitcoin all-in-one untuk TradingView** — satu vonis
tegas, tangga entry bertenggat, dan risiko terhitung dalam satu script
Pine. Dibangun *paper-first*: alat bantu keputusan dan belajar, bukan
order otomatis dan bukan jaminan profit.

![Versi indikator](https://img.shields.io/badge/indikator-v71-blue)
![Skill](https://img.shields.io/badge/skill_day--trader-v2.0-green)
![Pine](https://img.shields.io/badge/Pine-v6-purple)
![Lisensi](https://img.shields.io/badge/lisensi-MIT-lightgrey)

> Riwayat lengkap tiap versi ada di [CHANGELOG.md](CHANGELOG.md).
> README ini hanya menggambarkan keadaan versi kini (v71 + skill v2.0).
> v71 menambah chart pattern konteks (double bottom + inverse H&S +
> cermin atas, 1h/4h/1D) di baris Pola/Linear; pola membentuk tidak
> mengubah aksi/checklist, jurnal di `pattern-journal.md`.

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
4. Setting bawaan v70: tabel **Lengkap**, posisi **Kanan Atas**, ukuran
   **Kecil**; panel volume **Kiri Bawah**, ukuran **Kecil**; preset
   **Bersih**, Pivot **Otomatis**.
5. Verifikasi lewat snapshot TradingView dan baca sendiri: dashboard
   terbaca, tidak ada error, kartu AKSI + NARASI + CHECKLIST masuk akal.
6. Sweep timeframe **5m/15m/30m/1h/4h/1D/1W**; kembalikan chart ke
   timeframe semula dan simpan layout.

Catatan akun Basic: 1 slot script tersimpan (script lama bisa
tergantikan), maks 2 indikator di chart, dan **alert aktif 0** — alert
di script bersifat penanda paper, jangan dijanjikan terkirim. Script
menghitung 1.200 bar terakhir agar ringan di semua timeframe.

## Cara membaca (v70)

Tabel **2 kolom vertikal sempit di kanan** (nama | nilai), 16 baris di
mode Lengkap, 6 baris inti di mode Ringkas, bisa disembunyikan. Panel
volume melayang kiri bawah. Baca berurutan — keputusan dulu, data
belakangan:

1. **AKSI (kartu lampu, skala harian)** — menjawab 3 detik harus
   ngapain. Mode *Belum pegang*: 🔴 `JANGAN ENTRY — TUNGGU`,
   🟡 `SIAP — syarat hampir lengkap`, 🟢 `BUY 1/3 SEKARANG` +
   entry/stop/target. Mode *Sudah pegang* (setting grup 8):
   🟡 `TAHAN`, 🟢 `TAMBAH 1/3`, 🔴 `KELUAR`. Aksi diturunkan
   deterministik hanya dari TF penentu **1h/4h/1D** candle tutup
   (Donchian20), sama di semua timeframe chart; long-only, jadi
   SELL resmi dibaca JANGAN ENTRY, bukan short.
2. **NARASI 3 kalimat** — (a) kondisi 1h/4h/1D + 1W konteks,
   (b) kenapa ukuran/aksi itu, (c) tunggu apa + jam tutup penentu
   berikutnya + hitung mundur + level batal.
3. **CHECKLIST x/5** — tembus naik tertutup 1h/4h, bertahan di atas
   level tembus, volume tutup 1h ≥1,00×, 4h/1D tidak breakdown,
   momentum 1h. Hijau butuh tembus/reclaim + retest bertahan terbukti +
   ≥4/5; kuning ≥3/5 atau tembus/reclaim belum retest
   (SIAP — MENUNGGU RETEST); merah selain itu. Sudah pegang:
   KELUAR = breakdown tertutup 1h **dan** 4h.
4. **KALAU-MAKA** — 3 baris: tutup di atas X → aksi; ditolak →
   aksi; tutup di bawah Y → batal.
5. **Keputusan resmi** — vonis TF chart (BUY/SELL/SIAP/WATCH/
   tangga 1/3–3/3 + batas candle) + skor resmi vs berjalan.
   Skor 0–100 adalah konfluensi, **bukan probabilitas** naik.
6. **Status dua lapis (v68)** — BERJALAN per tick (peringatan dini,
   bukan konfirmasi) vs RESMI candle tutup SAH/LEMAH/DITOLAK/
   GAGAL/BELUM; strip MTF 5m–1W konteks berjalan; label kecil
   `TEMBUS BERJALAN` pengganti alert (Basic alert aktif 0).
7. **Risiko + Volume + Kapitulasi** — rencana tahap sinkron
   keputusan, qty/risiko uang; volume berjalan pro-rata + tutup
   lalu (gerbang resmi ≥1,0×); kapitulasi/euforia x/5 berarti
   pada ≥4/5 di zona SIAP.
8. **Siklus/Wave + Fundamental (v69, konteks saja)** — jam
   halving/puncak/drawdown/MA200W/fase + Wave Elliott ter audit
   (label jujur C turun — leg akhir?); fundamental manual
   bertanggal grup 13 (ETF/Strategy/miner/realized/kuantum),
   bukan live, peringatan basi >14 hari, garis toggle default OFF.

Aturan keputusan lengkapnya ada di skill:
[`decision-protocol.md`](skills/day-trader/references/decision-protocol.md)
dan [`indicator-v70.md`](skills/day-trader/references/indicator-v70.md).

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
| `MASJAVAS-ULTIMATE-BTC.pine` | Indikator utama v70 |
| `MASJAVAS-ULTIMATE-BTC-STRATEGY.pine` | Strategi pendamping backtest |
| `skills/day-trader/` | Skill trading v2.0 + referensi + perkakas + tes |
| `CHANGELOG.md` | Riwayat versi v50–v70 + skill v2.0 |
| `SARAN-PERBAIKAN.md` | Roadmap: temuan, yang belum terbukti, ide berikut |
| `JURNAL-PAPER-TRADING.md` | Jurnal paper |

## Batasan & disclaimer

Alat edukasi dan bantu keputusan paper. Bukan nasihat keuangan, bukan
sinyal beli/jual, bukan prediksi harga. Stop adalah rencana, bukan
jaminan fill. Verdict visual pemilik atas v70 dan paper record jangka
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
