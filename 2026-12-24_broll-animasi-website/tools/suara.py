"""Jelaskan suara yang sudah dibuang bunyi belakang: padankan warna suara dengan rakaman rujukan yang bersih, ratakan suku kata perlahan.
python3 suara.py <bersih.wav> <rujukan.mp3> <keluar.wav> <mula> <tamat>"""
import sys, numpy as np, librosa, soundfile as sf
from scipy.signal import butter, sosfiltfilt, firwin2, fftconvolve
IN, RU, OUT, a, b = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5]); sr = 48000
y, _ = librosa.load(IN, sr=sr); y = y[int(a * sr):int(b * sr)].copy(); r, _ = librosa.load(RU, sr=sr)
hp = butter(3, 90, 'hp', fs=sr, output='sos'); y = sosfiltfilt(hp, y); r = sosfiltfilt(hp, r); F = np.geomspace(100, 14000, 40)
def warna(x):                                      # spektrum purata bingkai bersuara, licin 1/2 oktaf
    Z = np.abs(librosa.stft(x, n_fft=4096, hop_length=512)) ** 2; e = Z.sum(0); Z = Z[:, e > e.max() * .02]; Z = Z / Z.sum(0); f = librosa.fft_frequencies(sr=sr, n_fft=4096); m = Z.mean(1); return np.array([10 * np.log10(m[(f >= c / 1.19) & (f <= c * 1.19)].mean() + 1e-14) for c in F])
d = warna(r) - warna(y); d -= np.interp(500, F, d); d = np.convolve(np.pad(d, 2, 'edge'), np.ones(5) / 5, 'valid'); had = np.interp(F, [100, 300, 2000, 9000, 14000], [4, 4, 9, 13, 8]); g = np.clip(d * .85, -had, had); print('EQ dB:', {int(f): round(float(v), 1) for f, v in list(zip(F, g))[::4]})
h = firwin2(2049, np.r_[0, F, sr / 2] / (sr / 2), 10 ** (np.r_[g[0], g, g[-1]] / 20)); y = fftconvolve(y, h)[1024:1024 + len(y)]
def sampul(x, ms): w = int(ms / 1000 * sr); return np.sqrt(np.convolve(x ** 2, np.hanning(w) / np.hanning(w).sum(), 'same')) + 1e-6
e = 20 * np.log10(sampul(y, 90)); pk = np.percentile(e, 97); naik = np.clip((pk - 5 - e) * .62, 0, 12); naik[e < pk - 34] = 0; w = int(.05 * sr); naik = np.convolve(naik, np.hanning(w) / np.hanning(w).sum(), 'same'); y = y * 10 ** (naik / 20)
s = sosfiltfilt(butter(2, [4500, 11000], 'bp', fs=sr, output='sos'), y); es = 20 * np.log10(sampul(s, 12)); lim = 20 * np.log10(sampul(y, 90)).max() - 13; k = 10 ** (-np.clip(es - lim, 0, 9) / 20); y = y - s + s * k     # jinakkan bunyi "s"
y = y / np.abs(y).max(); y = np.tanh(1.5 * y) / np.tanh(1.5); n = int(.012 * sr); y[:n] *= np.linspace(0, 1, n); n = int(.08 * sr); y[-n:] *= np.linspace(1, 0, n) ** 2; sf.write(OUT, y * .9, sr, subtype='PCM_24')
q = lambda s, t: 20 * np.log10(np.sqrt((y[int((s - a) * sr):int((t - a) * sr)] ** 2).mean()) + 1e-9); print('aras: As %.0f  s %.0f  sala %.0f  mu %.0f  laik %.0f  kum %.0f' % (q(.7, .78), q(.8, .93), q(1.0, 1.6), q(1.72, 1.85), q(1.9, 2.2), q(2.36, 2.55)))
