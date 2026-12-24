# Model 3D A350 Salam Airlines

Model A350 dengan 9 livery penuh (asas dan 8 istimewa), boleh dirender dari mana-mana sudut dengan Blender (modul Python `bpy`, enjin Cycles).

- `plane.py`: bina pesawat, langit, lampu dan kamera. `ref.py f hero merah ...` hasilkan gambar 9:16 setiap sudut.
- `skin/`: balutan badan penuh setiap livery. `liv/`: ekor dan enjin. `tx/`: bentuk pesawat.
- Laluan fail dalam skrip merujuk folder kerja asal, jadi tukar `B` di atas `plane.py` sebelum guna.
- Langit HDRI (CC0) diambil dari Hugging Face `leodriesch/open-hdri-1k`, tak disertakan di sini.

Kredit: bentuk asas "A350" oleh manilov.ap (Sketchfab, CC BY), diubah suai.
