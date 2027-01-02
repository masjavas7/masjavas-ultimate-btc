# Changelog — MASJAVAS Ultimate BTC

Riwayat versi indikator dan skill. README hanya menggambarkan versi kini;
semua catatan rilis lama dipindah utuh ke sini pada 28 Des 2026 tanpa
mengubah isinya. Rilis berikutnya cukup menambah satu entri di atas.

## v71 (2 Jan 2027) — chart pattern konteks

Mandat owner 09:38 WIB sesudah v70 dinilai: double bottom +
inverse H&S + cermin atasnya (double top + H&S penghambat
long-only), pivot 5/5 deterministik 1h/4h/1D, status
membentuk/terkonfirmasi/gagal/kedaluwarsa + neckline/target
measured move/invalidasi di baris Pola/Linear (total tetap
16/6 baris). Pola membentuk tidak menaikkan skor/checklist/
aksi; terkonfirmasi = konteks/penghambat narasi, bukan pemicu
sampai ≥30 kejadian di pattern-journal.md. Toggle garis pola
grup 14 default OFF. Terpasang editor 151 compile bersih;
pola kini 4h DoubleBottom gagal neck 49.300, 1h/1D tidak ada
pola sah; aksi kuning 3/5 utuh. Catatan: chart 5m baris pola
4h tampil tidak ada (inkonsistensi request.security).

## v70 (2 Jan 2027) — kartu aksi + narasi + checklist

Mandat owner 08:15 WIB: indikator tidak bisa menjelaskan seperti
penjelasan lisan; user bingung harus sell/buy/entry untuk trading
skala harian. Chart pattern menyusul sesudah v70 dinilai:

1. **Kartu AKSI** lampu warna paling atas: belum pegang =
   🔴 JANGAN ENTRY — TUNGGU / 🟡 SIAP / 🟢 BUY 1/3 SEKARANG +
   entry/stop/target; sudah pegang (input grup 8) = 🟡 TAHAN /
   🟢 TAMBAH 1/3 / 🔴 KELUAR.
2. **Narasi 3 kalimat** bahasa polos: kondisi TF penentu
   1h/4h/1D + 1W, kenapa, tunggu apa + jam tutup penentu +
   hitung mundur + level batal.
3. **Checklist x/5** + **kalau-maka 3 baris**. Aksi skala harian
   deterministik hanya dari TF penentu candle tutup (Donchian20),
   sama di semua TF chart; pemetaan eksplisit di header script +
   indicator-v70.md. Mengganti baris ARAH/KEPUTUSAN/Kekuatan/
   Level/Syarat — total tetap 16 Lengkap / 6 Ringkas (Ringkas:
   AKSI, NARASI, CHECKLIST, KALAU-MAKA, Risiko, Siklus/Wave).
4. Skor/gerbang/tangga/keputusan resmi TF chart tidak diubah;
   kartu aksi lapisan baca long-only (SELL resmi = JANGAN ENTRY
   bagi belum pegang, bukan short).

## v69 (28 Des 2026) — siklus otomatis + fundamental manual bertanggal

Mandat owner 10:41 WIB: lengkapi indikator dengan konteks periode
halving, posisi ETF, dan lain-lain. Konteks/penghambat saja; skor,
gerbang, tangga entry, dan keputusan resmi **tidak diubah**:

1. Baris **Siklus** otomatis (dihitung Pine): hari sejak halving
   20 Apr 2024, hari sejak puncak ATH, drawdown % dari ATH anchor, jarak
   % ke MA200 mingguan (nilai manual bertanggal), fase kasar peta waktu (AKHIR BEAR/ZONA
   DASAR bila >406 hari sejak puncak dan drawdown >60% — bukan
   vonis bottom).
2. Baris **Fundamental** dari input manual grup 13 bertanggal
   (snapshot awal 28 Des 2026): ETF avg 80.400, Strategy avg
   75.340, miner cost tengah 75.500 (rentang 67.000–86.000),
   realized price 49.477 (Axl Adler Jr, 26 Des), status
   kuantum manual. Baris Siklus digabung Wave Elliott
   deterministik dari pivot monthly/weekly ter audit (anchor
   input, aturan W2/W3/W4 diuji kode; hitungan 5 gelombang
   gagal W3 terpendek + W4 overlap sehingga labelnya C turun —
   leg akhir?, bukan 5/5 karangan). Data luar tidak ada di Pine —
   ditampilkan sebagai jarak % harga, bukan live; umur snapshot
   >14 hari memicu peringatan basi mencolok.
3. Dokumentasi diskusi 28 Des 2026 (snapshot bertanggal + sumber
   ringkas + peringatan verifikasi ulang) di referensi skill
   btc-three-layers.md: checklist fundamental diperluas (Bukele/
   pemegang terbesar, kuantum) + aturan wave di indicator-v69.md.
   Chart pattern (H&S, inverse H&S, double/triple top/bottom,
   flag, pennant, cup & handle; status membentuk/terkonfirmasi/
   gagal + neckline/target/invalidasi, maks 1-2 pola terkuat per
   TF, toggle) DITUNDA sebagai rencana v70 sampai v69 dinilai
   owner — bukan fitur v69.
4. Garis horizontal level fundamental toggle default OFF + label
   kecil kanan bila ON. Tabel Lengkap 14 → 16 baris, tetap 2 kolom
   sempit kanan; Ringkas tetap 6 baris inti.

## v68 (28 Des 2026) — dinamis dua lapis: berjalan per tick + resmi candle tutup

Mandat owner: indikator terasa catatan lama — tembus S1 intraday
sudah terjadi tetapi dashboard 4 jam masih menunggu candle tutup.
v68 **tampilan/status dinamis saja**; skor, gerbang, tangga entry,
dan keputusan resmi **tidak diubah**:

1. Baris Status dua lapis: lapis BERJALAN per tick
   (`↓ TEMBUS BERJALAN S1 … (-x%) • resmi BELUM`, atau jarak % ke
   level terdekat) + lapis RESMI candle tutup (SAH/LEMAH/BELUM).
2. Baris KEPUTUSAN berawalan `⚡BERJALAN … — resmi belum` bila
   tembus berjalan belum/berlawanan vonis resmi; vonis resmi
   sendiri tidak repaint oleh tick.
3. Volume berjalan dinormalisasi pro-rata fraksi waktu candle;
   gerbang volume resmi tetap volume candle tutup ≥1,00×.
4. Strip multi-timeframe 5m–1W satu baris (arah candle berjalan + tembus
   Donchian20 berjalan per TF), skor resmi vs berjalan
   berdampingan berlabel, label kecil TEMBUS BERJALAN di candle
   berjalan (pengganti alert). Tanpa likuiditas/Rainbow baru.

## skill day-trader v2.0 (28 Des 2026)


Skill trading ditulis ulang fokus tunggal Bitcoin: protokol
arah/lokasi/pemicu/penghambat, tangga entry bertenggat, risiko
R/expectancy/kill switch, validasi anti-overfit (walk-forward,
purging+embargo, deflated Sharpe/PBO), jurnal+review, cara membaca
indikator v67, plus perkakas teruji `skills/day-trader/scripts/`
(`risk_calc.py`, `journal_stats.py`; tes di `skills/day-trader/tests/`).
Referensi lengkap di `skills/day-trader/references/`. Pagar tetap
paper-only, long-only, risiko maks 1-2%, tanpa order/kredensial;
bukan jaminan profit.

