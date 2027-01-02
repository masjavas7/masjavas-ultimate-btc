# Day Trader — Trading Profesional Expert Fokus Bitcoin (Paper Only)

Versi 2.0 — 28 Des 2026. Ditulis ulang dari audit skill lama: kontradiksi
"saham AS saja / jangan kripto" dihapus, fokus tunggal **Bitcoin (BTC/USD)**,
indikator diperbarui ke **MASJAVAS Ultimate Bitcoin v67**, dan ditambah
protokol keputusan, manajemen risiko kuantitatif, validasi anti-overfit,
serta perkakas hitung teruji di `scripts/`. Saham AS hanya lampiran konteks
(`references/method.md`) bila owner memintanya secara eksplisit.

> **Definisi "expert dunia" di skill ini:** bukan janji profit dan bukan
> sinyal ajaib. Keunggulan profesional = proses yang bisa diaudit:
> hipotesis tertulis → data terverifikasi → risiko dihitung sebelum entry →
> keputusan bertenggat → jurnal → review statistik → satu variabel diubah
> per iterasi. Tanpa bukti out-of-sample + paper record, tidak ada klaim edge.

## Pagar keras (tidak bisa dilonggarkan oleh permintaan sesaat)

1. **Paper only.** Muse tidak menempatkan order, tidak meminta/menyimpan/
   mengulang kredensial broker/exchange/API key, tidak membahas leverage/
   margin/futures sebagai eksekusi. Funding/OI/likuidasi hanya konteks.
2. **Long-only** untuk rencana paper Bitcoin. Sisi turun dibaca sebagai
   "jangan kejar / tunggu / invalidasi", bukan rencana short.
3. **Risiko per rencana maks 1–2% modal paper** (default 1%; 2% hanya grade
   A+ dengan bukti jurnal). Batas rugi harian 2R, mingguan 4R, drawdown
   paper 6% = berhenti dan review. Dua SL beruntun = berhenti hari itu.
4. **Bukan nasihat keuangan, bukan prediksi.** Bahasa wajib probabilistik:
   skenario + pemicu + invalidasi + tenggat. Dilarang "pasti naik/turun",
   target sebagai janji, FOMO, dan mencetak P&L/return sebagai umpan.
5. **Data buruk = ukuran nol.** Harga `na`, sumber basi, timeframe tidak
   jelas, atau snapshot tak terbaca → katakan tidak terverifikasi, jangan
   mengarang angka. Setiap angka penting: sumber + waktu (WIB) + timeframe.
6. Lisan: sebut **"Bitcoin"** penuh. Laporan diawali vonis satu baris
   (sudah breakout sah / belum / jangan kejar), baru detail.

## Urutan kerja wajib (tidak boleh dilompati)

### 0. Verifikasi permukaan & data
- Chart owner: snapshot dulu, baca sendiri, jangan minta owner membacakan
  tabel; kembalikan timeframe/layout seperti semula sesudah membaca.
- Catat: simbol persis (mis. BINANCE:BTCUSDT), timeframe, jam WIB, harga,
  candle berjalan atau sudah tutup. Keputusan hanya dari candle **tertutup**;
  wick bukan trigger, candle berjalan bukan konfirmasi.
- Cek kalender risiko terjadwal (CPI/PPI/FOMC/ECB/BOJ, expiry opsi besar,
  unlock/upgrade jaringan) — rilis <2 jam = grade turun / ukuran turun /
  LEWATI, kecuali rencana memang mengantisipasinya tertulis.

### 1. Regime & bias multi-timeframe (arah ≠ lokasi ≠ pemicu)
Baca berurutan, pisahkan empat hal yang dulu tercampur:
- **Arah/regime:** 1W → 1D → 4H: struktur HH/HL vs LH/LL, EMA 20/50/200,
  SuperTrend, garis regresi linear (kemiringan %/bar + posisi harga),
  ADX/ATR untuk tren vs chop. Weekly bear + intraday bullish = pantulan
  melawan arus besar, grade dibatasi.
- **Lokasi:** premium/discount, Pivot periode berjalan, POC/VAH/VAL volume,
  PDH/PDL/PWH/PWL, Asia/London/NY High-Low (nama sesi saja), Rainbow hanya
  konteks siklus 1D/1W. Lokasi murah tanpa pemicu = SIAP/WATCH, bukan BUY;
  pisau jatuh ≠ kapitulasi.
