# Membaca MASJAVAS Ultimate Bitcoin v67

Keadaan per 25 Des 2026 (verdict visual owner + paper record belum terbukti;
jangan mengklaim sebaliknya). Repo: github.com/masjavas7/masjavas-ultimate-btc.

## Tampilan yang disepakati owner

- Tabel 2 kolom vertikal sempit di kanan (±28% lebar), 14 baris utuh,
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
3. **Breakout** — satu vonis: SAH / LEMAH / DITOLAK / GAGAL / BELUM, nama
   level + harga + jam tutup + volume tutup. Tembus lemah tidak naik kelas.
4. **Risiko** — sinkron keputusan: rencana tahap, gagal di mana, target
   tembok berikut, qty, risiko uang. Baris risiko yang tak sinkron dengan
   keputusan = cacat, laporkan, jangan dibaca sebagai rencana.
5. **Volume** — rasio vs MA20/MA50; <0,5× chop, ≥1,0× tembus kredibel,
   ≥1,5× kuat, klimaks ≥2,5×. **Kapitulasi/Euforia x/5** — ≥4/5 di zona
   SIAP baru berarti lelah; di bawah itu tanda belum muncul.
6. Rainbow belum terpasang di indikator; konteks siklus dibaca terpisah
   1D/1W saja, versi band disebut, bukan pemicu.

## Batas bukti

Backtest v50 (1.200 bar, fee 0,04%, slippage 100 tick): 4H 42 trade
+9,67% PF 1,51 DD 5,00%; 1D 52 trade +8,04% PF 1,408 DD 4,81%.
Sampel kecil, historis, logika sebelum tangga entry v66/v67 — kutip hanya
dengan batas itu. Perbaikan indikator: backup dulu, poin dituju saja,
tes semua timeframe di permukaan owner, kembalikan layout seperti semula.
