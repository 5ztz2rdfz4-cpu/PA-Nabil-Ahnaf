# Salam City dan Salam Airlines

Visualisasi konsep. Semua gambar, livery dan bandar di sini rekaan, belum wujud.

| Folder | Isi |
|---|---|
| `video/` | `salam-airlines-app-16x9.mp4` dan `salam-airlines-app-9x16.mp4` (45.6 saat, 60 fps, lagu dan bunyi sahaja), `salam-city.mp4` (70 saat), `salam-airlines.mp4` (31 saat) |
| `pdf/` | Buku livery Salam Airlines, 15 muka surat |
| `livery/` | 8 livery istimewa (Warisan Melayu ada 2 versi), 6 livery standard, 3 gambar pesawat |
| `logo/` | Logo kedua-dua jenama, SVG dan PNG, latar cerah dan gelap |
| `bandar/` | Gambar setiap kawasan dan pelan induk Salam City |
| `rujukan/`, `tools/` | Bahan rujukan dan skrip untuk bina semula |

Tagline: **Salam Airlines, Fly With Faith** · **Salam City, Live With Barakah**

Lokasi Salam City: Labu, Negeri Sembilan.

## Video gaya app (HyperFrames)

Sumber dalam `tools/app/`: satu skrip `assets/film.js` untuk dua susun atur, `h/index.html` (16:9) dan `v/index.html` (9:16). Bina semula:

```
cd tools/app && sh bina.sh
```

Semua gerakan pesawat dianimasi daripada gambar livery, tiada klip video AI. Koleksi: Musafir (Visit Malaysia, Hajj & Umrah), Warisan Melayu (Merah Kesuma, Hitam Pusaka), Palestine (Free Palestine, From The River To The Sea), Salam Family (Salam City, Salam Automobile).

Jarak dan masa Salam City ke Jeddah ialah anggaran (jarak bulatan besar dari Labu).

Bunyi pesawat sebenar, semua CC0, daripada set FSD50K (Freesound): 251961, 251962, 251964, 262753, 242951, 235956, 401255 dan 88787.
