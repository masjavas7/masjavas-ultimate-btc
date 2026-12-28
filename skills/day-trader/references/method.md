# Metode Day Trader — Aturan Detail per Modul

Ringkasan metode dari repo `Jakeschincariol/day-trader-skill`, ditulis
ulang dengan kata-kata sendiri (22 Nov 2026). Semua harga dalam USD,
semua waktu dalam ET (New York) kecuali disebut lain.

## 1. Scanner — daftar pantau

**Universe:** saham biasa AS (common/ordinary shares + ADR) dari
direktori simbol Nasdaq Trader (`nasdaqlisted.txt`, `otherlisted.txt`).
Disaring: bukan test issue, bukan ETF, bukan preferred/warrant/unit/
right/note/ETN, ticker 1–5 huruf (atau 1–4 huruf + huruf kelas setelah
titik, mis. BRK.B). ±5.900 simbol.

**Scan harian (pre-market, dari close harian):**

| Setup | Aturan (berdasar close) |
|---|---|
| `breakout_20d` | close terakhir di atas semua close 20 sesi sebelumnya |
| `bull_flag` | naik >10% selama 10 sesi sebelum 5 sesi terakhir, lalu 5 close terakhir dalam rentang 5% |
| `reclaim_ma20` | close sebelumnya di bawah rata-rata 20 hari, close terakhir di atasnya |
| `oversold` | RSI 14 (Wilder) di bawah 30 |
| `oversold_bounce` | RSI 14 di bawah 30 kemarin dan hari ini close naik |

Filter likuiditas: harga terakhir ≥ $5 (default), volume sesi terakhir
≥ 1.000.000. Urutkan hit berdasar nilai perdagangan (harga × volume).

**Scan opening-range breakout (intraday, bar 5-menit):** range = 3 bar
pertama (09:30, 09:35, 09:40). Hit = bar 5-menit pertama yang SELESAI
dan CLOSE di atas range high. Range high = high tertinggi bar range;
range low = low terendah. Chart hanya usable bila semua bar 5-menit
09:30 s.d. cutoff ada. Sebelum 09:50 ET, akhir pekan/libur, setelah
close, atau setelah `no_entries_after`: tidak ada scan.

## 2. News — berita + filing

- Sumber: RSS headline Yahoo Finance per ticker + feed Atom SEC EDGAR
  (8-K default; 10-Q opsional). Butuh User-Agent SEC (nama + email user).
- Tandai tiap item: earnings, analyst, legal, deal, capital, people,
  risk, halt, regulatory, macro. Filing penting (`!`): hasil earnings
  (2.02), pergantian pejabat (5.02), impairment (2.06), delisting
  (3.01), laporan keuangan lama tidak lagi andal (4.02), kebangkrutan
  (1.03), insiden siber (1.05).
- **MOVING** = saham bergerak ≥3% dari close kemarin. Gerakan tanpa
  headline tetap dilaporkan.
- Aturan: headline adalah petunjuk, bukan fakta — baca cerita/filing-nya
  dulu; filing mengalahkan headline bila bertentangan; kutip sumber +
  tautan; jangan rangkum artikel paywall yang tidak bisa dibaca;
  laporkan hanya yang baru sejak cek terakhir; tidak ada prediksi.

## 3. Entry — timer masuk

- **Aturan:** trigger = bar pertama SETELAH range yang CLOSE di atas
  range high (atau di atas level yang diberi user, mis. high 20 hari).
  Wick di atas level BUKAN trigger. Close tepat di level BUKAN di
  atasnya. Satu trigger per setup per hari.
- **Waktu** = waktu close bar itu (bar 10:10 close 10:15). Harga =
  close-nya, per sen.
- **Hanya bar yang sudah selesai** yang dihitung (jam melewati start +
  5 menit dan Yahoo sudah mengejar momen itu). Live tick bukan bar.
