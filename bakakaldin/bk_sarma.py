"""12 pencere 24 sarma. python bakakaldin/bk_sarma.py <ses klasörü> <çıktı.wav> : anlatıma göre iso/sahneler/bk_sarma.json zamanlarını kurar, sesi yazar"""
import json, os, re, sys, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
K = os.path.dirname(os.path.abspath(__file__)); Y = f"{K}/../iso/sahneler/bk_sarma"; SR = 48000; R = np.random.default_rng(11); C = sys.argv[1]
d = json.load(open(f"{C}/bk_sarma.json")); AL = json.loads(re.search(r"AL = (\[\[.*?\]\]);", open(Y + ".js", encoding="utf-8").read()).group(1)); AD, ON, TUR = 10.5, 3, 10; A = []
def soyle(i, t): A.append([round(t, 3), i]); return t + d[i]
t = soyle(0, .3); zoom = t + .1; t = soyle(1, t + .4); t = soyle(2, t + .35); t = soyle(3, t + .35); BAS = round(t + .5, 2); BIT = BAS + AD * TUR; kar = lambda k: BAS + k * AD + ON
soyle(4, BAS + 5 * AD + .3); t = soyle(5, BIT + .6); bos = BIT + .6 + d[5] * .55; t = soyle(6, t + .4) + 4.5
kam = [[0, "tencere", .01], [zoom, "genel", 2.2], [BIT + .1, "tencere", 1.3], [t - 4.3 - d[6], "genel", 1.4]]; tek = []; say = []; HZ = 1.6
def bak(i, no, k, son=.45, n="1"):  # daireyi yakından göster, çıktığı ânı oynat
    global t
    kam.append([round(t, 2), str(no), .7]); s0 = kar(k) - 1.1; b = t + max(d[i] + son, 2.6); tek.append([round(t, 2), round(b, 2), round(s0, 2)]); soyle(i, t + .25); t = b + .2; say.append([no, round(b - .8, 2), n])
bak(7, 3, 1); bak(8, 10, 2); bak(9, 4, 6); bak(10, 11, 8); bak(11, 5, 9)
kam.append([t, "genel", .9]); 
for j, no in enumerate([6, 1, 12, 9, 7, 2]): say.append([no, round(t + .5 + j * .22, 2), "1"])
t = soyle(12, t + .5) + .7; kam.append([t, "8", 1.1]); say8 = t; t = soyle(13, t + .4) + .6; yas = t; t = soyle(14, t + .1) + .7
a = t; kam += [[a, "8", .01], [round(a + d[15] * .42, 2), "merdiven", .9]]; soyle(15, t + .2); b = a + d[15] * .42; tek.append([round(a, 2), round(b, 2), round(kar(0) + .5, 2)]); tek.append([round(b, 2), round(a + d[15] + .9, 2), round(kar(1) + .9, 2), 1.15]); t = a + d[15] + 1
kam.append([t, "genel", .9]); say.append([8, round(t + .2, 2), "13"]); t2 = soyle(16, t + .2); dolu = t2 - .3; kam.append([round(t2 - 1.1, 2), "tencere", 1.5]); S = round((t2 + 1.6) * 30) / 30
cfg = {"sahne": "bk_sarma", "sure": S, "fps": 30, "buyut": "yumusak", "bas": BAS, "adim": AD, "on": ON, "tur": TUR, "kapak": round(zoom, 2), "tekHiz": HZ, "son": {"bos": round(bos, 2), "don": 9999, "dolu": round(dolu, 2), "yastik": round(yas, 2)},
 "gecen": [None, {"tip": "kedi", "r": 0, "y": 1}, {"tip": "kurye", "r": 2, "y": 1, "g": "#e8612c", "s": "#222"}, {"r": 0, "y": -1, "g": "#46506b", "s": "#ddd"}, None, {"tip": "kedi", "r": 2, "y": -1}, {"r": 1, "y": 1, "g": "#d69a2d", "s": "#5a2d1a"}, None, {"r": 2, "y": -1, "g": "#7a8f5b", "s": "#333"}, {"tip": "kedi", "r": 1, "y": 1}],
 "kam": kam, "tekrar": tek, "sayim": say, "yazi": [[A[3][0] + d[3] * .55, BAS + 2.6, "En çok kim yiyecek?"], [A[6][0], A[6][0] + d[6] + 4, "Durdur, daire numarasını yaz"], [A[14][0] + .5, A[14][0] + d[14] + .7, "yastık"]], "anlat": A}