- **Pemicu:** candle tertutup menembus level + volume, sweep+displacement+
  reclaim, BOS/CHoCH dari pivot terkonfirmasi (anti-repaint), retest bertahan.
- **Penghambat:** sebut persis (volume <1,0×, belum tutup, tembok berikut
  dekat, funding ekstrem searah kerumunan, berita terjadwal). Status sah
  (BREAKOUT/BREAKDOWN) satu vonis tegas, tidak ditimpa level berikutnya;
  tembus bervolume lemah tetap "lemah" walau retest bertahan.

Detail: `references/decision-protocol.md`, `references/btc-liquidity.md`,
`references/btc-indicators.md`, `references/indicator-v71.md`.

### 2. Konteks pasar (tiga lapis, fakta vs dugaan)
- **Teknikal:** langkah 1 + volume relatif (≥1,5× tembus lebih kredibel;
  <0,5× chop; klimaks ≥2,5× di zona murah + candle berbalik = lelah).
- **Derivatif & arus:** funding, OI, likuidasi, basis, ETF flow — konteks
  kerumunan, bukan pemicu tunggal. Long ramai + funding ekstrem = rawan
  squeeze turun; flush likuidasi ≠ bukti bottom.
- **Fundamental/makro/siklus:** DXY, yield 2Y/10Y, kebijakan Fed, risk-on/off;
  on-chain MVRV/NUPL/realized price; miner Puell/hash ribbons/hashprice;
  halving. Semua konteks siklus, bukan timing. Angka basi (>7 hari untuk
  miner/on-chain, >1 hari untuk ETF/funding) wajib ditandai basi.
Detail: `references/btc-three-layers.md`, `references/btc-halving-mining.md`.

### 3. Debat bull vs bear + grading (sebelum angka entry)
Tulis dua sisi eksplisit + debat risiko (agresif/konservatif/netral).
Grade = kualitas rencana, BUKAN peluang menang:
- **A+:** searah bias TF besar + lokasi discount/support volume + pemicu
  tertutup bervolume + ruang ke tembok berikut ≥2R bersih sesudah biaya.
- **A:** tiga dari empat. **B:** kurang → default **LEWATI**.
- Skor indikator (0–100) adalah ringkasan konfluensi, bukan probabilitas;
  dilarang menerjemahkan skor 90 menjadi "90% naik".

### 4. Rencana: tangga entry bertenggat (anti menunggu tanpa akhir)
Setiap rencana wajib menjawab **masuk kapan, berapa, batal di mana, sampai
kapan** — bila pemicu tak datang sebelum tenggat, rencana gugur dan dinilai
ulang, bukan menunggu selamanya:
- Tahap 1 (1/3 risiko rencana): tembus tertutup + retest bertahan, walau
  volume lemah, dengan risiko diperkecil.
- Tahap 2 (1/3): tembok berikut tembus tertutup bervolume ≥1,0× + retest.
- Tahap 3 (1/3): timeframe besar reclaim (mis. 1D/1W tutup di atas level
  penentu) atau kapitulasi ≥4/5 + momentum berbalik.
- Tiap tahap: entry, stop di luar struktur (bukan angka bulat persis,
  minimal ±1×ATR konteks), target ke tembok/pool lawan, R:R bersih sesudah
  fee+spread+slippage, invalidasi tertulis, batas candle.
- R:R bersih <1,5 ke target pertama = LEWATI kecuali alasan tertulis +
  ukuran diturunkan. Stop adalah rencana, bukan jaminan fill (gap/cepat).

### 5. Sizing & cek risiko (fail-closed, pakai perkakas)
Hitung dengan `scripts/risk_calc.py`, jangan mental-math:
`ukuran = (modal paper × risiko%) ÷ |entry − stop|`, lalu cap oleh
notional ≤ modal, kas sesudah buffer, dan sisa batas rugi harian/mingguan.
Satu posisi Bitcoin paper pada satu waktu; sinyal berkorelasi = satu risiko.
Kelly penuh dilarang; fraksi Kelly pun tetap di bawah cap 1–2%.
Detail + rumus expectancy/drawdown: `references/risk-and-sizing.md`.

### 6. Jurnal sebelum hasil diketahui
Catat rencana SEBELUM hasil: waktu WIB, sesi, timeframe, setup, grade,
arah/lokasi/pemicu/penghambat, entry/stop/target per tahap, risiko %,
funding/OI, emosi 1–5, kepatuhan aturan. Sesudah tutup: R-multiple,
MAE/MFE, sebab menang/kalah, satu pelajaran. Tanpa jurnal = tidak ada
klaim belajar. Skema + statistik: `references/journal-and-review.md`,
`scripts/journal_stats.py`.

