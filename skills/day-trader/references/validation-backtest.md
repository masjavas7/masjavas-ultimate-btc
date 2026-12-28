# Validasi & Backtest Jujur — anti-overfit kelas riset

Backtest adalah simulasi, bukan bukti masa depan. Hasil tanpa jumlah
percobaan, biaya, dan periode out-of-sample tidak boleh dikutip sebagai edge.

## Aturan simulasi (wajib semua)

- Fee + spread + slippage tertulis; fill bar berikutnya sesudah sinyal
  candle tertutup; gap melewati stop fill di open; SL dan TP kena sebatang
  yang sama = SL dulu; tidak ada lookahead/repaint (pivot, OB/FVG, profil
  volume hanya dari bar terkonfirmasi).
- Satu mesin untuk backtest dan paper agar perilaku sama; rekonsiliasi
  target vs fill dan fill vs saldo di jurnal.
- Laporkan selalu: periode, timeframe, simbol/sumber data, jumlah trade,
  win rate, profit factor, expectancy R, max drawdown, MAE/MFE, biaya,
  parameter. <30 trade = anekdot; 30–100 = petunjuk lemah.

## Anti-overfit

- **Hipotesis dulu:** tulis alasan ekonomis/struktural kenapa sinyal bisa
  bekerja sebelum menyentuh data; batasi jumlah konfigurasi yang dicoba
  dan **catat semuanya** (trial register), termasuk yang gagal.
- **In-sample / out-of-sample:** pisahkan waktu searah aliran informasi;
  holdout terakhir disentuh sekali di akhir — sekali dipakai untuk memilih,
  ia berhenti jadi holdout.
- **Walk-forward:** latih/pilih parameter di jendela lalu, uji di jendela
  berikutnya, geser; laporkan distribusi hasil antar-jendela, bukan satu
  jalur terbaik.
- **Purging + embargo:** label yang tumpang tindih (mis. return N bar)
  dibuang dari training bila intervalnya menyentuh test, plus embargo
  sesudah test untuk autokorelasi (López de Prado).
- **Deflated Sharpe / PBO (konsep):** Sharpe pemenang dikoreksi untuk
  jumlah percobaan, panjang sampel, skew/kurtosis (Bailey & López de
  Prado); PBO mengukur seberapa sering pemenang in-sample jatuh di bawah
  median out-of-sample. Tanpa koreksi ini, "Sharpe 2" dari 50 percobaan
  bisa setara keberuntungan.
- **Robustness:** parameter tetangga harus ikut masuk akal (plateau, bukan
  puncak jarum); hasil harus bertahan di sub-periode, sesi, dan biaya
  2× asumsi. Satu timeframe/satu musim pasar saja = belum terbukti.
- Perubahan tampilan indikator ≠ perubahan logika; backtest lama tidak
  otomatis berlaku untuk logika/tangga baru (mis. tangga v66 belum teruji
  sampai paper record/backtest khususnya ada).

## Gerbang naik kelas

Paper record ≥30 rencana terjurnal dengan kepatuhan ≥90% dan expectancy R
positif sesudah biaya → boleh diskusi menaikkan risiko paper bertahap.
Di bawah itu: risiko tetap default, fokus perbaiki proses, bukan ukuran.
