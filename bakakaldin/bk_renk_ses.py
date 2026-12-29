"""bk_renk sesi: anlatım + bakış süresinde saniyede bir tahta tık + geçişte tek zil. python bakakaldin/bk_renk_ses.py <anlatım klasörü> <çıktı.wav>"""
import json, os, sys, numpy as np
from scipy.io import wavfile
c = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../iso/sahneler/bk_renk.json'), encoding='utf-8')); SR = 48000; n = int(c['sure'] * SR); y = np.zeros(n); r = np.random.default_rng(2)
def koy(t, s): i = int(t * SR); s = s[:n - i]; y[i:i + len(s)] += s
def nota(f, d, k): t = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * f * t) + .4 * np.sin(2 * np.pi * f * 2.76 * t) * np.exp(-t * 9)) * np.exp(-t * k) * np.minimum(1, t / .003)
S = [wavfile.read(f'{sys.argv[1]}/bk_renk_{i}.wav')[1].astype(float) for i in range(len(c['anlat']))]; k = .12 / np.sqrt(np.mean(np.concatenate(S) ** 2))
for t, s in zip(c['anlat'], S): koy(t, s * k)
a, b = c['bak']; i = 0
while a + i < b - .2: koy(a + i, .10 * nota(330 if i % 4 else 440, .2, 26)); i += 1
t = np.arange(int((b - a) * SR)) / SR; koy(a, .022 * (np.sin(2 * np.pi * 110 * t) + np.sin(2 * np.pi * 165.4 * t)) * np.minimum(1, t / 2) * np.minimum(1, (b - a - t) / .3))
koy(b, .22 * nota(659.25, 1.8, 3)); koy(b + .02, .14 * nota(987.77, 1.8, 3)); koy(c['kanit'], .12 * nota(523.25, .6, 9))
y *= min(1.6, .88 / abs(y).max()); wavfile.write(sys.argv[2], SR, (y * 32767).astype('<i2')); print('tepe', abs(y).max().round(2))
