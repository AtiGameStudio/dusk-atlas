"""Gözünü kapat: Karakoncolos. python bakakaldin/bk_kara.py <ses klasörü> <çıktı.wav> : yönlü (kulaklık) ses + iso/sahneler/bk_kara.json
Yön: açı derece (0 ön, 90 sağ, -90 sol, 180 arka), uzaklık metre. Kulaklar arası gecikme + baş gölgesi + arkada tiz kaybı."""
import json, os, sys, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt, resample_poly, fftconvolve
K = os.path.dirname(os.path.abspath(__file__)); C = sys.argv[1]; SR = 48000; R = np.random.default_rng(21)
sz = lambda x, b, k: sosfiltfilt(butter(2, b, k, fs=SR, output="sos"), x); T = lambda s: np.arange(int(s * SR)) / SR
oku = lambda ad, i: wavfile.read(f"{C}/{ad}_{i}.wav")[1].astype(float); say = {a: json.load(open(f"{C}/{a}.json")) for a in ("bk_kara", "bk_kara_k", "bk_kara_a")}
OL = []; ANL = []; SORU = []; ADIM = []; t = 0.
def yon(x, aci, m=1.5, son=None):  # hareketli kaynak: aci/m başlangıç, son=(aci, m)
    n = len(x); a1, m1 = son or (aci, m); u = np.linspace(0, 1, n); a = np.deg2rad(aci + (a1 - aci) * u); d = m + (m1 - m) * u; s = np.sin(a); g = 1 / np.maximum(.45, d); o = np.zeros((n + 60, 2)); arka = np.clip(-np.cos(a), 0, 1); kis = sz(x, 2600, "low"); x2 = x * (1 - .7 * arka) + kis * .7 * arka; kara = sz(x2, 1300, "low"); idx = np.arange(n)
    for k, yn in ((0, -1), (1, 1)): gol = np.clip(-yn * s, 0, 1); v = x2 * (1 - .8 * gol) + kara * .8 * gol; gec = 31 * gol; o[:n, k] = np.interp(idx - gec, idx, v, left=0) * g * (1 - .45 * gol)
    return o
def ek(t0, st, k=1.): OL.append((t0, st, k))
def kar_adim(g=1.):  # karda adım: ezilme + gıcırtı
    q = T(.34); z = np.sin(np.pi * np.clip(q / .34, 0, 1)) ** 1.5 * (1 + .6 * np.sin(2 * np.pi * 27 * q + R.random() * 6)); return (sz(R.normal(size=len(q)), [350, 3800], "band") * z * .5 + sz(R.normal(size=len(q)), [60, 220], "band") * np.exp(-q * 16) * 1.3) * g
def yuru(t0, n, adim=.66, takip=None):
    for i in range(n):
        ek(t0 + i * adim, yon(kar_adim(), 14 * (-1) ** i, 1.7), .34)
        if takip: a, m0, m1 = takip; u = i / max(1, n - 1); ek(t0 + i * adim + .17, yon(kar_adim(1.1), a + 10 * (-1) ** i, m0 + (m1 - m0) * u), .5)
    ADIM.append([round(t0, 2), round(t0 + n * adim, 2)]); return t0 + n * adim
def nar(i, t0):
    x = oku("bk_kara", i); x *= .12 / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)); ek(t0, np.stack([x, x], 1) * .9); ANL.append([round(t0, 2), i]); return t0 + len(x) / SR
def fisilti(x):  # sesin zarfını nefese bindirir, yarım ton kalınlaştırır
    x = resample_poly(x, 23, 20); n = len(x); g = R.normal(size=n); o = np.zeros(n)
    for a, b in ((180, 500), (500, 1000), (1000, 1900), (1900, 3300), (3300, 6500)): zf = sosfiltfilt(butter(2, 35, "low", fs=SR, output="sos"), np.abs(sz(x, [a, b], "band"))).clip(0); y = sz(g, [a, b], "band"); o += y / y.std() * zf * 1.35
    y = 1.0 * x / x.std() * .8 + o / o.std() * .3; return y / np.sqrt(np.mean(y[np.abs(y) > np.abs(y).max() * .03] ** 2)) * .12
def soru(i, t0, aci, m, son=None, bekle=6.): x = fisilti(oku("bk_kara_k", i)); ek(t0, yon(x, aci, m, son), 1.0 * max(1., m) ** .8); b = t0 + len(x) / SR; SORU.append([round(t0, 2), round(b, 2), round(b + bekle, 2)]); kalp(b + .4, bekle - .6); return b + bekle
def kalp(t0, s):
    q = T(.22); v = np.sin(2 * np.pi * (52 - 40 * q) * q) * np.exp(-q * 17)
    for j in range(int(s / .92)): ek(t0 + j * .92, np.stack([v, v], 1), .32); ek(t0 + j * .92 + .24, np.stack([v, v], 1), .2)
