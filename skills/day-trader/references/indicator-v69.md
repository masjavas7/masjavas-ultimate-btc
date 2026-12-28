# Membaca MASJAVAS Ultimate Bitcoin v69

Keadaan per 28 Des 2026 (verdict visual owner + paper record belum terbukti;
jangan mengklaim sebaliknya). Repo: github.com/masjavas7/masjavas-ultimate-btc.

## Tampilan yang disepakati owner

- Tabel 2 kolom vertikal sempit di kanan (±28% lebar), 16 baris utuh,
  informasi tidak dikurangi; jangan menutupi candle. Font putih besar.
- Garis regresi linear fuchsia berlabel ujung `LINEAR NAIK/DATAR/TURUN ±x%/bar`
  — arah tren saat ini + posisi harga terhadap garis; bukan pemicu sendiri.
- Label sesi nama saja (Asia/London/New York/overlap), arsiran intraday,
  satu zona satu warna; Asia High/Low hanya intraday.
- Tanda masa lalu ≤30 bar; label lama berlawanan arah disembunyikan;
  rencana lama jadi riwayat, bukan perintah sekarang.
- Panel volume kiri bawah mengikuti timeframe; alert bersifat paper —
  akun Basic limit alert aktif 0, jadi jangan menjanjikan alert terkirim.

## Urutan baca (vonis dulu)

1. **Keputusan** (WATCH/SIAP/TUNGGU RETEST/TAHAN + tangga 1/3–3/3 + batas candle).
2. **Arah / Lokasi / Pemicu / Penghambat** — empat kotak terpisah
   (lihat decision-protocol.md). Skor 0–100 = konfluensi, bukan probabilitas.
3. **Status dua lapis (v69)** — lapis BERJALAN per tick: TEMBUS
   BERJALAN + level + jarak % + `resmi BELUM/LEMAH/SAH` (atau jarak
   ke level terdekat bila belum tembus); lapis RESMI candle tutup:
   SAH / LEMAH / DITOLAK / GAGAL / BELUM + jam tutup + volume tutup.
   Tembus berjalan = peringatan dini, bukan konfirmasi; awalan
   ⚡BERJALAN di KEPUTUSAN tidak mengubah vonis resmi. Tembus lemah
   tidak naik kelas.
4. **Risiko** — sinkron keputusan: rencana tahap, gagal di mana, target
   tembok berikut, qty, risiko uang. Baris risiko yang tak sinkron dengan
   keputusan = cacat, laporkan, jangan dibaca sebagai rencana.
5. **Volume** — berjalan pro-rata waktu candle (bukan mentah awal
   candle) + tutup lalu untuk gerbang resmi; rasio vs MA20/MA50; <0,5× chop, ≥1,0× tembus kredibel,
   ≥1,5× kuat, klimaks ≥2,5×. **Kapitulasi/Euforia x/5** — ≥4/5 di zona
   SIAP baru berarti lelah; di bawah itu tanda belum muncul.
6. Strip MTF 5m–1W (arah candle berjalan + tembus Donchian20) =
   konteks, bukan vonis resmi tiap TF; skor dibaca resmi (tutup)
   vs berjalan; label TEMBUS BERJALAN pengganti alert.
7. **Siklus/Wave (v69)** — hari sejak halving 20 Apr 2024 + sejak
   puncak ATH, drawdown, jarak MA200 mingguan, fase peta waktu,
   plus Wave Elliott deterministik dari anchor pivot monthly/
   weekly (input grup 13): P0 126.198 (6 Okt 2025), P1 80.660
   (Nov 2025), P2 97.861 (14 Jan 2026), P3 57.748 (1 Jul 2026),
   P4 87.364 (21 Sep 2026). Uji aturan: W2 lolos (97.861<126.198);
   W3 GAGAL terpendek (40.113 < W1 45.538 dan W5 46.500 di low
   40.864); W4 GAGAL overlap (87.364 > P1 80.660). Jadi label
   jujurnya **C turun — leg akhir?**, BUKAN 5/5. Batal struktur:
   weekly close >87.364; reclaim awal >55.130. Peta waktu/wave
   konteks saja, bukan vonis bottom/pemicu. Anchor hanya
   diperbarui bila pivot besar baru terkonfirmasi.
8. **Fundamental (v69, manual bertanggal)** — jarak % harga ke ETF/
   Strategy/miner/realized avg cost + status kuantum
   dari input grup 13. Data luar, BUKAN live: selalu sebut tanggal
   snapshot; peringatan basi >14 hari berarti angka tidak boleh
   dikutip sebelum diperbarui. Cara update: agent/owner mengambil
   nilai terbaru dari sumbernya (ETF flows/cost basis, filing
   Strategy, estimasi miner cost, realized price sumber yang sama,
   tracker El Salvador, status kuantum), mengubah nilai + tanggal
   snapshot di setting indikator grup 13 bersama-sama, lalu
   snapshot membuktikan baris berubah. Garis level toggle default
   OFF. Lapisan ini konteks/penghambat (lihat btc-three-layers.md),
   tidak mengubah skor/gerbang/keputusan sampai terbukti di jurnal.
9. Rainbow belum terpasang di indikator; konteks siklus Rainbow
   dibaca terpisah 1D/1W saja, versi band disebut, bukan pemicu.

## Batas bukti

Backtest v50 (1.200 bar, fee 0,04%, slippage 100 tick): 4H 42 trade
+9,67% PF 1,51 DD 5,00%; 1D 52 trade +8,04% PF 1,408 DD 4,81%.
Sampel kecil, historis, logika sebelum tangga entry v66/v69 — kutip hanya
dengan batas itu. Perbaikan indikator: backup dulu, poin dituju saja,
tes semua timeframe di permukaan owner, kembalikan layout seperti semula.