- **Volume (opsional):** `--min-volume-x 1.5` = bar trigger volumenya
  1,5× rata-rata bar range. (Bar 09:30 memuat lelang pembukaan, jadi
  1,0× saja sudah ketat.)
- **Jendela:** tidak ada entry sebelum 09:45 atau setelah 15:30 ET;
  pada early close 13:00, cutoff maju ke 12:30. Long only.
- Status yang dilaporkan: waiting (+ jarak close terakhir ke level),
  triggered (waktu + harga), expired, no data, not open yet, market
  closed. Bila trigger sudah lebih dari 1 bar lalu, katakan itu: entry
  terlambat adalah trade yang berbeda.

## 4. Exit — stop + target (ditetapkan SEBELUM entry)

| Stop | Penempatan |
|---|---|
| `or-mid` (default untuk ORB) | titik tengah opening range |
| `or-low` | low opening range (lebih lebar → saham lebih sedikit) |
| `price:X` | harga yang user beri |
| `pct:X` | X% di bawah entry |
| `atr:K` | K × ATR 14-bar di bawah entry (dari bar sesi s.d. bar entry) |

- Pembulatan: stop dibulatkan MENJAUH dari entry ke sen terdekat
  (ke bawah untuk long). Risiko = entry − stop. Target = entry + R ×
  risiko, dibulatkan setengah ke atas ke sen. Target default 2R
  (1R/1,5R/harga juga bisa).
- **Ditolak + alasan:** stop di/atas entry; target di/bawah entry;
  risiko < 0,05% harga (terlalu rapat untuk spread); entry.json belum
  trigger (kecuali diberi `--entry`); short.
- **Flat by:** 15:55 ET default (atau `flat_by` di config); keluar
  menang/kalah, tanpa overnight hold. Early close 13:00 → 12:55.
  Entry pada/lewat flat-by ditolak.
- Jangan pernah menggerakkan stop menjauh dari entry setelah trade
  berjalan. Jangan pernah melonggarkan aturan sendiri.

## 5. Time Machine — simulasi Monte Carlo + riwayat

- **Pool:** hanya sesi PENUH sebelum tanggal plan (78 bar 5-menit,
  09:30–16:00 ET). Setengah hari, gap, dan hari ini dikeluarkan.
  Tiap bar menjadi 4 rasio terhadap close bar sebelumnya (open, high,
  low, close).
- **Satu replay:** mulai dari harga entry. Tiap bar tersisa dalam hari
  itu, ambil bar lampau acak dari jam yang sama (±2 bar) dan skalakan
  ke harga saat ini. Cek stop dulu, lalu target, bar per bar. Bar yang
  menyentuh keduanya dihitung sebagai stop.
- **10.000 replay** menghasilkan 4 peluang: target dulu, stop dulu,
  tidak kena (masih terbuka pada `--until`, default close 16:00),
  hijau (target dulu ATAU di atas entry pada `--until`). R = +1 di
  target 1R, −1 di stop, selain itu jarak dari entry pada `--until`
  dibagi risiko. Gap menembus stop tetap dihitung −1R di sini (fill
  nyata bisa lebih buruk).
- **Riwayat:** aturan plan yang sama (range, aturan stop, target R)
  dijalankan ulang di tiap sesi lampau — yang benar-benar terjadi,
  bukan simulasi.
- **Verdict:** hanya dari replay yang mengenai satu sisi; target harus
  menang 1/(1+R) untuk break-even (50% di 1R, 33% di 2R, 25% di 3R).
  <5 poin dari break-even: "Close to a coin flip" (1R) / "Close to
  break-even" (R lain). 5–15 poin: "Leans toward...". ≥15 poin:
  "Strongly toward...". Bila >40% replay tidak kena, tambahkan baris
  itu; bila rata-rata R berlawanan arah dengan lean, tambahkan juga.