t = nar(0, .6) + .7; t = nar(1, t) + .8; t = nar(2, t) + 1.2; yol0 = t; t = yuru(t, 5) + .2; t = nar(3, t) + .4; t = yuru(t, 12) + 1.1
t = nar(4, t) + 1.6; t = yuru(t, 7, takip=(180, 7, 6)) + 1.; ek(t - .5, yon(kar_adim(1.2), 180, 5.5), .5); t += .9; t = nar(5, t) + .6; t = yuru(t, 9, takip=(172, 6, 2.6)) + 1.8
t = soru(0, t, 160, 1.6, (110, 1.1)); t = nar(6, t) + .4; t = yuru(t, 9, takip=(130, 2.6, 2)) + .9; [ek(t + j * .3, yon(kar_adim(1.1), 130 + j * 38, 1.6), .5) for j in range(4)]; t += 1.7; t = nar(7, t) + .7
t = soru(1, t, -95, 1., (-80, .7)); t = yuru(t, 8, takip=(-120, 2, 1.6)) + .5; dere = t; t = nar(8, t) + .4; t = yuru(t, 9, .6, takip=(-150, 1.8, 1.2)) + 1.3
t = soru(2, t, 175, .9, (185, .6)); t = yuru(t, 12, .46, takip=(180, 1.8, .9)) + 1.; t = nar(9, t) + .9; t = soru(3, t, 85, .6, (70, .5), 7.); t = yuru(t, 14, .42, takip=(90, 2.5, 5)) + 1.2
t = nar(10, t) + .8; kapi = t
def anne(i, t0, m, bekle): x = oku("bk_kara_a", i); x *= .12 / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)); x = sz(x, [220, 1500], "band") * 1.5 if m > 1.5 else x; ek(t0, yon(x, 0, m), 1.5 if m > 1.5 else .85); b = t0 + len(x) / SR; SORU.append([round(t0, 2), round(b, 2), round(b + bekle, 2)]); kalp(b + .4, bekle - .6); return b + bekle
t = anne(0, t, 2.2, 6.); t = nar(11, t) + 1.
def gicir(s=1.9): q = T(s); f = 260 + 130 * np.sin(q * 2.1) + 25 * np.sin(q * 41); ph = 2 * np.pi * np.cumsum(f) / SR; return sum(np.sin(ph * h) / h for h in range(1, 9)) * (.5 + .5 * np.sign(np.sin(ph / 9))) * np.sin(np.pi * q / s) ** .7 * .22
acik = t; ek(t, yon(gicir(), 12, 1.3), .55); t += 2.; ic = t; t = nar(12, t) + 1.5; t = anne(1, t, .9, 6.5)
q = T(.7); ek(t, yon(sz(R.normal(size=len(q)), [40, 700], "band") * np.exp(-q * 11) * 3 + np.sin(2 * np.pi * 62 * q) * np.exp(-q * 9) * 1.2, 180, 1.2), .8); kapan = t; t += 2.2; t = nar(13, t) + 2.4; t = nar(14, t) + 5.; t = nar(15, t) + 1.4
x = fisilti(oku("bk_kara_k", 0)); x = x[:int(1.25 * SR)] * np.r_[np.ones(int(1.15 * SR)), np.linspace(1, 0, int(1.25 * SR) - int(1.15 * SR))]; ek(t, yon(x, -92, .5), 1.); t += 1.8; S = round((t + .2) * 30) / 30
n = int(S * SR); y = np.zeros((n, 2)); z = np.arange(n) / SR
for t0, st, k in OL: a = int(t0 * SR); st = st[:max(0, n - a)]; y[a:a + len(st)] += st * k
# mekân: dışarıda kısa kar yankısı, rüzgâr iki kulakta ayrı döner; içeride rüzgâr kısılır, soba çıtırdar
dis = np.interp(z, [0, yol0 - 1.5, yol0 + 1, ic - .5, ic + .5, kapan, kapan + .15], [.25, .25, 1, 1, .5, .5, .1])
for k in (0, 1):
    r1 = sz(R.normal(size=n), [140, 520], "band"); r2 = sz(R.normal(size=n), [600, 1500], "band"); d = .55 + .45 * np.sin(z * .43 + k * 1.1 + 1.4 * np.sin(z * .17)); y[:, k] += (r1 * .055 + r2 * .028 * d ** 2) * d * dis
su = sz(R.normal(size=n), [700, 4200], "band") * (.7 + .3 * np.sin(z * 11 + 4 * np.sin(z * 3.7))) * np.interp(z, [dere - 1, dere + 5, kapi - 6, kapi], [0, .014, .014, 0]); y[:, 1] += su; y[:, 0] += sz(su, 1400, "low") * .6
for _ in range(130):
    a = ic + R.random() * (S - 9 - ic); q = T(.03); i = int(a * SR); y[i:i + len(q)] += (sz(R.normal(size=len(q)), [900, 6000], "band") * np.exp(-q * 190) * R.uniform(.08, .3))[:, None] * [[.8, .5]]
ir = np.stack([R.normal(size=int(.5 * SR)) * np.exp(-T(.5) * 13) for _ in (0, 1)], 1); ir[:int(.012 * SR)] = 0; ir /= np.sqrt((ir ** 2).sum(0)); yk = np.stack([fftconvolve(sz(y[:, k], [200, 4000], "band"), ir[:, k])[:n] for k in (0, 1)], 1); y += yk * .1
y = np.tanh(y * 1.4); y *= .9 / np.abs(y).max(); f = int(.5 * SR); y[-f:] *= np.linspace(1, 0, f)[:, None]; wavfile.write(sys.argv[2], SR, (y * 32767).astype(np.int16))
json.dump({"sahne": "bk_kara", "sure": S, "fps": 30, "buyut": "yumusak", "yol": round(yol0, 2), "adim": ADIM, "soru": SORU, "kapi": round(kapi, 2), "ac": round(acik, 2), "ic": round(ic, 2), "kapan": round(kapan, 2), "son": ANL[-2][0], "goz": ANL[-1][0], "anlat": ANL}, open(f"{K}/../iso/sahneler/bk_kara.json", "w"), indent=0); print("süre", S, "soru", SORU, "kulak farkı", [round(float(np.sqrt(np.mean(y[int(a * SR):int(b * SR), 1] ** 2)) / np.sqrt(np.mean(y[int(a * SR):int(b * SR), 0] ** 2))), 2) for a, b, _ in SORU])
