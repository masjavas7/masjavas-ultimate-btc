# Sumber Data Day Trader + Batasan

## Sumber data (semua publik + gratis)

| Sumber | Dipakai untuk | Catatan |
|---|---|---|
| Yahoo Finance chart/spark endpoint (`query1`/`query2.finance.yahoo.com`) | Bar 5-menit/1-menit, close harian, quote terakhir | TIDAK RESMI: bisa lag, berubah, atau rate-limit. Bukan real-time, bukan tick-by-tick. Bila 429: tunggu 5 dtk, coba 1×, lalu host cadangan. Identifikasi diri secara sopan. |
| Yahoo Finance headline RSS (`feeds.finance.yahoo.com/rss/2.0/headline`) | Headline per ticker | 1 request per feed per ticker; jeda antar panggilan. |
| Nasdaq Trader Symbol Directory (`nasdaqtrader.com/dynamic/SymDir`) | Daftar universe (`nasdaqlisted.txt`, `otherlisted.txt`) | Unduh ±1×/minggu. |
| SEC EDGAR (`data.sec.gov`, `efts.sec.gov`) | Filing 8-K (Atom feed), XBRL company facts, submissions | WAJIB User-Agent berisi nama + email asli user (`sec_user_agent` / `SEC_USER_AGENT`); tanpa itu jangan panggil SEC. Batas SEC 10 req/detik — jaga jarak jauh dari itu. |
| House Clerk (`disclosures-clerk.house.gov`) | Indeks PTR tahunan + PDF PTR | Indeks dibangun ulang ±1×/hari; cek tiap jam hari kerja sudah cukup. |
| Stooq (`stooq.com/q/l/`) | Quote CSV cadangan | Sempat 404 (Okt 2026); parser cadangan saja. |

## Kalender NYSE (dari nyse.com, dibaca 13 Okt 2026)

- Sesi reguler 09:30–16:00 ET. Libur 2026: 1 Jan, 19 Jan, 16 Feb,
  3 Apr (Jumat Agung), 25 Mei, 19 Jun, 3 Jul, 7 Sep, 26 Nov, 25 Des.
  Early close 13:00: 27 Nov, 24 Des.
- Libur 2027: 1 Jan, 18 Jan, 15 Feb, 26 Mar (Jumat Agung), 31 Mei,
  18 Jun, 5 Jul, 6 Sep, 25 Nov, 24 Des. Early close 13:00: 26 Nov.
- Untuk tahun lain: nyatakan daftar libur tidak diketahui; jangan
  mengarang. DST dihitung sendiri (tidak bergantung zona waktu komputer).

## Konversi waktu (praktis, user di WIB)

- EST (Nov–Mar): WIB = ET + 12 jam. Buka 09:30 ET = 21:30 WIB;
  tutup 16:00 ET = 04:00 WIB (keesokan hari). Jendela entry
  09:45–15:30 ET = 21:45–03:30 WIB. Flat by 15:55 ET = 03:55 WIB.
- EDT (Mar–Nov): WIB = ET + 11 jam. Buka 09:30 ET = 20:30 WIB;
  tutup 16:00 ET = 03:00 WIB. Jendela entry 20:45–02:30 WIB.
  Flat by 15:55 ET = 02:55 WIB.
- Selalu sebutkan kedua zona waktu bila relevan dengan user.

## Etika pengambilan data

- Satu request per feed per ticker; jeda antar panggilan (0,3–0,5 dtk).
- Jangan pernah mengarang angka, cerita, kutipan, atau filing.
- Hasil parsial dinyatakan parsial ("diambil 4.980 dari 5.259 chart") —
  jangan dibulatkan jadi "seluruh pasar".
- Bila data tidak ada / gagal diambil, katakan itu + alasannya, dan
  jangan lanjutkan analisis seolah datanya ada.
- Bila ticker tidak punya berita, katakan tidak ada berita — jangan
  mengisi brief dengan karangan.
