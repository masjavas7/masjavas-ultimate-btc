# Jurnal Paper & Review — bukti, bukan ingatan

Rencana dicatat SEBELUM hasil diketahui; mengubah catatan sesudah hasil
adalah memalsukan bukti. Koreksi ditulis sebagai baris baru bertanggal.

## Skema per rencana (CSV/JSONL untuk scripts/journal_stats.py)

Wajib: `id, waktu_wib, sesi, simbol, timeframe, setup, grade, arah, lokasi,
pemicu, penghambat, entry, stop, target, risiko_pct, ukuran_btc,
rr_bersih, batas_candle, invalidasi, emosi_1_5, patuh_aturan (ya/tidak),
hasil_r, mae_r, mfe_r, sebab, pelajaran`.
Konteks bila ada: funding, OI, volume relatif, skor indikator, berita terjadwal.
Rencana yang gugur karena tenggat tetap dicatat (`hasil_r` kosong,
`sebab=gugur-tenggat`) — yang tidak diambil juga data.

## Metrik review (mingguan + per 30 trade)

- Expectancy R, profit factor, win rate, rata-rata R menang/kalah,
  max drawdown (R dan %), MAE/MFE rata-rata, kepatuhan aturan %,
  per setup / sesi / timeframe / grade.
- Kesalahan berulang diberi nama tetap (mis. `kejar-premium`,
  `volume-lemah-diabaikan`, `stop-dipindah`, `tenggat-dilanggar`) agar
  bisa dihitung, bukan sekadar dirasa.
- Bandingkan rencana vs fill: slippage nyata vs asumsi; perbarui asumsi
  biaya bila meleset sistematis.

## Aturan iterasi

- Satu variabel per iterasi (mis. ambang volume tembus), hipotesis tertulis,
  uji out-of-sample/paper berikutnya; variabel lain dibekukan.
- Setup dengan expectancy negatif ≥30 trade patuh aturan → pensiunkan atau
  rancang ulang dari hipotesis, bukan ditambal parameter.
- Kepatuhan <90% → masalahnya eksekusi/disiplin, bukan strategi; perbaiki
  checklist dulu sebelum mengubah sinyal.
- Review ditutup dengan keputusan tertulis: lanjut / ubah satu variabel /
  pensiunkan setup / turunkan risiko. Tanpa keputusan, review belum selesai.
