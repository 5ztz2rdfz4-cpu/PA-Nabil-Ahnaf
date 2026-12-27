"""Padankan lagu dengan video: cari grid beat & drop, susun intro/badan/penutup, tambah kesan bunyi.
Guna: python muzik.py <a|b|c> <lagu.wav> <folder sfx> <keluar.wav> [masa_drop_dalam_lagu]"""
import sys, json, os, numpy as np, soundfile as sf, librosa, subprocess, tempfile
from scipy.signal import butter, sosfiltfilt
key, src, sfx, out = sys.argv[1:5]; forced = float(sys.argv[5]) if len(sys.argv) > 5 else None
M = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'masa.json')))[key]; SR = 48000; bt = M['beat']; DROP = M['drop']; DUR = M['dur']
END0 = {'a': 44, 'b': 53, 'c': 50}[key]; CUT = {'a': [4, 8, 12, 16, 19, 27, 37, 44], 'b': [4, 8, 16, 25, 28, 37, 49, 53], 'c': [8, 14, 20, 30, 44, 50]}[key]; CLICK = {'a': 40.1, 'b': 51.9, 'c': None}[key]
ld = lambda p: librosa.load(p, sr=SR, mono=False)[0]
y = ld(src); y = y if y.ndim == 2 else np.stack([y, y])
def low(x, f=150): return sosfiltfilt(butter(4, f, 'low', fs=SR, output='sos'), x)
def grid(y):
    env = librosa.onset.onset_strength(y=librosa.resample(y.mean(0), orig_sr=SR, target_sr=24000), sr=24000, hop_length=120); env = env / (env.std() + 1e-9); fps = 200.; best = (-1e9, 0, 0)
    for b in np.arange(bt * .94, bt * 1.06, bt * .0005):
        n = int(len(env) / fps / b) - 1; k = np.arange(n) * b
        for ph in np.arange(0, b, .01):
            s = env[np.minimum(((k + ph) * fps).astype(int), len(env) - 1)].mean()
            if s > best[0]: best = (s, b, ph)
    return best
s, b, ph = grid(y); print(f'beat lagu {60/b:.2f} BPM (sasaran {60/bt:.2f}), fasa {ph:.3f}, skor {s:.2f}')
if abs(b / bt - 1) > .0008:
    t = tempfile.mktemp('.wav'); sf.write(t, y.T, SR); t2 = tempfile.mktemp('.wav'); subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', t, '-af', f'atempo={b/bt:.6f}', t2]); y = ld(t2); s, b, ph = grid(y); print(f'  selepas laras: {60/b:.2f} BPM fasa {ph:.3f}')
n = int((y.shape[1] / SR - ph) / bt); lo = low(y.mean(0)); e = np.array([np.sqrt((lo[int((ph + i * bt) * SR):int((ph + (i + 1) * bt) * SR)] ** 2).mean()) for i in range(n)]); full = np.array([np.sqrt((y[:, int((ph + i * bt) * SR):int((ph + (i + 1) * bt) * SR)] ** 2).mean()) for i in range(n)])
rise = [e[i:i + 8].mean() - e[max(0, i - 4):i].mean() if 4 <= i < n - 24 else -9 for i in range(n)]; d = int(np.argmax(rise)) if forced is None else int(round((forced - ph) / bt)); print('drop pada beat', d, f'= {ph + d * bt:.2f}s dari', n, 'beat'); print('bass/beat', ' '.join(f'{v*100:.0f}' for v in e)); print('penuh/beat', ' '.join(f'{v*100:.0f}' for v in full))
N = int(DUR * SR); mix = np.zeros((2, N + SR)); at = lambda k: int(round((ph + k * bt) * SR)); FD = int(.012 * SR)
def put(seg, t, g=1):
    i = int(round(t * SR)); a = 0
    if i < 0: a = -i; i = 0
    m = min(seg.shape[1] - a, mix.shape[1] - i)
    if m > 0: mix[:, i:i + m] += seg[:, a:a + m] * g
def cut(k0, k1):
    a = max(0, at(k0) - FD); z = y[:, a:at(k1) + FD].copy(); r = np.linspace(0, 1, 2 * FD); z[:, :2 * FD] *= r; z[:, -2 * FD:] *= r[::-1]; return z
need = int(round(DROP / bt))
if d >= need: put(cut(d - need, d), -FD / SR)
else:  # intro tiruan: badan lagu ditapis, terbuka perlahan
    z = cut(d, d + need); lp = np.stack([low(c, 350) for c in z]); w = np.linspace(0, .5, z.shape[1]) ** 1.5; put(lp * (.8 - w) + z * w, -FD / SR)
body = n - d; want = int(np.ceil((DUR - DROP) / bt)); pos = 0
while pos < want:
    L = min(want - pos, (body // 4) * 4 if want - pos > body else want - pos); st = d if pos == 0 or body - 16 < 16 else d + 16 if body - 16 >= want - pos else d; L = min(L, n - st); put(cut(st, st + L), DROP + pos * bt - FD / SR); print('  sambung', pos, '->', pos + L, 'dari beat', st); pos += L
mix = mix[:, :N]; mix /= np.sqrt((mix ** 2).mean()) / .16
fx = {f: ld(f'{sfx}/{f}.mp3') for f in ['impact-bass-1', 'impact-bass-2', 'riser', 'whoosh', 'whoosh-cinematic', 'sparkle', 'click-soft']}; fx = {k: (v if v.ndim == 2 else np.stack([v, v])) / abs(v).max() for k, v in fx.items()}
r = fx['riser']; L = int(DROP * .9 * SR); put(r[:, -L:] * np.linspace(0, 1, L) ** 1.4, DROP - L / SR, .30); put(fx['impact-bass-1'], DROP, .5)
for c in CUT[:-1]: put(fx['whoosh'], DROP + c * bt - .3, .28)
t1 = DROP + END0 * bt; L = int(3 * bt * SR); put(r[:, -L:] * np.linspace(0, 1, L) ** 1.4, t1 - L / SR, .24); put(fx['impact-bass-2'], t1, .5); put(fx['sparkle'], t1 + .35, .22)
if CLICK: put(fx['click-soft'], DROP + CLICK * bt, .5)
L = int(.35 * SR); mix = mix[:, :N]; mix[:, -L:] *= np.linspace(1, 0, L) ** 1.5; mix = np.tanh(mix * 1.25) / np.tanh(1.25) * .9
t = tempfile.mktemp('.wav'); sf.write(t, mix.T, SR); subprocess.check_call(['ffmpeg', '-v', 'error', '-y', '-i', t, '-af', 'loudnorm=I=-14:TP=-1.2:LRA=9', '-ar', '48000', out]); print('siap', out)
