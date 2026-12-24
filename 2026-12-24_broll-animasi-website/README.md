# B-roll animasi: website Salam Automobile

Dua video 3D animasi penuh, 29 saat, 30 fps.

| Fail | Nisbah | Saiz |
|---|---|---|
| `salam-broll-menegak-9x16.mp4` | 9:16 | 1080 x 1920 |
| `salam-broll-melintang-16x9.mp4` | 16:9 | 1920 x 1080 |

Suara: "Assalamualaikum" sahaja, rakaman suara sendiri yang dibuang bunyi latar. Selebihnya lagu 130 BPM dan kesan bunyi, dipotong ikut beat.

Tulisan dalam video: setiap perkataan bermula huruf besar.

## Susunan (saat)

| Masa | Babak |
|---|---|
| 0 | السَّلَامُ عَلَيْكُمْ 3D, ditulis emas cair dari kanan ke kiri |
| 2.8 | Logo Salam Automobile dihentam masuk ikut beat, pusing 360 darjah |
| 6.5 | Showroom Digital, zum masuk huruf O |
| 8.3 | Telefon 3D: Pilih Kereta, Ikut Gaji Anda |
| 12.0 | Dinding telefon |
| 13.9 | Lagu senyap, laptop terbuka perlahan |
| 15.7 | Laptop 3D: Banding Varian, Kira Ansuran |
| 21.2 | Laptop dan telefon, kereta keluar dari skrin |
| 23.1 | Taip alamat website, klik |
| 25.2 | Potongan laju |
| 26.8 | Logo penutup dan alamat website |

## Kod

- `src/enjin.js` enjin (cahaya, blur gerakan, teks 3D), `src/peranti.js` telefon dan laptop, `src/babak.js` semua babak dan masa.
- `tools/rakam.cjs` rakam website sebenar, `tools/aset.py` logo ke 3D, `tools/kereta.py` gambar kereta, `tools/lagu.py` susun lagu, `tools/suara.py` jelaskan rakaman suara, `tools/arab.py` tulisan Arab ke bentuk 3D (fon Scheherazade New Bold), `tools/campur.py` campur bunyi, `tools/render.cjs` render bingkai.

Skrin dalam video ialah rakaman website sebenar pada 24 Disember 2026. Kalau harga berubah, rakam semula dan render semula.
Rakaman skrin, lagu asal dan rakaman suara mentah tidak disimpan di sini.