json.dump(cfg, open(Y + ".json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
n = int(S * SR); an = np.zeros(n); y = np.zeros((n, 2)); T = lambda s: np.arange(int(s * SR)) / SR; sz = lambda x, b, k: sosfiltfilt(butter(2, b, k, fs=SR, output="sos"), x)
def koy(t0, s, k=1., p=0.):
    i = int(t0 * SR); s = s[:max(0, n - i)]
    if i >= 0: y[i:i + len(s), 0] += s * k * np.sqrt((1 - p) / 2); y[i:i + len(s), 1] += s * k * np.sqrt((1 + p) / 2)
for t0, i in A: x = wavfile.read(f"{C}/bk_sarma_{i}.wav")[1].astype(float); a = int(t0 * SR); x = x[:n - a]; an[a:a + len(x)] += x
an *= .13 / np.sqrt(np.mean(an[np.abs(an) > .01] ** 2)); z = np.arange(n) / SR
def tel(f, s=1.6): q = T(s); return sum(np.sin(2 * np.pi * f * h * q + h) * np.exp(-q * (1.8 + h * 1.1)) / h ** 1.3 for h in range(1, 9)) * np.minimum(1, q / .002)
tik = lambda: sz(R.normal(size=int(.07 * SR)), [900, 5000], "band") * np.exp(-T(.07) * 90)
adim = lambda: sz(R.normal(size=int(.12 * SR)), [90, 420], "band") * np.exp(-T(.12) * 45)
hart = lambda: sz(R.normal(size=int(.1 * SR)), [500, 2600], "band") * np.exp(-T(.1) * 38)
# ışık: tık + yanarken uğultu
for k in range(TUR): koy(BAS + k * AD, tik(), 1.3); koy(kar(k), tik(), 1.5)
koy(BIT, tik(), 1.6); yan = np.array([(q < BAS) or (q >= BIT) or ((q - BAS) % AD < ON) for q in np.arange(0, S + .1, .01)], float); yan = np.interp(z, np.arange(len(yan)) * .01, yan); y += ((.006 * np.sin(2 * np.pi * 100 * z) + .004 * np.sin(2 * np.pi * 200 * z)) * yan)[:, None]
for no, k in AL:  # adım ve çiğneme
    p = -.35 if (no - 1) % 4 < 2 else .35
    for j in range(5): koy(kar(k) + 1.1 + j * .3, adim(), .8, p); koy(kar(k) + 4.3 + j * .25, adim(), .7, p)
    for j in range(6): koy(kar(k) + 5.7 + j * .42, hart(), .3, p)
for k in range(1, TUR):
    for j in range(5): koy(kar(k) + 2.6 + j * .55 + R.random() * .1, hart(), .2, 0)
# yedi numaranın bağlaması: re kararlı küçük, özgün gezinti; içeride yokken susar
M = [0, 2, 3, 5, 3, 2, 0, -2, 0, 3, 5, 7, 5, 3, 2, 0]; q = 0; t0 = 0.
while t0 < S - 1:
    k7 = next(k for no, k in AL if no == 7); disar = kar(k7) + .5 < t0 < kar(k7) + 6; f = 293.7 * 2 ** (M[(q * (1 + (q // 32) % 2)) % 16] / 12)
    if not disar: koy(t0, tel(f), .035 * (1.25 if q % 4 == 0 else .8), .25); q % 4 == 0 and koy(t0, tel(146.8), .025, .25)
    t0 += .32 if q % 8 != 7 else .64; q += 1
tv = sz(R.normal(size=n), [300, 1100], "band") * (.5 + .5 * np.sin(z * 9 + 3 * np.sin(z * 2.3))) * .012; y[:, 1] += tv; gece = sz(R.normal(size=n), [60, 260], "band") * .02; y += gece[:, None]
koy(bos, tik(), 1.2); koy(bos, tel(98, 2.4), .3); koy(yas, tel(196, 1.8), .22); koy(yas + .16, tel(185, 2.2), .25)
for no, a, _ in say: koy(a, tel(587 if no != 8 else 220, .8), .12, -.3 if (no - 1) % 4 < 2 else .3)
e = np.interp(z * 100, np.arange(n // 480), np.clip(np.convolve(np.abs(an[::480])[:n // 480], np.ones(30) / 30, "same") / .04, 0, 1)); o = an[:, None] + np.tanh(y * 1.3) * (1 - .45 * e)[:, None]; o *= .92 / np.abs(o).max(); f = int(.4 * SR); o[-f:] *= np.linspace(1, 0, f)[:, None]
wavfile.write(sys.argv[2], SR, (o * 32767).astype(np.int16)); print("süre", S, "turlar", BAS, BIT, "boş", round(bos, 1), "yastık", round(yas, 1))