- **Seed:** default 19 (Python `random.Random(seed)`); sebutkan seed di
  tiap hasil agar bisa diulang. Bar 5-menit saja (Yahoo hanya simpan
  ±7 hari bar 1-menit — terlalu sedikit). Tolak bila sesi penuh <20,
  bar entry tidak ada di data, atau plan tidak masuk akal.
- Aturan lapor: 4 peluang → median + rentang 5–95 harga close → rata-rata
  R → baris riwayat → baris verdict (+ baris di bawahnya) → katakan
  sekali bahwa ini dari 60 hari terakhir dan BUKAN prediksi.

## 6. Budget — sizing

Ukuran = terkecil dari 4 batas (saham utuh saja):

| Batas | Saham |
|---|---|
| Max loss | `max_loss_per_trade_usd` ÷ risiko per saham (entry − stop) |
| Cap posisi | budget × `max_position_pct` ÷ entry |
| Max order | `max_order_usd` ÷ entry |
| Kas | (budget − cash buffer) ÷ entry; tidak lebih dari kas di portfolio |

- Entry untuk sizing: harga limit (order limit). Untuk market order:
  entry plan, atau harga segar (<15 menit) bila LEBIH TINGGI (harga
  naik = risiko lebih besar = saham lebih sedikit). Harga lebih rendah
  tidak pernah mengecilkan risiko.
- **Ditolak + alasan:** ukuran 0 saham; order di bawah minimum;
  R:R di bawah `min_reward_risk`; stop tidak di bawah entry; target
  tidak di atasnya; plan untuk hari lain; ticker diblokir; short.
- Config contoh: budget $5.000, cash buffer 10%, max loss/trade $50,
  max posisi 75%, max order $4.000, min order $5; max daily loss $150,
  max 3 trade/hari, min R:R 1,0, require_stop true, jendela 09:45–15:30,
  flat by 15:55. **Tanyakan tiap nilai ke user dengan kata sederhana
  sebelum dipakai — jangan asumsi.**
- Mode weights (portofolio, bukan day trade): bagi budget per bobot;
  buffer kas dipotong dulu; bobot dinormalisasi ke 100; yang melewati
  cap dipatok dan kelebihannya dibagi; irisan di bawah minimum dibuang.
  Ini pembelian biasa tanpa stop — risk akan memblokirnya bila
  `require_stop` true. Pakai config terpisah.

## 7. Risk — 16 cek (PASS/BLOCK)

Urutan cek per batch (seolah tiap order yang lolos sudah terisi, agar
batch yang bersama-sama melanggar batas ikut tertangkap):

| Cek | BLOCK bila (entry) |
|---|---|
| format | tanpa simbol; side bukan buy/sell; qty dan notional keduanya/tidak ada; order notional bukan market+day; limit tanpa harga limit; bracket bukan saham utuh, bukan day/gtc, atau tanpa stop-loss/take-profit |
| asset | simbol opsi saat `allow_options` false; kripto / bukan saham/ETF AS |
| short | jual melebihi yang dimiliki (`allow_short` false) |
| blocked | ticker ada di daftar `blocked` |
| size | di bawah `min_order_usd` / di atas `max_order_usd` |
| position | saham akan melebihi `max_position_pct` akun |
| cash | pembelian menyisakan kas < buffer, atau butuh margin |
| stop | tanpa stop saat `require_stop` true; stop di sisi yang salah |
| loss | qty × (entry − stop) > `max_loss_per_trade_usd` |
| reward:risk | (target − entry) ÷ (entry − stop) < `min_reward_risk` |
| daily loss | max loss di stop semua entry hari ini + yang ini > `max_daily_loss_usd` |
| trades | sudah `max_trades_per_day` entry hari ini |
| window | sebelum `no_entries_before` / setelah `no_entries_after`, atau pasar tutup |
| pdt | (hanya bila `pdt_guard` true) sudah 3 day trade dalam 5 hari kerja terakhir |
| duplicate | simbol + side sama 2× dalam satu batch, atau sudah ditempatkan hari ini |
| daily limit | sudah `max_orders_per_day` order hari ini |

