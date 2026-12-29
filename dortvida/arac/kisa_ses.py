"""osl_kosu ve osl_sarkac sesi. python dortvida/arac/kisa_ses.py <kosu|sarkac> <çıktı.wav>"""
import json, os, sys, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
ad = sys.argv[1]; c = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f'../../iso/sahneler/osl_{ad}.json'), encoding='utf-8')); SR = 48000; S = c['sure']; n = int(S * SR); y = np.zeros((n, 2)); r = np.random.default_rng(1)
def koy(t, s, k=1., p=0.):
    i = int(t * SR); s = s[:max(0, n - i)]; y[i:i + len(s), 0] += s * k * np.sqrt((1 - p) / 2); y[i:i + len(s), 1] += s * k * np.sqrt((1 + p) / 2)
def nota(f, d=.6, k=8): t = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t * 22)) * np.exp(-t * k) * np.minimum(1, t / .003)
if ad == 'kosu':
    for i, son in enumerate((1.534, 1.015, .946)):
        d = son / c['agir']; m = int(d * SR); u = np.arange(m) / m; z = sosfiltfilt(butter(2, (180 + 60 * i, 1100 + 300 * i), 'band', fs=SR, output='sos'), r.normal(size=m)); koy(0, z * np.minimum(1, u * 6) * (.4 + .6 * np.sin(np.pi * np.minimum(1, u * 1.1))) * (1 + .4 * np.sin(2 * np.pi * np.cumsum(5 + 9 * u) / SR)), .16, (i - 1) * .5); koy(d, nota((523, 659, 784)[i], 1.2, 4), .5, (i - 1) * .4); koy(d, nota(180, .1, 40), .5)
    koy(1.534 / c['agir'] + .3, nota(1046, 1.4, 3), .35)
else:
    G = [196, 220, 261.6, 293.7, 329.6, 392, 440, 523.3, 587.3, 659.3, 784, 880, 1046.5]
    for i in range(13):
        tur = c['yanlisTur'] if i == c['yanlis'] else 8 + i
        for q in range(2 * tur): koy((q + .5) * S / tur / 2, nota(G[i] * (1.06 if i == c['yanlis'] else 1), .5, 9), .13 if i != c['yanlis'] else .2, (i / 6 - 1) * .5)
y = np.tanh(y * min(3, .9 / abs(y).max())); wavfile.write(sys.argv[2], SR, (y * 32767).astype('<i2')); print(ad, 'tepe', abs(y).max().round(2))
