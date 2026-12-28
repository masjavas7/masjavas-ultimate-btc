# Risiko & Sizing — fail-closed, dihitung, bukan dirasakan

Paper only. Risiko diputuskan SEBELUM sesi/rencana, bukan saat harga bergerak.

## Rumus inti

- `risiko_uang = modal_paper × risiko%` (default 1%, maks 2% grade A+).
- `ukuran_BTC = risiko_uang ÷ |entry − stop|`, lalu cap terkecil dari:
  notional ≤ modal paper, kas sesudah buffer, sisa batas rugi harian (2R)
  dan mingguan (4R), dan total tangga ≤ cap rencana.
- `R:R bersih = (|target−entry| − biaya_per_unit) ÷ (|entry−stop| + biaya_per_unit)`
  dengan biaya = fee dua sisi + spread + slippage yang diasumsikan tertulis.
  R:R bersih ke target pertama <1,5 → LEWATI / turunkan ukuran + alasan.
- Pakai `scripts/risk_calc.py`; input tidak valid/basi → ukuran nol.
- Stop dari struktur (di luar ekstrem sweep/level invalidasi), dicek terhadap
  ATR: stop jauh lebih sempit dari noise ATR timeframe rencana = rawan
  tersapu; perlebar stop berarti ukuran mengecil, risiko % tetap.

## Berpikir dalam R

1R = risiko uang rencana. Hasil dicatat sebagai R-multiple (−1R stop,
+2R target dua kali jarak stop). Expectancy = win% × rata-rata R menang
− loss% × rata-rata R kalah. Contoh: menang 40% di +2R, kalah 60% di −1R
→ +0,20R/trade: sistem bekerja walau lebih sering kalah. Win rate tanpa
R rata-rata tidak berarti apa-apa; R:R tanpa win rate juga tidak.

## Drawdown & kill switch

- Matematika pemulihan asimetris: −10% butuh +11,1%, −25% butuh +33%,
  −50% butuh +100%. Karena itu cap kecil per trade adalah strategi, bukan
  ketakutan: 10 SL beruntun di 1% ≈ −9,6% (pulih), di 5% ≈ −40%.
- Berhenti hari itu: rugi harian 2R atau 2 SL beruntun. Berhenti minggu
  itu: rugi mingguan 4R. Drawdown paper 6% dari puncak: berhenti, review
  jurnal, turunkan risiko separuh sampai puncak pulih.
- Dilarang revenge trade, menaikkan ukuran untuk balas dendam, averaging
  down di luar tangga tertulis, dan memindah stop menjauh sesudah entry.
- Kelly penuh dilarang (drawdown historis bisa ekstrem); fraksi kecil pun
  hanya bila expectancy jurnal ≥30 trade positif dan tetap ≤ cap 1–2%.
- Satu posisi Bitcoin paper; rencana berkorelasi (timeframe/setup sama)
  dihitung satu risiko. Korelasi dengan aset risk-on lain dicatat sebagai
  konteks, bukan alasan menaikkan ukuran.

## Biaya & fill jujur

Fee, spread, slippage, dan gap melewati stop selalu diasumsikan ada.
Paper fill memakai harga bar berikutnya sesudah pemicu tertutup, bukan
harga terbaik candle pemicu. Selisih rencana vs fill dicatat di jurnal.
