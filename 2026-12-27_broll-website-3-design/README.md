# B-roll Salam Automobile: 4 design, 9:16 dan 16:9

| Fail | Gaya | Ending |
|---|---|---|
| `renders/A-kinetik-*` | Warna rata, huruf besar berubah lebar, lumba kereta, corak jalan | Papan flip ala lapangan terbang |
| `renders/B-cahaya-*` | Jalur cahaya neon, showroom gelap, laptop 3D | Papan neon: cahaya lukis logo |
| `renders/C-pintu-*` | Merah & emas, dinding kad, jubin bercantum jadi kereta, telefon 3D, pintu showroom | Tag kunci gergasi berpusing |
| `renders/D-terbang-*` | Satu kamera terbang rapat atas telefon gergasi, UI timbul 3D, kanta + cursor, peta Semenanjung | Logo 3D rasmi, link ditaip dalam bar, notifikasi |

- Tiada suara, tiada salam pembuka. CTA: `salamautomobile.github.io` + "Klik Link Di Bio".
- Skrin website dirakam dari laman sebenar (versi 20261226165308). Gambar serahan dari laman yang sama (plat sudah dikaburkan).
- Muzik: dijana sendiri dengan ACE-Step 1.5 (lesen MIT), satu lagu lain bagi setiap design.

## Bina semula
1. `python3 tools/aset.py <folder repo website>` untuk aset; bingkai skrin website masuk ke `src/assets/web/{m,d}/<babak>/NNN.jpg` (tidak disimpan dalam git kerana besar).
2. `node tools/lihat.cjs b 9x16 b10,b30 keluar.jpg` untuk pratonton (`bN` = beat ke-N selepas drop).
3. `node tools/render.cjs b 9x16 30 keluar.mp4` untuk render senyap, kemudian gabung dengan `muzik/<design>.m4a`.

Masa beat/drop setiap design: `tools/masa.json`.

**Liputan:** Semenanjung Malaysia sahaja. Jangan tulis "seluruh Malaysia", Sabah atau Sarawak.
