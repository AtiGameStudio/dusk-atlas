"""Kısa Bakakaldın Short'larının sesi. python bakakaldin/bk_kisa_ses.py <yumurta|kasa|ilan|golge|dolmus|salyangoz|el> <çıktı.wav> [anlatım klasörü]"""
import json, os, sys, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
ad = sys.argv[1]; K = os.path.dirname(os.path.abspath(__file__)); Y = f'{K}/../iso/sahneler/bk_{ad}.json'; c = json.load(open(Y, encoding='utf-8')); SR = 48000; r = np.random.default_rng(3); anlat = []
if ad == 'salyangoz':
    D = [wavfile.read(f'{sys.argv[3]}/bk_salyangoz_{i}.wav')[1].astype(float) for i in range(5)]; d = [len(x) / SR for x in D]; t = [.15, .15 + d[0] + .3]; t.append(t[1] + d[1] + .7); t.append(t[2] + d[2] + .6); t.append(t[3] + d[3] + .5)
    c['anlat'] = [round(x, 2) for x in t]; c['cekil'] = [round(t[2] + .5, 2), round(t[4] + d[4] - 1.2, 2)]; c['sure'] = round((t[4] + d[4] + .35) * 30) / 30; json.dump(c, open(Y, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); anlat = list(zip(t, D))
S = c['sure']; n = int(S * SR); y = np.zeros(n); T = lambda d: np.arange(int(d * SR)) / SR; sz = lambda x, b, k: sosfiltfilt(butter(2, b, k, fs=SR, output='sos'), x); gur = lambda d: r.normal(size=int(d * SR))
def koy(t, s, k=1.):
    i = int(t * SR); s = s[:max(0, n - i)]; y[i:i + len(s)] += s * k
def nota(f, d=.3, k=12, h=2.76): t = T(d); return (np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * f * h * t) * np.exp(-t * 14)) * np.exp(-t * k) * np.minimum(1, t / .003)
def tik(f=1800): t = T(.05); return np.sin(2 * np.pi * f * t) * np.exp(-t * 110) + .4 * r.normal(size=len(t)) * np.exp(-t * 260)
def cevrim(b, k): f = np.fft.rfft(r.normal(size=n)); q = np.fft.rfftfreq(n, 1 / SR); f[(q < b[0]) | (q > b[1])] = 0; x = np.fft.irfft(f / np.maximum(q, 60) ** .5, n); return x / x.std() * k   # başa sarınca dikişsiz
if ad == 'yumurta':
    P = c['pat']; t = np.arange(n) / SR; a = np.where(t < P, 1, 0) + np.clip((t - c['sil']) / .6, 0, 1); y += (.05 * np.sin(2 * np.pi * 100 * t) + .03 * np.sin(2 * np.pi * 200 * t) + cevrim((80, 600), .015)) * a
    for i in range(int(P)): koy(i, nota(880, .12, 40), .22)
    q = 5.
    while q < P - .1: koy(q, np.sin(2 * np.pi * (260 + 900 * T(.06)) * T(.06)) * np.exp(-T(.06) * 50), .12 + .03 * (q - 5)); q += .42 - .3 * (q - 5) / 5
    koy(P, sz(gur(.5), 2600, 'low') * np.exp(-T(.5) * 13), 1.1); koy(P, np.sin(2 * np.pi * 70 * T(.4)) * np.exp(-T(.4) * 12), .9); [koy(P + .5 + i * .28, nota(1318, .5, 7), .22) for i in range(3)]
elif ad == 'kasa':
    y += cevrim((60, 300), .02); a = 2 * np.pi / S; yer = lambda t: np.sin(a * t * 2) * 2.2 + a * t; u = np.floor(np.array([yer(k / 200) for k in range(int(S * 200))]) / (2 * np.pi / 40)); [koy(k / 200, tik(1500 + r.random() * 500), .3) for k in range(1, len(u)) if u[k] != u[k - 1]]
    koy(c['ac'] - .03, sz(gur(.18), 900, 'low') * np.exp(-T(.18) * 25), 1.4); koy(c['ac'], nota(1760, .7, 6), .2); koy(c['ac'] + .1, sz(gur(.25), 500, 'low') * np.exp(-T(.25) * 18), 2.)
elif ad == 'ilan':
    t = np.arange(n) / SR; y += cevrim((50, 400), .03) + .02 * np.sin(2 * np.pi * 75 * t) * (t < c['bul']); [koy(i, nota(523 if i < 5 else 659, .25, 16), .2) for i in range(c['bul'])]; koy(c['bul'], nota(1046, 1.2, 3), .3); koy(c['bul'] + .25, nota(784, 1.2, 3), .25); [koy(c['bul'] + q, sz(gur(.34), (1500, 6000), 'band') * np.sin(np.pi * T(.34) / .34), .25) for q in (0, .45)]