## v67 (25 Des 2026) — tabel 2 kolom kanan, garis linear tampak


Verdict owner atas v66: tren linear tidak tampak, tabel 3 kolom
Kiri Bawah menutupi candle, chart terlalu ramai. v67 **display
saja** — logika sinyal/skor/gerbang/tangga entry **tidak diubah**:

1. **Tabel dashboard 2 kolom** (nama + nilai), posisi default
   **Kanan Atas** memanjang vertikal ke bawah, ukuran default
   **Kecil**. Semua **14 baris** informasi tetap ada di mode
   Lengkap; keterangan panjang dipangkas jadi nilai ringkas
   2 baris (Syarat/Risiko/KEPUTUSAN/Level/Status/Sesi/Tren Linear
   dibungkus baris baru). Candle bebas di kiri-tengah.
2. **Mode Ringkas 6 baris inti** tetap tersedia, kini: ARAH,
   KEPUTUSAN, Kekuatan/Skor, Syarat, Risiko, Tren Linear.
   Mode **Sembunyi** tetap ada.
3. **Panel volume** default pindah **Kiri Bawah**, ukuran
   **Kecil** — tidak bentrok dengan tabel kanan.
4. **Garis linear regresi** kini **fuchsia linewidth 3** (dari
   aqua 1px) + label ujung `LINEAR NAIK/DATAR/TURUN ±x.xxx%/bar`.
5. Label Qty/Risiko chart yang duplikat dihapus; label VOL spike
   diperkecil.

Editor TradingView versi 127 tersimpan 25 Des 2026 13:18 WIB,
instance Lengkap / Kanan Atas / Kecil + panel volume Kiri Bawah /
Kecil. Snapshot 1D terbukti: tabel ±28% lebar kanan, candle bebas
kiri-tengah, label `LINEAR TURUN -1.307%/bar` tampak. Verdict
visual owner atas v67 dan sweep semua timeframe v67 belum
tercatat — lihat `SARAN-PERBAIKAN.md`.

## v66 (25 Des 2026) — tangga entry, Tren Linear, satu vonis sinkron


Keluhan owner yang memicu v66: berhari-hari dashboard hanya menyuruh
menunggu konfirmasi (48,2 lalu 49,4) tanpa keputusan masuk. v66
menjawab "masuk kapan, berapa, batal di mana" setiap saat, **tanpa
melonggarkan gerbang sinyal/skor/rem**: BUY/SELL penuh tetap syarat
lama (skor, ADX, cooldown, filter chop volume).

1. **Penghambat disebut persis.** Retest bertahan tapi tertahan kini
   berbunyi `TUNGGU VOLUME BUY/SELL` (volume jalan vs ambang chop),
   `TUNGGU REM BUY/SELL` (cooldown), atau `TUNGGU GERBANG BUY/SELL`
   (skor/ADX sekarang vs syarat) — bukan `TUNGGU RETEST` generik.
2. **Kelas tembus lemah tidak naik oleh retest.** `Naik/Turun tembus
   lemah` tetap lemah; vonis retest kuning bila lemah, hijau/merah
   hanya tembus penuh. Status menulis `vol tembus #.00x penuh/lemah`.
3. **Label tidak bertumpuk/bertentangan.** Sinyal chart hanya yang
   terakhir per arah dalam 12 bar; sinyal berlawanan yang lebih tua
   dari vonis breakout aktif disembunyikan. Label TAKE PROFIT/STOP
   LOSS KENA terkelola tunggal dan digeser menjauhi vonis.
4. **Dashboard padat (Fase 4, poin 4 plan opsi A) selesai.** Skor
   digabung ke baris `Kekuatan/Skor`, VWAP ke `Level/VWAP`, dan
   Update ke `Sesi/Asia/Update` — semua nilai dan keterangan lama
   tetap tampil, tidak ada info yang dihilangkan. Hitungan jujur:
   Fase 3 menambah baris Tren Linear sehingga Lengkap 17 baris;
   sesudah penggabungan tiga baris menjadi **14 baris** (bukan 13).
   Ringkas tetap **6 baris** (ARAH, KEPUTUSAN, Kekuatan/Skor,
   Level/VWAP, Syarat, Tren/MTF). Logika sinyal/skor/gerbang/
   tangga/Tren Linear tidak berubah. Editor v122, compile bersih,
   snapshot 5m/15m/30m/1h/4h/1D/1W dibaca sendiri 25 Des 2026:
   14 baris terbaca tiap timeframe, baris bawah bersih; candle lama
   masih bisa menimpa sebagian tengah dashboard kiri bawah di
   beberapa timeframe (urutan gambar TradingView), tetapi area
   tertutup lebih kecil daripada 17 baris.
5. **Baris Risiko sinkron arah keputusan.** Rencana lama berlawanan
   arah ditampilkan sebagai riwayat, bukan rencana aktif.
6. **ARAH terpisah LOKASI.** Baris 0 `ARAH · TF` hanya arah (+ retest
   bertahan); zona pindah ke keterangan `LOKASI murah/mahal/tengah:`.
7. **WaveTrend bernilai + zona.** Momentum menulis mis. `WT -11▲
   pulih`, `WT 54▲ jenuh`; zona oversold/pulih/naik/jenuh dengan
   keterangan `Cross oversold kuat; jenuh jangan kejar`.
8. **Dekat bottom/puncak, belum berbalik.** Bila DISCOUNT + RSI ≤35 +
   kapitulasi <4/5: `Dekat bottom, belum berbalik`, dan Syarat
   menyebut konfirmasi persis (`Bottom sah bila tutup >55,130 atau
   kap ≥4/5 + WT▲` pada contoh mingguan 25 Des 2026). Cermin untuk
   puncak. Tidak ada kata "pasti naik".
9. **Tangga entry bertahap.** Tahap 1/3 saat tembus + retest bertahan
   (walau volume lemah, risiko sepertiga), tambah 2/3 saat volume
   tutup ≥1,0× atau tembok berikut tembus tutup, 3/3 saat reclaim
   timeframe besar. Tiap tahap: entry/acuan, gagal (tutup kembali
   melewati level), target tembok berikut, Qty tahap, risiko tahap,
   umur/batas N candle (intraday 12, 4h 6, harian 5, mingguan 4).
   Lewat batas keputusan berubah eksplisit (`BATAL 1/3`, `TAHAN
   1/3` jangan tambah) — tidak ada menunggu tanpa akhir dan tidak
   ada `TUNGGU` polos tanpa tahap/pemicu/batas.
10. **Tren Linear (regresi, konteks saja).** Baris dashboard baru
    `Tren Linear`: kemiringan %/bar + `Naik/Datar/Turun` (ambang
    datar relatif ATR) + posisi harga di atas/bawah garis + jarak %
    + kekuatan fit R². R² < 0,30 wajib berbunyi `fit lemah, jangan
    baca tren`. Panjang regresi default 50 bar, bisa diatur/dimatikan
    di grup setting `12. Tren Linear`; garis aqua tipis di chart bisa
    dimatikan. Bukan pemicu entry. Konteks Rainbow daily/weekly
    **dilewati** di v66 karena keterangan ARAH sudah penuh — dicatat
    jujur di `SARAN-PERBAIKAN.md`, bukan diklaim terpasang.