- **Entry yang dipakai mengukur risiko:** harga limit (order limit).
  Untuk market order: LEBIH TINGGI antara entry plan dan harga segar
  (<15 menit). Harga lama tidak dipakai (dan katakan itu).
- **Exit tidak pernah di-BLOCK** oleh limit harian/jendela/loss/R:R/
  blocked/ukuran/duplikat — keluar harus selalu bisa. Exit hanya dicek
  format, aset, dan short; sisanya jadi warning.
- **Daily loss** menghitung max loss PENUH tiap entry yang ditempatkan
  hari ini, menang/kalah. **Jendela** dalam waktu New York (DST
  dihitung); akhir pekan + libur NYSE tutup; early close 13:00 →
  jendela berakhir 3 jam lebih awal.
- **PDT:** FINRA menghapus minimum $25.000 (Regulatory Notice 26-10,
  efektif 4 Jun 2026; broker boleh transisi s.d. 20 Okt 2027) — bila
  broker user masih memakai aturan lama, nyalakan `pdt_guard`.
- Warning (tidak memblokir, tapi sampaikan): akun LIVE, angka dikirim
  sebagai angka bukan string, stop hanya ada di plan bukan di broker,
  harga terlalu tua, early close hari ini.
- Bila order berubah apa pun, cek ulang. Verdict kemarin tidak berlaku
  hari ini. BLOCK bersifat final untuk order itu — tidak diajukan ke
  user, tidak ke broker.

## 8. Broker — eksekutor (ADAPTASI MUSE: tanpa eksekusi)

