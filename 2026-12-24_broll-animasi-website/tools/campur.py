"""Campur suara + lagu + kesan bunyi ikut beat. python3 campur.py <folder audio> <folder sfx> <suara.mp3> <keluar.wav>"""
import sys, numpy as np, librosa, soundfile as sf
from scipy.signal import butter, sosfilt
A, X, SU, OUT = sys.argv[1:5]; sr = 48000; B, D0 = .46154, 2.769; n = lambda k: D0 + k * B; tot = 29.05; L = int(tot * sr)
def muat(f): y, _ = librosa.load(f, sr=sr, mono=False); y = np.atleast_2d(y); return np.repeat(y, 2, 0) if y.shape[0] == 1 else y
F = {k: muat(f'{X}/{k}.mp3') for k in ['click-soft', 'impact-bass-1', 'impact-bass-2', 'key-press', 'ping', 'pop', 'riser', 'sparkle', 'whoosh-cinematic', 'whoosh-short', 'whoosh']}
F = {k: v / np.abs(v).max() for k, v in F.items()}; puncak = {k: np.argmax(np.abs(v).max(0) > .5) / sr for k, v in F.items()}
sfx = np.zeros((2, L))
def letak(nama, t, db, pan=0, puncakkan=True, laju=1, dur=None, akhir=False):
    s = F[nama]; p = puncak[nama]
    if laju != 1: s = np.stack([np.interp(np.arange(0, s.shape[1], laju), np.arange(s.shape[1]), c) for c in s]); p /= laju
    if akhir: s = s[:, -int(dur * sr):].copy(); s[:, :2400] *= np.linspace(0, 1, 2400); i = int((t - dur) * sr)
    else:
        i = int((t - (p if puncakkan else 0)) * sr)
        if dur: s = s[:, :int(dur * sr)].copy(); r = min(s.shape[1], int(.15 * sr)); s[:, -r:] *= np.linspace(1, 0, r)
    g = 10 ** (db / 20) * np.array([[min(1, 1 - pan)], [min(1, 1 + pan)]]); q = max(0, -i); s = s[:, q:]; i = max(0, i); s = s[:, :max(0, L - i)]; sfx[:, i:i + s.shape[1]] += s * g
