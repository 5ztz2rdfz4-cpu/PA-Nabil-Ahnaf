"""Susun semula lagu (130 BPM): intro 6 beat + drop 24 beat + senyap 4 beat + drop kedua 24 beat + hentakan akhir. Keluar: lagu.wav, kick.json"""
import sys, json, numpy as np, soundfile as sf, librosa
SRC, OUT = sys.argv[1:3]; y, sr = librosa.load(SRC, sr=48000, mono=False); m = y.mean(0)
def tepat(t):                                     # masa sebenar transien kick di sekitar t
    a = int((t - .06) * sr); s = m[a:a + int(.12 * sr)]; e = np.convolve(np.abs(np.diff(s, prepend=0)), np.ones(96) / 96, 'same'); return (a + np.argmax(e > .35 * e.max())) / sr
k0, br, d2, k5, akhir = [tepat(t) for t in (3.692, 18.46, 20.308, 31.385, 35.077)]; b = (tepat(16.615) - k0) / 28; print('kick', k0, br, d2, k5, akhir, 'BPM', 60 / b)
akhir = k5 + 8 * b; print('akhir', akhir)
B, D0 = .46154, 2.769; tot = 29.05; out = np.zeros((2, int(tot * sr))); pre = .006
def letak(dst, src, dur, f=.006):
    n = int((dur + f) * sr); s = y[:, int((src - pre) * sr):][:, :n].copy(); r = int(f * sr); s[:, :r] *= np.linspace(0, 1, r); s[:, -r:] *= np.linspace(1, 0, r); i = int(round((dst - pre) * sr)); q = max(0, -i); s = s[:, q:]; i = max(0, i); s = s[:, :out.shape[1] - i]; out[:, i:i + s.shape[1]] += s
letak(0.006, k0 - D0 + .006, D0 - .006); letak(D0, k0, 24 * B); letak(D0 + 24 * B, br if abs(br - k0 - 32 * b) < .05 else k0 + 32 * b, 4 * B); letak(D0 + 28 * B, d2, 16 * B); letak(D0 + 44 * B, k5, 8 * B); letak(D0 + 52 * B, akhir, 3.6)
n = int(.5 * sr); out[:, -n:] *= np.linspace(1, 0, n) ** 1.5; sf.write(f'{OUT}/lagu.wav', out.T, sr)
x = librosa.resample(out.mean(0), orig_sr=sr, target_sr=22050); Z = np.abs(librosa.stft(x, n_fft=1024, hop_length=128)); fr = librosa.fft_frequencies(sr=22050, n_fft=1024); e = np.maximum(0, np.diff(Z[(fr > 30) & (fr < 130)].sum(0))); pk = librosa.util.peak_pick(e, pre_max=20, post_max=20, pre_avg=40, post_avg=40, delta=25, wait=30); T = [round(float(p * 128 / 22050), 3) for p in pk]; json.dump(T, open(f'{OUT}/kick.json', 'w')); print(len(T), T)
print('sisihan grid (ms):', [round(((t - D0) / B - round((t - D0) / B)) * B * 1000) for t in T if t > 2.7][:40])