Dashboard Lengkap kini 14 baris, Ringkas 6 baris.
`calc_bars_count=1200` tetap.
Verifikasi 25 Des 2026: snapshot 5m/15m/30m/1h/4h/1D/1W dibaca
sendiri tiap fase (editor v109 Fase 1, v114 Fase 1b, v117 Fase 2,
v120 Fase 3, v122 Fase 4), setting Lengkap / Kiri Bawah / Kecil +
panel volume Kanan Atas / Sedang utuh, satu instance, layout
tersimpan di 1h (`All changes saved`).

## v65 (24 Des 2026) — label sesi benar jam, Risiko sinkron keputusan


Backup sumber v64: `MASJAVAS-ULTIMATE-BTC-INDICATOR-compact-v64-backup.pine`
(di folder your_files workspace owner, bukan di bundle publik).

Tiga poin owner, sebab akar terbukti dari kode + snapshot:

1. **Label NEW YORK salah jam / menimpa candle.** Sebab: sesi dinilai
   dari AWAL bar (`time(timeframe.period, ...)`) sehingga di timeframe
   besar arsiran/label bergeser ±1 bar (4h: overlap baru terbaca bar
   23:00, NEW YORK baru bar 03:00; 3h label NY jatuh bar 01:00), dan
   label historis 300 bar `size.normal` menempel di high candle
   menumpuk menimpa candle. Perbaikan: arsiran + label memakai titik
   tengah bar (`dispAsia/dispLondon/dispNewYork`) HANYA untuk tampilan;
   definisi sesi lama `sess*` tetap untuk High/Low sesi dan Asia
   High/Low (tidak berubah). Label dikelola sebagai objek: hanya sesi
   berjalan + satu sesi sebelumnya redup, berjangkar candle pertama
   sesi, nama saja (ASIA/LONDON/NEW YORK/LONDON+NY RAMAI), ukuran
   kecil, y adaptif di bawah panel volume dan arah kotak adaptif
   timeframe agar tidak tertutup panel/candle/tepi kanan. Dashboard
   Sesi/Asia menyertakan jam WIB sekarang. Kebenaran jam (EST):
   Asia 07:00-16:00, London 15:00-00:00, overlap 20:00-00:00,
   New York 20:00-05:00 WIB; harian/mingguan tanpa arsiran/label
   sesi intraday.
2. **Error indikator.** Tiga error selama perbaikan, semua diperbaiki
   dan editor tersimpan bersih: `chart.top` bukan built-in Pine
   (diganti y harga terhitung), CE10013 baris tanpa indent nyasar
   akibat edit salah baris (baris dipulihkan), CE10123 occurrence
   `ta.valuewhen` dinamis (dipisah occurrence 0 dan 1). Editor final
   versi 108, 24 Des 2026 22:10 WIB, tanpa problems; chart jalan,
   dashboard tampil, satu instance, pengaturan owner Lengkap /
   Kiri Bawah / Kecil + panel volume Kanan Atas / Sedang,
   calc_bars_count=1200.
3. **Baris Risiko tidak ada rencana.** Sebab: teks lama hanya dari
   `planDir` (sinyal terkonfirmasi), sedangkan keputusan TUNGGU
   RETEST berasal `boDir`. Perbaikan: rencana diturunkan dari
   keputusan (planDir, lalu boDir, lalu SIAP/WATCH): entry retest,
   gagal, target, Qty dengan notional <= modal, risiko USDT =
   modal x risiko%. "Belum ada rencana" hanya bila tidak ada
   vonis arah. Rencana paper, bukan order; logika sinyal/gerbang
   tidak diubah. Bukti 4h: "RENCANA BUY retest 48,099 - gagal
   <48,099 - target 48,487 - Qty 0.007404 - risiko 10 USDT"
   sinkron TUNGGU RETEST BUY.

Label breakout/retest: offset adaptif timeframe + kotak memanjang
ke kiri agar tidak terpotong tepi kanan (terbukti utuh 5m/15m/30m/1h).
Keterbatasan lama yang masih ada: dashboard kiri bawah sebagian
tertutup candle lama (sejak v64, urutan gambar TradingView);
baris Risiko/Status/Sesi/Asia/Update terbaca.

## v64 (24 Des 2026) — POSISI sinkron vonis, retest berarah, Asia hanya intraday