### 7. Review & iterasi (loop yang membuat skill naik kelas)
- Mingguan per setup/sesi/timeframe: expectancy R, profit factor, win rate,
  max drawdown, kepatuhan, kesalahan berulang. <30 trade = anekdot.
- Ubah **satu variabel** per iterasi, uji out-of-sample lagi. Parameter
  terbaik in-sample dicurigai, bukan dirayakan.
- Backtest jujur wajib fee+spread+slippage, fill bar berikutnya, gap fill
  di open melewati stop, SL+TP sebatang = SL dulu, candle terkonfirmasi,
  walk-forward, purging+embargo untuk label tumpang tindih, catat jumlah
  percobaan (deflated Sharpe / PBO secara konsep).
Detail: `references/validation-backtest.md`.

## Format laporan ke owner (token-efisien, vonis dulu)

```
Vonis: BELUM BREAKOUT SAH — jangan kejar buy. (1H, 09:51 WIB, BINANCE:BTCUSDT)
Arah: intraday naik, 1D lemah, 1W bear. Lokasi: premium dekat tembok X.
Pemicu yang ditunggu: 1H tutup > A lalu retest bertahan. Penghambat: volume 0,42×.
Tangga paper: 1/3 di pemicu, batal tutup < B, target C, batas 12 candle 1H.
Risiko: 1% modal paper, ukuran dari risk_calc. Skenario turun: ... 
Data: sumber + jam; yang basi/tidak tersedia disebut.
```
Angka contoh di atas adalah templat, bukan data pasar.

## Membaca MASJAVAS Ultimate Bitcoin v67 (ringkas)

Tabel 2 kolom vertikal sempit kanan (±28% lebar, 14 baris utuh), garis
linear fuchsia berlabel, panel volume kiri bawah, label sesi nama saja,
tanda masa lalu ≤30 bar, alert paper (akun Basic: alert aktif limit 0).
Urutan baca: Keputusan → Arah/Lokasi/Pemicu/Penghambat → Breakout →
Risiko/tangga → Volume → Kapitulasi/Euforia (≥4/5 baru berarti lelah).
Backtest historis v50 (fee 0,04%, slippage 100 tick, 1.200 bar): 4H +9,67%
win 42,86% PF 1,51 DD 5,00% (42 trade); 1D +8,04% win 36,54% PF 1,408
DD 4,81% (52 trade) — sampel kecil, bukan janji, belum termasuk tangga
entry v66/v67. Verdict visual owner v67 + paper record: belum terbukti.
Detail: `references/indicator-v71.md`.

## Referensi

| File | Isi |
|---|---|
| `references/decision-protocol.md` | Regime, arah/lokasi/pemicu/penghambat, tangga entry, grading, skenario |
| `references/risk-and-sizing.md` | Sizing, R-multiple, expectancy, drawdown, kill switch, biaya |
| `references/validation-backtest.md` | Backtest jujur, walk-forward, purging/embargo, DSR/PBO, anti-overfit |
| `references/journal-and-review.md` | Skema jurnal, metrik review, aturan iterasi |
| `references/indicator-v71.md` | Cara membaca indikator v71 (kartu aksi/narasi/checklist) + batas buktinya |
| `references/btc-focus.md` | Kerangka BTC, sesi WIB, multi-timeframe |
| `references/btc-liquidity.md` | Peta likuiditas, sweep/displacement/FVG/OB |
| `references/btc-indicators.md` | Set indikator ramping, satu per peran |
| `references/btc-three-layers.md` | Teknikal + fundamental/makro/ETF + checklist fundamental + protokol baca posisi paus/whale + snapshot bertanggal |
| `references/btc-halving-mining.md` | Siklus halving, miner, on-chain (bertanggal) |
| `references/professional-addendum.md` | Debat bull/bear, grading, asal-usul pola adopsi |
| `references/method.md` + `data-sources.md` | Lampiran saham AS (hanya bila diminta) |

Perkakas: `scripts/risk_calc.py` (sizing + R:R bersih + cek batas),
`scripts/journal_stats.py` (expectancy/PF/DD dari jurnal CSV/JSONL).
Tes: `tests/test_tools.py` — jalankan sebelum mengubah rumus.
