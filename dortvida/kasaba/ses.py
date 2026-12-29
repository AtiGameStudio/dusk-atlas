"""python dortvida/kasaba/ses.py <ses klasörü> <çıktı.wav> : anlatım + her ölümde bir tahta vuruşu (gerçek günü) + yakalanana alçak çan + rüzgâr (fırtınada güçlü) + seyrek müzik"""
import json, os, sys, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, sosfiltfilt
K = os.path.dirname(os.path.abspath(__file__)); SR = 48000; G = np.random.default_rng(5); H = f"{K}/../../iso/sahneler"
C = json.load(open(f"{H}/{sys.argv[3] if len(sys.argv) > 3 else 'osl_kasaba'}.json", encoding="utf-8")); V = json.load(open(f"{H}/../{C.get('veri', 'sahneler/osl_kasaba_veri.json')}", encoding="utf-8")); n = int(C["sure"] * SR); an = np.zeros(n, "f4"); ef = np.zeros((n, 2), "f4"); mu = np.zeros((n, 2), "f4")
sz = lambda x, b, t: sosfiltfilt(butter(2, b, t, fs=SR, output="sos"), x)
for t, f in C["anlat"]:
    x = wavfile.read(f"{sys.argv[1]}/{f}")[1].astype("f4"); i = int(t * SR); m = min(len(x), n - i); an[i:i + m] += x[:m]
an *= .13 / np.sqrt(np.mean(an[np.abs(an) > .01] ** 2))
def koy(b, t, x, k, p=0.):
    i = int(t * SR); m = min(len(x), n - i)
    if m > 0 and i >= 0: b[i:i + m, 0] += x[:m] * k * np.sqrt((1 - p) / 2); b[i:i + m, 1] += x[:m] * k * np.sqrt((1 + p) / 2)
def tahta(f): t = np.arange(int(.35 * SR)) / SR; return np.sin(2 * np.pi * f * t) * np.exp(-t * 26) + .5 * np.sin(2 * np.pi * f * 2.71 * t) * np.exp(-t * 48) + .3 * sz(G.standard_normal(len(t)), [500, 3000], "band") * np.exp(-t * 120)
def can(f, d=3.): t = np.arange(int(d * SR)) / SR; return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * q) for r, a, q in ((1, 1, 1.3), (2.01, .5, 2.1), (2.76, .35, 3.2), (5.4, .12, 6))) * np.minimum(1, t / .004)
def tel(f, d=2.6): t = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * f * t) + .35 * np.sin(4 * np.pi * f * t) * np.exp(-t * 3) + .12 * np.sin(6 * np.pi * f * t) * np.exp(-t * 6)) * np.exp(-t * 1.9) * np.minimum(1, t / .006)
TH = [tahta(f) for f in (230, 260, 290, 330)]; ola = 0
rz = np.zeros(n // 480 + 2, "f4")
for p in C["plan"]:
    a, b = p["t"]; g0, g1 = p["g"]; Q = V["kis"][p["kis"]]; hz = (g1 - g0) / (b - a); d = Q[min(119, int(g0) - 1)]
    for j in range(int(a * 100), min(len(rz), int(b * 100))): g = Q[min(119, max(0, int(g0 + (j / 100 - a) * hz) - 1))]; rz[j] = 1. if g["F"] else .22
    for gun in range(max(2, int(g0) + 1), min(120, int(g1)) + 1):  # gün başı: o gün ölenler
        t = a + (gun - g0) / hz if hz > 0 else a; e = Q[gun - 2]["s"] - Q[gun - 1]["s"]
        if hz > .3 and a <= t < b:
            for q in range(min(e, 8)): koy(ef, t + q * min(.09, .8 / hz / max(1, e)) + G.uniform(0, .02), TH[G.integers(4)], .30 * G.uniform(.7, 1), G.uniform(-.6, .6)); ola += 1
    if g0 % 1 > .89 and hz < .3 and d["y2"]:
        tt = a + max(0, (.945 - g0 % 1) / max(hz, 1e-6)); koy(ef, min(tt, b - .4), can(110), .34)
kar = G.standard_normal(n).astype("f4"); r1 = sosfilt(butter(2, [180, 620], "band", fs=SR, output="sos"), kar); r2 = sosfilt(butter(2, [700, 1500], "band", fs=SR, output="sos"), kar); z = np.arange(n) / SR; k = np.convolve(rz, np.ones(120) / 120, "same"); kz = np.interp(z * 100, np.arange(len(k)), k).astype("f4"); dal = (.6 + .4 * np.sin(z * .7 + 1.3 * np.sin(z * .23))).astype("f4")
ruz = (r1 * .10 + r2 * .05 * dal) * dal * kz; ef[:, 0] += ruz; ef[:, 1] += np.roll(ruz, 960)
# müzik: 9 bölümün her biri için başka tonda, seyrek teller; dürüst kışta (6) giderek azalır
bol = [0] + [C["anlat"][i][0] for i in range(1, len(C["anlat"])) if C["anlat"][i][1].endswith("_0.wav")] + [C["sure"]]
AK = {0: [(220, 261.6, 329.6), (174.6, 220, 261.6)], 1: [(196, 246.9, 293.7), (220, 261.6, 329.6), (174.6, 220, 261.6)], 2: [(220, 261.6, 329.6), (164.8, 196, 246.9)], 3: [(146.8, 174.6, 220), (138.6, 164.8, 220)], 4: [(174.6, 220, 261.6), (196, 246.9, 293.7), (220, 261.6, 329.6)], 5: [(146.8, 220, 293.7), (146.8, 174.6, 233)], 6: [(164.8, 196, 246.9), (220, 261.6, 329.6)], 7: [(174.6, 220, 261.6), (196, 246.9, 293.7)], 8: [(220, 261.6, 329.6), (174.6, 220, 261.6), (196, 246.9, 293.7)]}
for b in range(len(bol) - 1):
    t = bol[b]; q = 0
    while t < bol[b + 1] - 1:
        AB = AK[b] if len(bol) == 10 else AK[[0, 1, 2, 4, 3, 5, 7, 6, 3, 5, 3, 6, 4, 5, 5, 7, 8][b]]; A = AB[(q // 4) % len(AB)]; f = A[[0, 2, 1, 2][q % 4]] * (2 if G.random() < .35 else 1); sey = 1 - .75 * (t - bol[b]) / (bol[b + 1] - bol[b]) if b == 5 else 1
        if q % 4 == 0: koy(mu, t, tel(A[0] / 2, 5), .11 * (.4 + .6 * sey))
        if G.random() < .78 * sey: koy(mu, t + G.uniform(0, .03), tel(f), .055 * G.uniform(.6, 1), G.uniform(-.5, .5))
        t += 1.25 if b not in (3, 5) else 1.6; q += 1
e = np.convolve(np.abs(an[::480]), np.ones(40) / 40, "same"); dk = (1 - .5 * np.interp(z * 100, np.arange(len(e)), np.clip(e / .04, 0, 1))).astype("f4"); y = an[:, None] + (np.tanh(ef * 1.2) * .62 + mu) * dk[:, None]
son = int(2.5 * SR); y[-son:] *= np.linspace(1, 0, son)[:, None]; y *= min(1.35, .92 / np.abs(y).max()); wavfile.write(sys.argv[2], SR, (y * 32767).astype(np.int16)); print("süre", round(n / SR, 1), "tepe", round(float(np.abs(y).max()), 2), "vuruş", ola)