elif ad == 'golge':
    M = [262, 330, 392, 523, 392, 330]; [koy(i * .25, nota(M[i % 6] * (1 if (i // 12) % 2 == 0 else 1.122), .4, 9, 4), .15) for i in range(int(S * 4))]; [koy(i * 3, nota(131, .8, 5, 2), .25) for i in range(4)]; koy(c['sil'], sz(gur(.5), (800, 5000), 'band') * np.sin(np.pi * T(.5) / .5) ** 2, .3); koy(c['iz'], nota(1046, .8, 5), .25)
elif ad == 'el':
    t = np.arange(n) / SR; C = c['cek']; kor = 1 - np.clip((t - C) / .3, 0, 1) + np.clip((t - c['kapan']) / .5, 0, 1); w = lambda f: 2 * np.pi * round(f * S) / S * t
    y += kor * (.07 * np.sin(w(55)) * (1 + .4 * np.sin(w(.31))) + .05 * np.sin(w(110)) + .035 * np.sin(w(116.5)) + .02 * np.sin(w(220)) + cevrim((60, 500), .03))
    for q in np.arange(.1, C - .2, .62): [koy(q + z, np.sin(2 * np.pi * (52 + 40 * np.exp(-T(.22) * 30)) * T(.22)) * np.exp(-T(.22) * 18), g) for z, g in ((0, .5), (.2, .32))]
    for i, a in enumerate(c['isir']):
        if a < C:
            u = T(1.); f = 70 - 22 * u + 7 * np.sin(2 * np.pi * 23 * u); ph = np.cumsum(f) / SR; h = sum(np.sin(2 * np.pi * ph * k + k * k) / k ** .7 for k in range(1, 16)) * (1 + .5 * np.sin(2 * np.pi * 31 * u)) + gur(1.) * .8
            koy(a - .06, sz(h, (90, 1500), 'band') * np.minimum(1, u / .07) * np.exp(-u * 3.4), .2)
        else: u = T(.17); f = 900 + 1100 * np.sin(np.pi * u / .17); koy(a, (np.sin(2 * np.pi * np.cumsum(f) / SR) + .3 * np.sin(4 * np.pi * np.cumsum(f) / SR)) * np.sin(np.pi * u / .17) ** .6, .2)
    M = [523, 0, 659, 784, 0, 659, 880, 784, 659, 0, 587, 659, 523, 0, 392, 440, 523]; [koy(C + .1 + i * .25, nota(m, .35, 11, 3.9), .2) for i, m in enumerate(M) if m]; [koy(C + .1 + i * .5, nota(131 if i % 4 < 2 else 98, .4, 8, 2), .22) for i in range(9)]
elif ad == 'dolmus':
    KK = 2.6; t = np.arange(n) / SR; f = np.full(n, 46.); B = len(c['durak']) * KK; g = np.full(n, .5)
    for i in range(len(c['durak'])): m = (t >= i * KK) & (t < i * KK + .7); u = (t[m] - i * KK) / .7; f[m] = 46 + 60 * np.sin(np.pi * u); g[m] = .5 + .5 * np.sin(np.pi * u)
    ph = np.cumsum(f) / SR; mot = sum(np.sin(2 * np.pi * ph * k + k) / k for k in range(1, 9)); y += sz(mot, 700, 'low') * g * .07 + cevrim((200, 1200), .008)
    for i, (a, b) in enumerate(c['durak']):
        z = i * KK + .7; koy(z, sz(gur(.25), (1200, 6000), 'band') * np.exp(-T(.25) * 10), .35); [koy(z + .3 + k * .13, nota(392 - k * 30, .15, 25), .3) for k in range(a)]; [koy(z + .3 + (.85 if a else 0) + k * .12, nota(523 + k * 50, .15, 25), .3) for k in range(b)]
    koy(B, nota(330, .7, 5), .35); koy(c['cevap'], nota(784, 1., 4), .3); koy(c['cevap'] + .14, nota(1046, 1., 4), .3)
else:
    ses = np.concatenate([x for _, x in anlat]); k = .15 / np.sqrt(np.mean(ses ** 2)); t = np.arange(n) / SR; kal = cevrim((250, 2400), .03) * (1 + .5 * np.sin(2 * np.pi * t * 5 / S)); ol = np.exp(-((t - c['cekil'][0] - .4) / .7) ** 2); y += kal * (1 + 2.2 * ol + 1.5 * np.exp(-t / .8)); [koy(a, x, k) for a, x in anlat]; koy(0, sz(gur(.5), (2300, 3300), 'band') * (1 + np.sin(2 * np.pi * 32 * T(.5))) * np.exp(-T(.5) * 4), .3)
e = min(1.5 if ad != 'salyangoz' else 9, .85 / abs(y).max()); y = np.tanh(y * e); wavfile.write(sys.argv[2], SR, (y * 32767).astype('<i2')); print(ad, 'süre', S, 'tepe', round(float(abs(y).max()), 2), 'rms', round(float(np.sqrt((y ** 2).mean())), 3))