# salam -> logo
letak('riser', n(0), -15, dur=2.2, akhir=True); letak('impact-bass-2', n(0), -7)
for k, p in [(1, .3), (2, -.4), (3, .4)]: letak('whoosh-short', n(k) - .12, -13, p); letak('impact-bass-1', n(k), -14, dur=.8)
letak('impact-bass-1', n(4), -9, dur=1.4); letak('whoosh-cinematic', n(4.9), -18, dur=2); letak('sparkle', n(5.6), -16)
# peralihan besar
for k, d in [(8, -9), (12, -10), (20, -10), (24, -13), (40, -10), (44, -9), (48.5, -11)]: letak('whoosh', n(k) - .05, d)
for k in (16, 32, 36): letak('whoosh', n(k), -12); letak('sparkle', n(k), -21)
for i in range(6): letak('pop', n(8.75 + i * .25), -19, (-1) ** i * .4, laju=.9 + .07 * i)
letak('impact-bass-1', n(12), -13, dur=1)
for k in (21, 22, 23): letak('whoosh-short', n(k), -14, (-1) ** k * .3)
# senyap -> laptop terbuka
letak('riser', n(28), -11, dur=1.75, akhir=True); letak('impact-bass-2', n(28), -5); letak('sparkle', n(28.4), -15)
# kereta keluar
for k, p in [(42, -.5), (42.5, .5), (43, 0)]: letak('whoosh', n(k) + .25, -8, p, laju=.85)
letak('impact-bass-1', n(42), -11, dur=1)
# taip alamat + klik
r = np.random.default_rng(4); N = 25
for i in range(N): letak('key-press', n(44.7) + (i + .5) / N * B * 2.5, -15 + r.uniform(-3, 1), r.uniform(-.25, .25), laju=r.uniform(.92, 1.12), dur=.2)
letak('pop', n(45.2) + .1, -14); letak('click-soft', n(48), -4); letak('ping', n(48) + .03, -15); letak('impact-bass-1', n(48), -12, dur=1)
# montaj + logo akhir
for i in range(7): letak('whoosh-short', n(48.5 + i / 2), -12, (-1) ** i * .45, laju=1 + .04 * i)
letak('riser', n(52), -13, dur=1.6, akhir=True); letak('impact-bass-2', n(52), -4); letak('sparkle', n(52) + .55, -12); letak('ping', n(52) + .95, -20)
# pena emas menulis: desir + percik, baris jatuh
letak('whoosh-short', .3, -20, .4); letak('whoosh-short', .95, -20, .1); letak('sparkle', 1.35, -20)
for t, p in [(.42, .4), (.62, .15), (.86, -.05), (1.0, .2), (1.18, -.1), (1.3, -.3), (1.52, -.45)]: letak('pop', t, -25, p, laju=1.15)
# suara
v = muat(SU); v = sosfilt(butter(2, 85, 'hp', fs=sr, output='sos'), v); v /= np.abs(v).max(); suara = np.zeros((2, L)); t0 = .15; kk = np.argmax(np.abs(v).max(0) > .06); v = v[:, max(0, kk - int(.02 * sr)):]; i = int(t0 * sr); suara[:, i:i + v.shape[1]] = v
gema = np.zeros_like(suara)                                   # gema ruang ringkas supaya salam terasa megah
for d, g, c in [(.071, .16, 0), (.103, .15, 1), (.151, .12, 0), (.211, .10, 1), (.31, .07, 0), (.43, .05, 1)]: k = int(d * sr); gema[c, k:] += suara[c, :-k] * g; gema[1 - c, k:] += suara[1 - c, :-k] * g * .5
suara = suara + sosfilt(butter(1, 5200, 'lp', fs=sr, output='sos'), gema)
lagu, _ = librosa.load(f'{A}/lagu.wav', sr=sr, mono=False); lagu = lagu[:, :L]; lagu = np.pad(lagu, ((0, 0), (0, L - lagu.shape[1]))); lagu /= np.abs(lagu).max()
T = np.arange(L) / sr
naik = 10 ** (np.interp(T, [0, 1, 2, 2.6, 2.75], [21, 17, 8, 1, 0]) / 20); lagu = lagu * naik          # pembukaan lagu asal terlalu senyap
kr = librosa.feature.chroma_stft(y=lagu[:, int(3 * sr):int(13 * sr)].mean(0), sr=sr, n_fft=8192).mean(1); nada = int(np.argmax(kr)); hz = 32.703 * 2 ** (nada / 12); hz *= 1 if hz > 41 else 2
sampul = np.interp(T, [0, .12, 1.6, 2.45, 2.72, 2.76], [0, .5, .6, 1, .9, 0]); dg = sum(g * np.sin(2 * np.pi * hz * k * T + p) for k, g, p in [(1, .5, 0), (1.003, .3, 1), (2, .28, .4), (2.004, .2, 2), (3, .1, 1.2), (4, .05, .2)]) * (.8 + .2 * np.sin(2 * np.pi * 6.5 * T)); deng = np.stack([dg, np.roll(dg, 380)]) * sampul * .11
for k, d in [(-6, -13), (-4, -15), (-2, -13), (-1, -11)]: letak('impact-bass-1', max(.03, n(k)), d, dur=.5)
print('nada', librosa.midi_to_note(24 + nada), round(hz, 1), 'Hz')
e = np.abs(suara).max(0); w = int(.12 * sr); e = np.convolve(e, np.ones(w) / w, 'same'); tekan = 1 - .4 * np.clip(e / .12, 0, 1); w = int(.06 * sr); tekan = np.convolve(tekan, np.ones(w) / w, 'same'); tekan[int((n(0) - .05) * sr):] = 1
mix = (lagu * .8 + deng) * tekan + sfx * .5 + suara * .95; mix[:, -int(.35 * sr):] *= np.linspace(1, 0, int(.35 * sr)) ** 1.3
sf.write(OUT, mix.T, sr, subtype='FLOAT'); m = lambda x, a, b: 20 * np.log10(np.sqrt((x[:, int(a * sr):int(b * sr)] ** 2).mean()) + 1e-9)
print('RMS semasa salam: suara %.1f lagu %.1f sfx %.1f' % (m(suara, .2, 1.5), m((lagu * .8 + deng) * tekan, .2, 1.5), m(sfx * .5, .2, 1.5))); print('RMS drop: lagu %.1f sfx %.1f' % (m(lagu * .8, 3, 8), m(sfx * .5, 3, 8)), 'puncak campuran', np.abs(mix).max().round(2))
