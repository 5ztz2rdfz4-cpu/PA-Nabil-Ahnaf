"""Gambar kereta laman -> PNG dengan warna tepi dilebarkan (tiada garis gelap bila dikecilkan). guna: python3 kereta.py <assets/car> <keluar>"""
import sys, os, numpy as np; from PIL import Image; from scipy import ndimage as nd
A, O = sys.argv[1:3]; os.makedirs(O, exist_ok=True)
for n in 's70rs-snow-white x50-teal-bayou-green saga-ruby-red myvi-electric-blue alza-vintage-brown x70-marine-blue ativa-pearl-delima-red emas7-turquoise-green axia-coral-blue x90-quartz-black x50-armour-silver'.split():
    im = Image.open(f'{A}/{n}.webp').convert('RGBA'); a = np.array(im); m = a[..., 3] < 200; i = nd.distance_transform_edt(m, return_distances=False, return_indices=True); a[..., :3] = a[..., :3][tuple(i)]; b = Image.fromarray(a).crop(im.getbbox()); b.save(f'{O}/{n}.png'); print(n, im.size, b.size)