Aturan asli (Claude + Alpaca MCP / IBKR): order ke pasar hanya setelah
3 gerbang — (1) risk PASS untuk order PERSIS itu hari ini (dicocokkan
fingerprint), (2) user mengetik yes eksplisit untuk order itu di chat,
(3) user klik Allow once di kartu izin (tool order diset "Needs
approval", tidak pernah "Always allow"). Satu yes = satu order. Tidak
ada order dari tugas terjadwal/latar belakang. `ticket.py` tidak pernah
berbicara ke broker — hanya merender tiket + mencatat.

**Adaptasi Muse:** Muse tidak punya konektor broker dan tidak
menempatkan order. Yang Muse lakukan: tampilkan tiket lengkap (paper)
+ hasil cek risiko, dan user menempatkan sendiri di brokernya bila ia
memutuskan demikian. Jangan pernah meminta/menyimpan kredensial broker.
Tiket bracket: buy market day + stop-loss + take-profit; saham utuh;
setelah entry terisi, stop + target menunggu di broker sebagai order
yang saling membatalkan (day order — berakhir saat close). Flatten
sebelum flat-by: cek posisi → tiket jual market → cek risiko (exit
tidak diblokir limit harian) → batalkan dulu stop/target bracket yang
masih menahan saham → tempatkan (oleh user).

## 9. Alerts — peringatan harga

- Jenis: `above`/`target` (harga ≥ level), `below`/`stop` (harga ≤
  level), `pct_move` (bergerak X% dari close kemarin, maks 1×/hari),
  `time` (jam New York melewati `at`, 1×/hari trading), `opening_bell`
  (NYSE buka, 1×/hari trading). Tiap alert berbunyi sekali (sampai
  `reset`, atau `rearm` bila harga kembali).
- `add --from-plan`: 3 alert sekaligus (stop, target, flat-by) dengan
  tanggal plan — stop kemarin tidak pernah berbunyi hari ini. `time`
  dengan `before_close` maju 3 jam pada early close.
- Quote: Yahoo chart JSON (default, 1 request/ticker, jeda 0,5 dtk;
  429 → tunggu + coba 1×, lalu query1) atau Stooq CSV (cadangan).
  Quote gratis tidak resmi + tertunda — baik untuk alert/sizing, bukan
  untuk timing order. Harga di `prices.json` menyimpan waktu quote;
  risk hanya memakai yang <15 menit.
- Alert adalah informasi, bukan order. Bila alert stop/target berbunyi,
  bracket di broker kemungkinan sudah fill — cek posisi + catat fill.

## 10. Analyst — earnings dari filing SEC

- Sumber: XBRL company facts SEC (`data.sec.gov/api/xbrl/companyfacts/`),
  daftar submissions (10-Q/10-K terbaru + 8-K item 2.02 terbaru),
  press release (exhibit EX-99.1). Butuh SEC User-Agent (nama + email
  user); tanpa itu, jangan panggil SEC.
- Tabel: revenue, margin kotor/operasi/bersih, net income, EPS dilusian,
  per kuartal vs kuartal yang sama tahun lalu + TTM. Q4 adalah turunan
  (10-K setahun − 3 kuartal) dan ditandai "derived"; EPS turunan adalah
  perkiraan. Perusahaan tidak mengajukan 10-Q Q4.
- Flag one-off: net income > operating income = ada keuntungan di luar
  bisnis (mark investasi, pajak). Bank/asuransi tidak punya gross margin:
  kosong, bukan nol. Bila facts API tertinggal dari 10-Q terbaru, baca
  10-Q-nya langsung sebelum merangkum.
- Transkrip earnings call: tidak diambil otomatis — bila user menempelnya,
  rangkum apa yang berubah menurut manajemen (guidance, margin, demand,
  yang tidak dijawab). Tanggal laporan berikutnya tidak ada di data SEC —
  cari di headline news / halaman IR perusahaan, sebutkan sumbernya.
- Tidak pernah menyebut saham murah/mahal/beli/jual. Tidak pernah
  mengarang angka atau memperkirakan kuartal yang tak bisa diturunkan.

## 11. Pelosi — transaksi Kongres AS (STOCK Act)

- Sumber: indeks PTR House Clerk per tahun
  (`disclosures-clerk.house.gov/public_disc/financial-pdfs/<YEAR>FD.zip`)
  + PDF tiap PTR (`ptr-pdfs/<YEAR>/<DocID>.pdf`). Indeks dibangun ulang
  ±1×/hari — cek tiap jam pada hari kerja sudah cukup.
- Aturan: kutip filing (DocID + tautan), bukan tracker pihak ketiga
  (bisa meleset tanggalnya). **Jumlah SELALU rentang**
  ("$1.000.001 - $5.000.000", bukan "$3 juta"). Pemilik: SP = pasangan,
  JT = bersama, DC = anak tanggungan, kosong = anggota itu sendiri.
  Sebutkan selisih hari trade→filing; >45 hari = terlambat.
  Opsi adalah opsi: call dengan strike + expiry BUKAN pembelian saham;
  baca kontrak/strike/expiry, tandai exercise.
- Selalu katakan: PTR jatuh tempo ≤30 hari setelah anggota tahu trade
  dan ≤45 hari setelah trade — saat bisa dibaca, trade sudah berhari-
  hari/minggu berlalu. Bukan inside information. Disclosure adalah
  alasan melihat chart, bukan setup — trade diputuskan scanner/entry,
  saham saja (`allow_options: false`), sizing + risk + broker seperti
  biasa.
- Senat (`efdsearch.senate.gov`): situs meminta user menyetujui batasan
  hukum sebelum mencari — persetujuan itu milik user; JANGAN klik atau
  mengotomasi. User mencari sendiri di browser, menempel tabel/
  screenshot, lalu Muse menulisnya dengan format yang sama + tautan
  laporan + caveat 45 hari.
- Tidak pernah menyiratkan anggota punya inside information atau
  menyalin politisi mengalahkan pasar. Tidak ada klaim return. Tidak
  pernah menyalin trade opsi.
