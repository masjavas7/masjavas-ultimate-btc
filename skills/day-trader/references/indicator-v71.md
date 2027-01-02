# Membaca MASJAVAS Ultimate Bitcoin v71

Keadaan per 2 Jan 2027 (verdict visual owner v71 + paper record belum terbukti;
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

## Urutan baca (aksi dulu, v70)

Keluhan owner 2 Jan 2027: indikator tidak menjelaskan seperti
penjelasan lisan; user bingung sell/buy/entry skala harian. v70
menjawabnya dengan urutan keputusan dulu, data belakangan:

1. **AKSI (kartu lampu skala harian)** — mode posisi di setting
   grup 8. Belum pegang: 🔴 JANGAN ENTRY — TUNGGU / 🟡 SIAP —
   syarat hampir lengkap / 🟢 BUY 1/3 SEKARANG + entry/stop/target.
   Sudah pegang: 🟡 TAHAN / 🟢 TAMBAH 1/3 / 🔴 KELUAR. Pemetaan
   deterministik hanya dari TF penentu 1h/4h/1D candle tutup
   (Donchian20), sama di semua TF chart: hijau = tembus/reclaim tertutup +
   retest bertahan terbukti (low candle tutup menyentuh
   level+0,3%, tutup tetap di atas) + checklist ≥4/5; kuning =
   checklist ≥3/5 atau tembus/reclaim tertutup belum retest
   (🟡 SIAP — MENUNGGU RETEST + level/entry/stop/target/jam
   penentu 4h); merah = selain itu. Reclaim level breakdown
   oleh tutup 1h (mis. >47.022 pada 2 Jan 2027 09:00) wajib
   menaikkan aksi dari merah — temuan owner, jangan diam. KELUAR = breakdown tertutup 1h
   DAN 4h. Long-only: SELL resmi TF chart dibaca JANGAN ENTRY
   bagi belum pegang, bukan rencana short. Kartu aksi lapisan
   baca; skor/gerbang/tangga/keputusan resmi tidak diubah —
   bila kartu dan keputusan resmi TF chart berbeda arah, sebut
   keduanya dan pegang kartu untuk skala harian.
2. **NARASI 3 kalimat** — (a) kondisi 1h/4h/1D + 1W konteks
   (breakout/breakdown/retest belum sah/ditolak/naik/turun),
   (b) kenapa ukuran/aksi itu + syarat yang kurang disebut,
   (c) tunggu apa + jam tutup 1h/4h penentu + hitung mundur +
   level batal. Contoh keadaan 2 Jan 2027 08:09 WIB yang harus
   terbaca setara: retest 47.022 belum sah, 4h breakdown, daily
   ditolak 50.705, weekly bear; ukuran nol; berubah bila 1h
   tutup >47.022 jam 09:00, konfirmasi 4h tutup >49.081 jam
   11:00, batal tutup <46.383 (level persis mengikuti Donchian
   TF penentu, bisa beda tipis dari bacaan manual).
3. **CHECKLIST x/5** — tembus/reclaim tertutup 1h/4h; retest
   bertahan terbukti; volume tutup 1h ≥1,00×; 4h/1D tidak
   breakdown; momentum 1h (RSI>50, close>EMA20, MACD hist>0,
   minimal 2/3). Yang kurang selalu disebut di kartu/narasi.
4. **KALAU-MAKA 3 baris** — tutup di atas X → aksi; ditolak di
   X → aksi; tutup di bawah Y → batal/keluar.
5. **Keputusan resmi** TF chart (vonis + tangga + batas candle)
   + skor resmi vs berjalan; skor = konfluensi, bukan peluang.
6. **Status dua lapis** BERJALAN per tick vs RESMI candle tutup
   SAH/LEMAH/DITOLAK/GAGAL/BELUM; strip MTF konteks; label
   TEMBUS BERJALAN pengganti alert (Basic alert aktif 0).
7. **Risiko/Volume/Kapitulasi** seperti v69: rencana sinkron,
   volume pro-rata + tutup lalu, kap ≥4/5 di zona SIAP.
8. **Siklus/Wave (v69)** — halving/puncak/drawdown/MA200W/fase
   + Wave Elliott anchor pivot ter audit: label jujur **C turun
   — leg akhir?** (5 gagal W3 terpendek + W4 overlap), batal
   weekly close >87.364, reclaim >55.130; konteks, bukan vonis.
9. **Fundamental (v69, manual bertanggal grup 13)** — jarak %
   ke ETF/Strategy/miner/realized + kuantum; bukan live,
   peringatan basi >14 hari, update nilai+tanggal bersama-sama.
   Konteks/penghambat, bukan pemicu.
10. **Pola/Linear (v71 chart pattern)** — HANYA double bottom +
    inverse H&S + cermin atasnya (double top + H&S), pivot 5/5
    deterministik di TF penentu 1h/4h/1D, status membentuk/
    TERKONFIRMASI/gagal/kedaluwarsa + neckline + target measured
    move + invalidasi; tidak ada pola = tertulis jujur "tidak
    ada pola sah", jangan karang. Pola MEMBENTUK tidak
    menaikkan skor/checklist/aksi; pola bawah terkonfirmasi =
    konteks pendukung di narasi, pola atas terkonfirmasi =
    penghambat eksplisit long-only; bukan pemicu buy sendiri
    sampai ≥30 kejadian di `pattern-journal.md` repo
    membuktikan. Toggle garis pola grup 14 default OFF.
    Triple/flag/cup/pennant TIDAK diimplementasikan (riset
    28 Des 2026). Rainbow juga belum.

## Batas bukti

Backtest v50 (1.200 bar, fee 0,04%, slippage 100 tick): 4H 42 trade
+9,67% PF 1,51 DD 5,00%; 1D 52 trade +8,04% PF 1,408 DD 4,81%.
Sampel kecil, historis, logika sebelum tangga entry v66 dan lapisan baca v70 — kutip hanya
dengan batas itu. Perbaikan indikator: backup dulu, poin dituju saja,
tes semua timeframe di permukaan owner, kembalikan layout seperti semula.