Cek semua timeframe 19:55–20:00 WIB atas keluhan owner
"keputusannya tunggu retest semua": TIDAK semua — 30m dan 1h
KEPUTUSAN "BUY" (sistem BUY penuh prioritas di atas state
retest), 5m/15m/4h TUNGGU RETEST sah (breakout Asia High
48,282 / R1 48,099 candle tutup + volume), 1w TUNGGU RETEST
sah arah SELL (breakdown Donchian20 55,130). Tidak ada state
bocor antar-timeframe; tiap timeframe menghitung state-nya
sendiri. Dua cacat nyata ditemukan + satu keluhan owner
20:03 WIB ("posisi empat jam netral di zona mahal... tidak
sinkron padahal sudah breakout"):

- **POSISI sinkron vonis+keputusan.** Saat breakout sah POSISI
  berbunyi "Naik tembus, zona mahal" (lemah: "Naik tembus
  lemah"), breakdown "Turun tembus, zona murah". Kata "Netral"
  hanya bila memang tidak ada vonis arah. Baris Tren/MTF tetap
  boleh NETRAL sebagai fakta tren — POSISI adalah simpulan
  arah dan wajib sejalan keputusan.
- **Keputusan retest berarah**: "TUNGGU RETEST BUY" /
  "TUNGGU RETEST SELL" — mingguan retest-sell tidak lagi
  berbunyi sama dengan intraday retest-buy.
- **Asia High/Low hanya level breakout intraday.** Di harian,
  Asia High lampau 45,917 sempat menciptakan state breakout
  lemah + TUNGGU RETEST padahal tren BEAR skor 33 — level sesi
  bergerak tidak bermakna di 1d/1w. Harian/mingguan kini hanya
  Pivot + Donchian20.
- **Tembok berikut tembus intrabar ditandai belum sah.** Harga
  20:04 WIB 48,745 sudah di atas Asia High 48,487 di dalam
  candle 4 jam; keterangan Status + POSISI kini eksplisit
  "Tembok berikut tembus intrabar, belum sah" sampai candle
  tutup 23:00 WIB — bukan breakout tembok kedua.
- Syarat sesudah retest sudah bertahan kini berawalan
  "Retest ok:" agar tidak terbaca retest belum terjadi.

Logika ketat tidak dilonggarkan: BREAKOUT/BREAKDOWN hanya
candle TUTUP menembus, kelas penuh volume tutup ≥1,0x +
buffer >0,1 ATR, intrabar TEMBUS?/SENTUH/belum sah, SIAP
sesudah retest tetap wajib uji ulang bertahan tutup +
gerbang lama, prioritas BUY/SELL penuh tidak berubah.

Terverifikasi chart owner 24 Des 2026: editor versi 87
tersimpan 20:09 WIB, compile bersih selain warning lama
shadowing s1. Snapshot 4 jam 20:10 WIB: POSISI "Naik tembus,
zona mahal", KEPUTUSAN "TUNGGU RETEST BUY", Status "R1
48,099 → Asia High 48,487 (-.2%)" + "Tembok berikut tembus
intrabar, belum sah", Tren/MTF tetap "NETRAL | BEAR/NETRAL"
sebagai fakta tren. Snapshot harian 20:14 WIB: POSISI
"Turun, zona murah", KEPUTUSAN "WATCH TURUN" (state Asia
High harian hilang), Status "DITOLAK di R1 48,814", Syarat
"Pantau naik bila tutup > 48,814". Snapshot mingguan 20:14
WIB: POSISI "Turun tembus, zona murah", KEPUTUSAN "TUNGGU
RETEST SELL". Sweep 5m/15m/30m/1h/4h/1d/1w bersih, kembali
4 jam, layout All changes saved, satu instance, pengaturan
owner utuh.

## v63 (24 Des 2026) — Satu vonis, tidak ada tulisan dobel


Owner 19:33 WIB: "Di sini ada tiga tulisan breakout breakout
breakout R satu empat delapan dan breakout saja." Betul: label
vonis persisten + label peristiwa historis + baris dashboard
(+ catatan kecil) mengulang kata yang sama.

Perbaikan v63:

- **Kata BREAKOUT/BREAKDOWN tampil SATU kali**: hanya sebagai
  label besar chart (vonis), mis. "BREAKOUT R1 48,099", hijau
  untuk kuat, kuning untuk LEMAH/tunggu, merah untuk
  breakdown/gagal. Label peristiwa historis BREAKOUT/RETEST
  dihapus.
- **Dashboard hanya detail, tanpa mengulang kata status.**
  Baris "Status": level tembus → tembok berikut + jarak %,
  mis. "R1 48,099 → Asia High 48,487 (+0.2%)"; keterangan:
  jam tutup + umur candle + volume tutup + syarat gagal/lanjut
  satu kalimat. Catatan keputusan/simpulan/syarat memakai
  "tembus/uji ulang", bukan mengulang BREAKOUT/RETEST.
- Bila label chart dimatikan di pengaturan, vonis pindah ke
  baris Status dashboard — tetap tepat satu kali.
- Label peristiwa lama DITOLAK/GAGAL dihapus dari chart dan
  riwayat dashboard hanya tampil ≤3 candle: riwayat lama tidak
  boleh berdampingan bertentangan dengan vonis/harga sekarang
  (temuan owner 19:46 WIB: DITOLAK lama tampil saat harga naik).
- Logika status ketat v62 tidak dilonggarkan: BREAKOUT hanya
  candle TUTUP menembus, kelas penuh volume tutup ≥1,0x,
  intrabar tetap TEMBUS?/SENTUH.

Terverifikasi chart owner 4 jam 24 Des 2026: editor versi 86
tersimpan 19:48 WIB, compile bersih selain warning lama shadowing
s1. Snapshot sebelum 19:34 WIB: BREAKOUT tampil tiga kali +
DITOLAK lama. Snapshot sesudah 19:49 WIB: vonis tunggal
"BREAKOUT R1 48,099" satu kali, tanpa DITOLAK/GAGAL lama;
POSISI "Netral, zona mahal" / "Tembus sah, tunggu uji ulang";
KEPUTUSAN "TUNGGU RETEST"; Status "R1 48,099 → Asia High 48,487
(+.1%)" dengan catatan tutup 19:00 WIB, umur 1 candle, vol
tembus 1.13x, gagal/lanjut eksplisit; tidak ada baris berlawanan
dengan Keputusan. Sweep 5m/15m/30m/1h/4h/1d/1w bersih, kembali
4 jam, layout All changes saved, satu instance.

### Audit skill trading → indikator (v63)

Skill: `day-trader` (paper-only, risiko 1–2%, urutan baca
tren/MTF → lokasi → pemicu terkonfirmasi → risiko → keputusan).

| Aturan skill | Bukti tegas di indikator |
|---|---|
| Tren/MTF dulu | Baris Tren/MTF + POSISI (tren+zona); keputusan BUY/SELL wajib MTF searah. |
| Lokasi bukan pemicu | Level/Pivot, POC/VAH/VAL, premium/discount berlabel "Lokasi, bukan pemicu"; zona mahal = "lokasi jelek buat beli". |
| Pemicu hanya candle tutup | BREAKOUT/BUY/SELL/SIAP retest hanya dari candle terkonfirmasi; intrabar TEMBUS?/SENTUH + "belum tutup". Wick bukan trigger. |
| Volume konfirmasi | Kelas penuh ≥1,0x volume tutup; di bawahnya LEMAH. Volume jalan vs tutup vs tembus dibedakan namanya. |
| Risiko fail-closed | Risiko maks 2%, qty cap notional ≤ modal, target 2R, kill-switch 2 SL beruntun, rem cooldown/chop. |
| Kekuatan bukan probabilitas | Baris Kekuatan berlabel "bukan peluang menang". |
| Syarat berubah eksplisit | Baris Syarat satu kalimat pemicu berikutnya, "bukan ramalan". |
| Tabel konsisten dengan Keputusan | POSISI sadar-keputusan (SIAP/TUNGGU RETEST mengalahkan catatan zona); "Datar kuat" dihapus (tren Netral, kekuatan tren hanya di ADX); prioritas keputusan menjamin state tembus aktif tidak berdampingan WATCH. |
| Satu status satu tempat | Vonis BREAKOUT satu label chart; alasan keputusan hanya di KEPUTUSAN (dihapus dari Skor); simpulan dobel di POSISI dihapus. |
| Paper-only | Baris Update "Paper, bukan order"; alert berlabel paper. |
| Yang belum bisa | Alert aktif terblokir paket Basic TradingView (limit 0 technical alerts, terbukti 24 Des 2026); alertcondition siap bila paket naik. Funding/OI konteks eksternal, belum di indikator. Backtest sampel kecil (42/52 trade), jurnal paper 30–50 sinyal/setup sebelum percaya parameter. |

## v62 (24 Des 2026) — Breakout tidak hilang, status tidak ambigu


Masalah nyata 24 Des 2026 19:00 WIB: candle 4 jam tutup 48.318,37 di
atas R1 48.099 = breakout terkonfirmasi, tetapi dashboard v61 langsung
beralih menampilkan "DEKAT R Asia High 48,487" dan kata BREAKOUT
hilang. Owner bingung: status sah tertimpa status level berikutnya.

Perbaikan v62:

- **State breakout persisten.** Sekali candle tutup menembus level,
  status BREAKOUT/BREAKDOWN (atau versi LEMAH) ditahan di dashboard
  dan label chart sampai (a) candle tutup kembali melewati level itu
  ke arah gagal, atau (b) candle tutup menembus tembok berikutnya
  sehingga state naik kelas ke level baru. Tidak ada kedaluwarsa
  diam-diam; tanggal+jam tutup selalu ditampilkan supaya umur
  breakout terbaca.
- **Dashboard dua lapis.** Baris Breakout menampilkan level yang
  SUDAH tembus lalu tembok berikutnya, mis. "BREAKOUT R1 48,099 →
  Asia High 48,487", dengan keterangan "Tutup 24/12 19:00 WIB vol
  tutup 1.13x | Retest/gagal tutup <48,099 | Target 48,487 |
  Berikutnya: DEKAT R Asia High 48,487 | POC ...". Status live level
  berikutnya (DEKAT/SENTUH/TEMBUS?) hanya tampil sebagai
  "Berikutnya:", tidak pernah menimpa status yang sudah sah.
- **Keputusan TUNGGU RETEST eksplisit.** Sesudah breakout/breakdown
  terkonfirmasi, keputusan menjadi TUNGGU RETEST (bukan WATCH yang
  membingungkan). SIAP BUY/SELL jalur breakout hanya muncul bila
  retest bertahan terkonfirmasi candle tutup DAN gerbang lolos:
  skor ≥55 (BUY) / ≤45 (SELL), ADX ≥ minimum (default 20), rem
  cooldown/chop tidak aktif. Gerbang tidak dilonggarkan. Sinyal
  BUY/SELL penuh dan skor tidak diubah.
- **Volume dibedakan jalan vs tutup.** Baris Volume menampilkan
  volume candle berjalan (belum final, kecil di awal candle) dan
  rasio candle tutup terakhir beserta kelasnya, mis. "LEMAH jalan |
  tutup 1.13x DI ATAS RATA-RATA". "vol tutup" di baris Breakout
  adalah volume final candle yang menembus level.
- **Audit ambiguitas.** Semua status diperiksa satu arti tegas:
  alasan SIAP dari retest tidak lagi berbunyi "zona murah/mahal";
  baris Skor mengikuti keadaan retest; "vol jalan" dibedakan dari
  volume tutup; simpulan/syarat sesudah retest bertahan berbunyi
  "retest ok, gerbang belum" (bukan "tunggu retest"); syarat WATCH
  ditulis persis ≥55/≤45; Kekuatan skor tepat 50 berarah NETRAL;
  kelas volume melekat pada angka jalan dan tutup; catatan peristiwa
  lama yang berdampingan dengan DEKAT menyebut nama+harga levelnya.

### Tabel Definisi Status (v62)

Level acuan dihitung dari tutup candle sebelumnya: resistance
terdekat di atasnya dari Pivot R1/R2, Asia High (hanya sesudah sesi
Asia selesai), Donchian-20 high bar sebelumnya; support cerminannya
S1/S2, Asia Low, Donchian-20 low. Nama + harga level selalu tampil.

| Status | Arti persis |
|---|---|
| DEKAT R / DEKAT S | Candle berjalan, harga belum menyentuh level, jarak ≤0,25 ATR. Belum breakout/breakdown. |
| SENTUH | Candle berjalan, wick menyentuh/melewati level tetapi harga berjalan kembali ke sisi dalam. Belum breakout/breakdown. |
| TEMBUS? | Candle berjalan, harga sementara sudah melewati level. Tanda tanya wajib: belum sah sampai candle tutup. |
| BREAKOUT | Candle TUTUP di atas resistance, volume tutup ≥ ambang (default 1,0x rata-rata) DAN tutup > level + 0,1 ATR. |
| BREAKOUT LEMAH | Candle tutup tetap di atas resistance, tetapi volume tutup < ambang ATAU tutup hanya ≤ level + 0,1 ATR. Arah sah, kualitas lemah. |
| BREAKDOWN / BREAKDOWN LEMAH | Cermin persis BREAKOUT di support. |
| DITOLAK | Tidak ada state aktif; candle menyentuh level lalu tutup kembali ke sisi dalam. |
| GAGAL | Sesudah state aktif, candle tutup kembali melewati level ke arah gagal; state dibersihkan. |
| RETEST BERTAHAN | Sesudah breakout, candle tutup berikutnya turun menyentuh area level (low ≤ level + 0,1 ATR) tetapi tutup tetap di atas level; cermin untuk breakdown. Dicatat sekali sampai gagal/naik kelas. |
| Belum tembus level | Tidak ada state aktif, tidak ada status live, tidak ada peristiwa dalam 30 bar terakhir. |

Keputusan (urutan prioritas persis): BUY/SELL penuh (tren + MTF +
skor ≥60/≤40 + ADX ≥20 + lokasi/RR layak, hanya candle
terkonfirmasi) → SIAP BUY/SELL jalur retest breakout (retest
bertahan tutup + skor ≥55/≤45 + ADX ≥ minimum + rem lepas) →
TUNGGU RETEST (state breakout aktif, syarat SIAP belum lengkap) →
SIAP BUY/SELL zona murah/mahal lama → WATCH NAIK (skor ≥55) / WATCH
TURUN (skor ≤45) / WATCH (squeeze, skor tengah) → TUNGGU. Keputusan
dashboard dievaluasi live; bila candle belum tutup keterangan
menambah "· belum tutup". Rem: cooldown arah sama 10 bar sesudah
STOP LOSS KENA; chop bila rasio volume berjalan <0,5x.

Kekuatan = jarak skor dari titik ragu 50 (skor 76 → 52% NAIK), bukan
probabilitas menang; arah NAIK bila skor >50, TURUN bila <50,
NETRAL bila tepat 50. Kelas volume (rasio terhadap SMA20 volume):
≥1,5x SPIKE, ≥1,0x DI ATAS RATA-RATA, ≥0,7x NORMAL, <0,7x LEMAH;
"jalan" = candle sekarang belum final, "tutup" = candle tutup
terakhir. Sesi Asia (Tokyo 09:00–18:00), London (08:00–17:00
Europe/London), New York (08:00–17:00 America/New_York), DST-aware;
label chart nama saja tanpa jam; sesi adalah konteks, bukan sinyal.
Alert breakout hanya untuk BREAKOUT/BREAKDOWN kuat, bukan LEMAH.

Terverifikasi di chart owner (BINANCE:BTCUSDT 4 jam, layout MASJAVAS
BTC) 24 Des 2026: editor versi 83 tersimpan 19:19 WIB, compile
bersih selain warning lama shadowing s1 baris 940. Snapshot sebelum
19:13 WIB membuktikan masalah v61 (Breakout "DEKAT R Asia High
48,487", keputusan WATCH NAIK). Snapshot sesudah 19:19 dan 19:22 WIB
membaca: Breakout "BREAKOUT R1 48,099 → Asia High 48,487", keterangan
"Tutup 24/12 19:00 WIB vol tutup 1.13x | Retest/gagal tutup <48,099
| Target 48,487" (19:22 ditambah "Berikutnya: DEKAT R Asia High
48,487" saat harga mendekati tembok berikut — dua lapis bekerja),
KEPUTUSAN "TUNGGU RETEST" ("Breakout R1, belum masuk · belum
tutup"), Volume ".09x" jalan LEMAH dengan "tutup 1.13x DI ATAS
RATA-RATA", Sesi "London, New York ±38m | Asia 46,890–48,487 dalam
range, belum arah". Volume tutup nyata 1,13x sehingga status sahnya
BREAKOUT, bukan BREAKOUT LEMAH. Sweep 5m/15m/30m/1h/4h/1d/1w tanpa
error runtime/timeout, chart kembali 4 jam, layout "All changes
saved", satu instance, pengaturan owner utuh (Lengkap/Kiri
Bawah/Kecil, panel volume Kanan Atas/Sedang), calc_bars_count=1200.
Paper only, risiko maks 2%, anti-repaint.

## v61 (24 Des 2026) — Bersih-rapi: tulisan dipersingkat


Atas permintaan owner (chart terlalu ramai): label zona sesi cukup
**ASIA / LONDON / LONDON+NY RAMAI / NEW YORK** tanpa jam WIB; label
breakout chart satu baris pendek (**BREAKOUT / BREAKOUT LEMAH /
BREAKDOWN / DITOLAK / RETEST / GAGAL**); status live **TEMBUS? /
SENTUH / DEKAT R / DEKAT S** + nama dan harga level; label zona volume
**S VOL / R VOL / POC**; baris dashboard Sesi/Asia tanpa jam sekarang
(baris Update tetap berjam) dan keterangan dipadatkan. Warna arsiran
sesi v59 dipertahankan; logika sinyal/skor/breakout tidak berubah.

Terverifikasi di chart owner (BINANCE:BTCUSDT, layout MASJAVAS BTC):
editor versi 82 tersimpan 17:41 WIB (hanya warning lama s1), snapshot
sebelum/sesudah 4 jam membuktikan label tanpa jam dan dashboard 16
baris utuh tidak terpotong, sweep 5m/15m/30m/1h/4h/1d/1w tanpa error,
layout tersimpan di 4 jam. Alert aktif tetap terblokir paket Basic
(limit 0); kode alertcondition siap bila paket naik.

## v60 (24 Des 2026) — Detektor BREAKOUT jujur (sentuh bukan breakout)


Riset dulu sebelum implementasi: 12 repo GitHub breakout dibaca
(konsep saja, tidak ada kode asing disalin/dijalankan) — laporan
RISET-REPO-BREAKOUT-2026-12-24.md. Konsep yang diambil: breakout
berdasar candle TUTUP (bukan wick), level dari bar sebelumnya,
Donchian-20, konfirmasi volume bertingkat, buffer anti-fakeout tipis,
retest sebagai status sendiri, label/alert hanya saat status berubah.

- Level acuan otomatis: resistance terdekat di atas harga dari
  Pivot R1/R2 + Asia High (sesudah Asia selesai) + Donchian-20 high
  bar sebelumnya; support cerminan S1/S2 + Asia Low + Donchian-20 low.
  Nama + harga level selalu ditampilkan, mis. "R1 48,099".
- Status bertingkat bahasa awam, label BESAR di chart (30 bar
  terakhir) + baris dashboard "Breakout" (dashboard tetap 16 baris;
  info POC/S/R volume pindah ke keterangan baris itu):
  MENDEKATI RESISTANCE/SUPPORT (dalam 0,25 ATR) → SENTUH, BELUM
  BREAKOUT (wick menyentuh, candle belum tutup) → TEMBUS, BELUM
  TERKONFIRMASI (harga di atas level, candle berjalan) → sesudah
  tutup: BREAKOUT NAIK TERKONFIRMASI (volume >= ambang, default
  1,0x rata-rata, rasio ditampilkan) / BREAKOUT LEMAH (volume kurang
  atau tembus tipis <0,1 ATR) / DITOLAK, BUKAN BREAKOUT (tembus
  intrabar lalu tutup kembali di dalam). Cerminan BREAKDOWN di
  support. Lanjutan: RETEST BERTAHAN / BREAKOUT GAGAL.
- Pengaturan grup "11. Breakout": label chart on/off, baris
  dashboard on/off, ambang volume 0,5–3,0x (default 1,0x).
- alertcondition baru: BREAKOUT/BREAKDOWN terkonfirmasi + SENTUH
  resistance/support. Alert aktif tetap terblokir paket Basic
  (limit 0 alert teknikal, terbukti 24 Des 2026) — kode siap bila
  paket naik, tidak ada alert aktif yang dibuat.
- Logika sinyal/skor BUY/SELL TIDAK berubah, backtest v50 tetap
  berlaku. Detektor status saja, bukan perintah masuk. Risiko maks
  2%, anti-repaint, paper only, calc_bars_count=1200.
- Teruji 24 Des 2026 di chart pemilik (BINANCE:BTCUSDT 4h, layout
  MASJAVAS BTC): editor versi 81 tersimpan (hanya warning lama s1),
  snapshot 17:01 WIB membuktikan label besar + baris dashboard
  "TEMBUS R1 48,099, BELUM TERKONFIRMASI" dengan keterangan "Tunggu
  candle tutup, vol .73x" saat harga 48.256 di atas R1, candle
  berjalan, volume 0,73x — jujur belum terkonfirmasi, bukan
  breakout. Sweep 5m/15m/30m/1h/4h/1d/1w tanpa error runtime,
  chart dikembalikan 4h, layout tersimpan. Pengaturan pemilik:
  Lengkap, Kiri Bawah, Kecil; panel volume Kanan Atas, Sedang;
  tepat 1 instance.

## v59 (24 Des 2026) — Zona sesi jelas: ini Asia, ini London, ini NY


- Arsiran sesi kini eksklusif dan lebih tebal/beda warna: Asia hijau,
  London biru, New York oranye, overlap London+NY ungu paling kuat.
  Satu zona satu warna, tidak bertumpuk membingungkan di 30m.
- Label sesi besar (size normal) di awal zona, warna sama dengan
  arsirannya, lengkap jam WIB yang dihitung dari jam lokal kota
  (DST-aware): "ASIA 07-16 WIB", "LONDON 15-24 WIB" (musim dingin;
  14-23 saat DST), "LONDON+NY RAMAI 20-24 WIB", "NEW YORK 20-05 WIB"
  (19-04 saat DST). Label NY muncul saat NY sendirian (sesudah London
  tutup), jadi tidak ada dua label bertumpuk di bar yang sama.
- Label High/Low sesi dipendekkan ("LONDON H 47,xxx" / "LONDON L ...").
- Dashboard baris Sesi/Asia menyebut sesi aktif terbaru di depan:
  "NY+London RAMAI" / "New York" / "London (Asia s.d. 16.00 WIB)" /
  "London" / "Asia".
- Logika sinyal/skor TIDAK berubah, backtest v50 tetap berlaku.
  Risiko maks 2%, anti-repaint, paper only.
- Teruji 24 Des 2026 di chart pemilik (BINANCE:BTCUSDT 30m, layout
  MASJAVAS BTC): editor versi 80 tersimpan (hanya warning lama s1),
  snapshot 30m membuktikan zona hijau/biru/ungu/oranye + label jam WIB
  terbaca sekilas dan dashboard "London (Asia s.d. 16.00 WIB)";
  sweep 5m/15m/30m/1h/4h/1d/1w tanpa error runtime, chart dikembalikan
  30m, layout "All changes saved". Pengaturan pemilik: Lengkap, Kiri
  Bawah, Kecil; panel volume Kanan Atas, Sedang; tepat 1 instance.

## v58 (24 Des 2026) — Dashboard ringkas, range Asia di harian


- Dashboard Lengkap 18 -> 16 baris: baris Volume digabung (nilai/rata-rata,
  rasio, OBV, frekuensi rem) dan Sesi+Range Asia digabung. Label, nilai,
  dan keterangan dipendekkan agar kolom pertama tidak terpotong pada
  posisi Kiri Bawah + ukuran Kecil. Ringkas tetap 6 baris inti.
- Range Asia kini terbaca juga di timeframe harian/mingguan (diambil dari
  bar 60 menit via request.security, konteks saja); arsiran sesi tetap
  hanya intraday.
- Logika sinyal/skor TIDAK berubah, backtest v50 tetap berlaku.
  Risiko maks 2%, anti-repaint, paper only.
- Alert aktif tetap terhalang plan Basic (limit 0 technical alerts,
  terbukti 24 Des 2026); alertcondition siap bila plan naik.

## v57 (24 Des 2026) — Zona sesi Asia/London/New York


- Zona sesi trading: arsir latar Asia (Tokyo 09.00-18.00), London
  (08.00-17.00 Europe/London), New York (08.00-17.00 America/New_York),
  DST-aware; overlap London+NY ungu = paling ramai. Label kecil di awal
  sesi. Arsiran hanya intraday; dashboard tetap terbaca di harian/mingguan.
- Garis High/Low sesi berjalan/terakhir (acuan liquidity sweep).
- Dashboard Lengkap 16 -> 18 baris: "Sesi trading" (sesi kini + jam WIB +
  sesi berikutnya) dan "Range Asia vs sesi" (Asia H/L, sweep lalu reclaim
  = waspada pantul, sweep atas ditolak = waspada turun, di atas/bawah
  range Asia = bias sesi). Ringkas tetap 6 baris inti.
- Baris Kekuatan volume kini menampilkan frekuensi rem anti-overtrading:
  "Rem aktif X/100 bar".
- Grup pengaturan baru "10. Zona Sesi Trading": toggle master, per sesi,
  label, garis H/L. Preset Bersih tetap bersih.
- Konteks/lokasi saja: logika sinyal/skor TIDAK berubah, backtest v50
  tetap berlaku. Risiko maks 2%, anti-repaint, paper only.
- Alert aktif: dicoba dibuat di akun Basic 24 Des 2026, ditolak
  TradingView ("limit of 0 technical alerts"). alertcondition di kode
  siap dipakai bila plan naik (Essential 20 alert).
- Jurnal paper trading: lihat JURNAL-PAPER-TRADING.md di bundle ini.

## v56 (24 Des 2026) — Audit terhadap skill trading terbaru


Indikator dibaca ulang baris demi baris terhadap skill trading yang baru
diperbarui (anti-repaint, manajemen risiko fail-closed, backtest jujur,
volume profile sebagai lokasi bukan pemicu). Perbaikan yang jelas benar:

- **Risiko per sinyal dibatasi maks 2% modal** (sebelumnya input mengizinkan
  sampai 10%). Bawaan tetap 1%.
- **Qty tidak bisa mengimplikasikan leverage**: notional dibatasi modal akun;
  baris Rencana risiko kini menampilkan Qty.
- **Peringatan kill-switch di dashboard**: sesudah 2 SL beruntun terkonfirmasi
  muncul peringatan merah "STOP: 2 SL beruntun, berhenti hari ini"
  (tampilan saja, sinyal tidak diblokir).
- **Anti-repaint struktur**: BOS/CHoCH, order block, dan FVG hanya terbentuk
  pada candle terkonfirmasi, bukan intrabar.
- **Profil volume lebih benar**: hanya bar terkonfirmasi (bar berjalan
  dikeluarkan) dan volume tiap bar disebar ke semua bin harga yang dilewati
  rentang high-low candle, sebanding lebar tumpang-tindih — bukan lagi
  ditumpuk di satu bin hlc3. Nilai POC/VAH/VAL/support bisa berbeda dari v55
  karena metodenya diperbaiki. Tetap lokasi, bukan pemicu sinyal.
- **Dashboard jujur soal candle berjalan**: keterangan KEPUTUSAN menambah
  "candle berjalan, belum tutup" sebelum candle terkonfirmasi.
- Fibonacci tidak lagi terbalik bila pivot low di atas pivot high; warna baris
  ADX mengikuti arah tren; pesan alert BUY/SELL ditandai "(paper, bukan order)".

Logika sinyal/skor pada candle terkonfirmasi tidak berubah, jadi backtest v50
tetap berlaku (sampel kecil, historis, bukan janji keuntungan; tidak ada
indikator yang menjamin profit). Teruji 24 Des 2026 di chart pemilik
(BINANCE:BTCUSDT, layout MASJAVAS BTC): editor versi 71 tersimpan, snapshot
daily membuktikan penanda candle berjalan + Qty + batas maks 2% + zona volume
terbaca, pengaturan pemilik utuh; sweep timeframe 5m, 15m, 30m, 1h, 4h, 1d, 1w
tanpa error; chart dikembalikan daily, layout tersimpan.

## v55 (24 Des 2026) — Zona Support/Resistance berbasis volume


Indikator terpisah **Vol S/R Zones V2** yang sebelumnya dipakai bersama
MASJAVAS kini digabungkan ke dalam MASJAVAS ULTIMATE BTC (implementasi
orisinal, tanpa menyalin kode pihak lain), lalu indikator terpisahnya
dihapus dari chart — cukup satu indikator.

Grup pengaturan baru **"9. Zona Volume Support/Resistance"**:

- **Zona S/R berbasis volume (POC/VAH/VAL)** — tampil/sembunyi (bawaan tampil).
- **Panjang profil volume** — bawaan 200 bar (50–500).
- **Jumlah bin harga** — bawaan 24 (10–50).
- **Area nilai (%)** — bawaan 70% (50–90).

Cara kerja: volume bar-bar terakhir dikelompokkan per tingkat harga.
**POC** = tingkat harga dengan volume terbesar (garis kuning). **VAH/VAL** =
batas atas/bawah area nilai 70% volume (garis putus-putus aqua). Zona volume
terkuat di bawah harga digambar sebagai kotak **SUPPORT VOLUME** hijau, zona
terkuat di atas harga sebagai kotak **RESISTANCE VOLUME** merah. Dashboard
Lengkap kini 16 baris dengan baris baru **Zona volume S/R** (POC, support,
resistance, posisi harga terhadap area nilai).

Ini fitur tampilan + informasi level saja: logika sinyal/skor tidak berubah,
jadi backtest v50 tetap berlaku untuk logika sinyalnya. Teruji 24 Des 2026
di chart pemilik (BINANCE:BTCUSDT 1D, layout MASJAVAS BTC): snapshot
membuktikan zona POC/VAL/support + baris dashboard terbaca dan legenda hanya
MASJAVAS ULTIMATE BTC (Vol S/R Zones V2 terpisah sudah dihapus); sweep
timeframe 5m, 15m, 30m, 1h, 4h, 1d, 1w tanpa error; layout tersimpan.

## v54 (24 Des 2026) — Tabel bisa dilipat, dipindah, dikecilkan


Grup pengaturan baru **"8. Tabel & Panel (lipat / pindah / kecilkan)"**:

- **Mode tabel keputusan**: `Lengkap` (bawaan, 15 baris), `Ringkas`
  (6 baris inti: Posisi, Keputusan, Kekuatan, Skor, Level, Syarat berubah),
  atau `Sembunyi` (tabel hilang, chart bersih).
- **Posisi tabel**: Kanan Atas (bawaan), Kiri Atas, Kanan Bawah,
  Kiri Bawah, Tengah Atas.
- **Ukuran tabel**: Kecil, Sedang (bawaan), Besar.
- **Panel volume melayang**: tampil/sembunyi, posisi (Kiri Bawah bawaan,
  Kanan Bawah, Kiri Atas, Kanan Atas, Tengah Bawah), ukuran
  Kecil/Sedang (bawaan)/Besar.

Logika sinyal/skor tidak berubah dari v53; backtest v50 tetap berlaku.
Teruji 24 Des 2026 di chart pemilik (BINANCE:BTCUSDT, layout MASJAVAS BTC):
snapshot mode Lengkap, Ringkas (tepat 6 baris), Sembunyi (tabel hilang,
panel volume tetap), dan Kiri Atas + Kecil membuktikan pengaturan bekerja;
sweep timeframe 5m, 15m, 30m, 1h, 4h, 1d, 1w tanpa error; keadaan akhir
dikembalikan ke bawaan (Lengkap, Kanan Atas, Sedang, panel volume tampil
Kiri Bawah Sedang), chart mingguan, layout tersimpan (`All changes saved`).

## v53 (24 Des 2026) — Volume melayang


Panel volume sekarang **melayang menempel layar kiri bawah** (tabel, seperti kotak POSISI MARKET di kanan atas): 30 batang volume terakhir sebagai kolom sel hijau/merah, penanda garis putus-putus MA20 kuning + MA50 biru, judul rasio mis. `VOLUME 30 BAR .54x LEMAH`, dan keterangan `MA20 di atas/di bawah MA50`. Ukuran dan posisi panel **tetap** saat zoom in/out dan saat ganti timeframe, tidak menimpa dashboard. Zona volume di area harga (v52) dihapus, jadi skala harga kembali bersih. Logika sinyal/skor tidak berubah.

Teruji 24 Des 2026 di chart pemilik (BINANCE:BTCUSDT, layout MASJAVAS BTC): snapshot 1d zoom-out, 1d zoom-in, weekly (.54x LEMAH), dan 4h (.24x LEMAH) membuktikan panel sama ukuran/posisi dan terbaca; sweep timeframe 5m, 15m, 30m, 1h, 4h, 1d, 1w tanpa error/timeout; layout dikembalikan ke weekly dan tersimpan (`All changes saved`).

## v52 (24 Des 2026)


Dashboard 15 baris 3 kolom: POSISI MARKET (dengan nama timeframe, update tiap tick), KEPUTUSAN, meter kekuatan keputusan, skor/alasan, level terdekat atas/bawah, syarat keputusan berubah, tren/MTF, ADX/zona, volume/rata-rata, kekuatan volume, VWAP, momentum, rencana risiko, kapitulasi/euforia + sinyal terakhir, jam update/sisa candle. Nilai legenda disembunyikan agar tidak menimpa tabel. Logika sinyal/skor tidak berubah dari v50/v51.

Zona volume terpisah di paling bawah: batang volume + garis rata-rata VOL MA20 (kuning) dan VOL MA50 (biru muda) digambar dalam pita khusus di bawah low 60 bar terakhir, dengan celah 1 ATR dari candle terendah, garis pemisah putus-putus, dan latar zona transparan — tidak menimpa area harga/candle. Satu label gabungan terbaca, mis. `VOL MA20 ▼ .22x | MA50 biru: MA20 di bawah`. Catatan jujur: satu script overlay Pine tidak bisa membuat pane volume terpisah sejati; ini zona bawah terpisah di dalam pane harga. Pane volume sejati butuh indikator Volume bawaan TradingView atau script volume terpisah, yang memakai slot indikator kedua (tidak tersedia di akun Basic).

Teruji tanpa error 24 Des 2026 di timeframe 5m, 15m, 30m, 1h, 4h, 1d, 1w; snapshot weekly + 4h membuktikan celah zona volume dari candle.

## v51 (24 Des 2026)


- Garis Pivot historis kotak-kotak dihilangkan; hanya level Pivot periode berjalan yang digambar sebagai garis lurus berlabel (bukan Bollinger, bukan sinyal).
- Volume: batang bawah lebih ramping/transparan, label `VOL MA20` dengan arah tren MA20 vs MA50 dan rasio volume, peringatan klimaks volume >=2,5x rata-rata di dashboard.
- Dashboard 13 baris update tiap tick: delta skor, jarak trigger/Pivot dalam persen, keterangan kekompakan timeframe besar, jam WIB + sisa waktu candle.
- Teruji tanpa error di timeframe 5m, 15m, 30m, 1h, 4h, 1d, 1w (akun Basic, calc 1.200 bar).

Indikator keputusan Bitcoin Pine Script v6 untuk TradingView. Satu paket:
tren, struktur, Pivot otomatis mengikuti timeframe, volume + rata-rata 20,
VWAP, multi-timeframe, skor ternormalisasi, dashboard 2 kolom (nama + nilai ringkas),
keputusan bertingkat WATCH / SIAP / BUY / SELL, kapitulasi/euforia, dan
rencana entry / STOP LOSS / TAKE PROFIT + ukuran posisi.

> Alat bantu analisis, bukan nasihat keuangan dan bukan janji profit.
> Uji dulu sebelum dipakai mengambil keputusan uang nyata.

## v50 — smart merging, dedup, rem anti-overtrading, pita VWAP


- **Smart merging label level**: label Pivot / PDH / PDL / PWH / PWL / VWAP
  yang berdekatan (≤0,25 ATR) digabung jadi satu label, mis. `R1+PDH`.
  Chart lebih bersih, tabel tidak berubah struktur.
- **Dedup sinyal**: satu keadaan = satu sinyal/alert, tidak berulang tiap
  bar; sinyal yang tertahan rem tetap muncul sekali begitu rem lepas.
- **Rem anti-overtrading**: jeda 10 bar searah sesudah STOP LOSS KENA dan
  filter chop volume sepi (<0,5× rata-rata). Alasannya tampil terbaca di
  dashboard: “Jeda sesudah stop loss” / “Diam: volume sepi, jangan kejar”.
  Keduanya bisa diatur di grup Sinyal & Skor.
- **Pita VWAP harian ±1 simpangan baku**: zona mahal/murah terukur.

## Lampiran — referensi yang dipelajari (catatan lama)


Ide perbaikan v50 dipelajari dari repo publik berikut. **Tidak ada kode
asing yang disalin**; semua kode di repo ini ditulis sendiri. Konsep umum
(smart merging, dedup, cooldown, file strategi pendamping) diimplementasikan
ulang dari nol.

- [awesome-pinescript](https://github.com/pAulseperformance/awesome-pinescript) — MIT (daftar kurasi; script tertaut lisensinya masing-masing)
- [everget/tradingview-pinescript-indicators](https://github.com/everget/tradingview-pinescript-indicators) — GPL-3.0 (konsep saja, kode tidak disalin)
- [pinecoders/pine-utils](https://github.com/pinecoders/pine-utils) — GPL-3.0 (konsep saja)
- [Ahmed-GoCode/Quant-Edge-Indicators](https://github.com/Ahmed-GoCode/Quant-Edge-Indicators) — MPL-2.0 (konsep saja)
- [kxngHADES/SMC-Marking](https://github.com/kxngHADES/SMC-Marking) — tanpa lisensi jelas (konsep saja, kode tidak disalin)
- [sergheydimitroglo-arch/anchored-session-vwap](https://github.com/sergheydimitroglo-arch/anchored-session-vwap) — MIT (ide file strategi pendamping + pita VWAP)
- [jayadevrana/free-pine-script-indicators](https://github.com/jayadevrana/free-pine-script-indicators) — MPL-2.0 (standar backtest jujur termasuk biaya)
- [systemic-quant/VwapSupertrend-mtf-indicator](https://github.com/systemic-quant/VwapSupertrend-mtf-indicator) — GPL-3.0 (ide rem anti-overtrading)
- [mehmeterenyasar/tradingview-key-levels-indicator](https://github.com/mehmeterenyasar/tradingview-key-levels-indicator) — tanpa lisensi jelas (ide smart merging level)
- [PyneSys/pynecore](https://github.com/PyneSys/pynecore) — Apache-2.0 (belum dipakai; backtest cukup lewat Strategy Tester)
