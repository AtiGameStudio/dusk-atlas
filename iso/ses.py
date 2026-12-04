"""Yağmurlu sokak sesi: yağmur + tente pıtırtısı + uzak şehir uğultusu + damla + geçen araba.
Kullanım: python iso/ses.py iso/sahneler/sokak.json output/sokak.wav
Olay zamanları sahne JSON'undan okunur (görüntüyle senkron)."""
import json, math, sys
import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile

SR = 48000
cfg = json.load(open(sys.argv[1], encoding="utf-8"))
N = int(cfg["sure"] * SR)
rng = np.random.default_rng(7)
AZ = math.radians(40)


def bp(x, lo, hi, o=2):
    return sosfilt(butter(o, [lo, hi], "bandpass", fs=SR, output="sos"), x)


def lp(x, f, o=2):
    return sosfilt(butter(o, f, "lowpass", fs=SR, output="sos"), x)


def hp(x, f, o=2):
    return sosfilt(butter(o, f, "highpass", fs=SR, output="sos"), x)


def pan(m, p):  # p: -1 sol .. 1 sağ (eşit güç)
    a = (np.clip(p, -1, 1) + 1) * math.pi / 4
    return np.stack([m * np.cos(a), m * np.sin(a)], 1)


def ekran_x(x, z):  # sahnedeki konum → stereo konum
    return (x * math.cos(AZ) - z * math.sin(AZ)) / 7


t = np.arange(N) / SR
out = np.zeros((N, 2))

# yağmur yatağı: iki kanal ayrı gürültü, yavaş dalgalanma
for k in range(2):
    n = rng.standard_normal(N)
    yatak = bp(n, 500, 9000) * 0.5 + lp(n, 900) * 0.6
    mod = 1 + 0.12 * np.sin(2 * np.pi * t / 23 + k) + 0.06 * np.sin(2 * np.pi * t / 7.3 + 2 * k)
    out[:, k] += yatak * mod * 0.16

# ince damla tıkırtıları: rastgele darbe dizisi * kısa zarf (vektörel, hızlı)
from scipy.signal import fftconvolve


def tikirti(hiz, sure_ms, renk, kazanc, seed):
    r = np.random.default_rng(seed)
    L = int(SR * sure_ms / 1000)
    zarf = np.exp(-np.arange(L) / (L / 5))
    m = np.zeros((N, 2))
    for k in range(2):
        d = np.zeros(N)
        idx = r.integers(0, N, int(hiz * cfg["sure"] / 2))
        np.add.at(d, idx, r.uniform(0.3, 1, idx.size))
        m[:, k] = renk(r.standard_normal(N)) * fftconvolve(d, zarf)[:N] * kazanc
    return m

out += tikirti(260, 6, lambda x: hp(x, 2500), 0.05, 11)
out += pan(tikirti(70, 25, lambda x: bp(x, 250, 1400), 0.09, 12)[:, 0], -0.3)

# uzak şehir uğultusu
u = np.cumsum(rng.standard_normal(N)); u = hp(u, 8)
u = lp(u, 140, 4); u /= np.abs(u).max() + 1e-9
out += pan(u * (0.09 + 0.02 * np.sin(2 * np.pi * t / 31)), 0.1)

# tente damlası: düşüp kaldırıma çarptığı an "plip"
def jshash(x):
    s = math.sin(x * 127.1 + 311.7) * 43758.5453
    return s - math.floor(s)

DUSUS = math.sqrt(2.78 / 4.9)
L = int(0.25 * SR); tt = np.arange(L) / SR
for i, td in enumerate(cfg["damla"]):
    x = -4.4 + jshash(i + 1) * 3.6
    i0 = int((td + DUSUS) * SR)
    if i0 + L >= N:
        continue
    f = 900 + 500 * np.exp(-tt * 40)
    plip = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 28) * 0.22
    plip += hp(rng.standard_normal(L), 3000) * np.exp(-tt * 120) * 0.08
    out[i0:i0 + L] += pan(plip, ekran_x(x, -0.24))

# geçen araba: ıslak asfaltta lastik hışırtısı + motor uğultusu
for s, ser, _ in cfg["araba"]:
    a, b = max(0, int(s * SR)), min(N, int((s + 18) * SR))
    if a >= b:
        continue
    ts = t[a:b] - s
    x = 26 - ts * 3 if ser > 0 else -26 + ts * 3
    z = 2.0 if ser > 0 else 5.0
    d2 = (x + 1.5) ** 2 + (z + 1.5) ** 2
    yakin = 1 / (1 + d2 / 10)
    n = rng.standard_normal(b - a)
    hisirti = bp(n, 700, 5000) * 0.9 + lp(n, 300) * 0.8
    motor = np.sin(2 * np.pi * np.cumsum(55 + 6 * np.sin(ts)) / SR) * 0.25
    m = (hisirti + motor) * yakin * 0.5
    kenar = np.minimum(1, np.minimum(ts, 18 - ts) / 2)
    out[a:b] += pan(m * kenar, np.clip(ekran_x(x, z) / 2, -1, 1))

# ---------- müzik: yumuşak elektrik piyano + pad + bas, uzun yankı ----------
def mtof(m):
    return 440 * 2 ** ((m - 69) / 12)


M = cfg.get("muzik")
if M:
    mr = np.random.default_rng(M.get("tohum", 3))
    vurus = 60 / M["bpm"]; akor_s = vurus * 8
    akorlar = M["akorlar"]          # her akor: MIDI notaları (pad/bas için)
    olcek = M["olcek"]              # melodi notaları (pentatonik)
    kuru = np.zeros((N, 2))

    def ep(f, sure, hiz):           # FM elektrik piyano
        L = int(sure * SR); tt = np.arange(L) / SR
        ind = 1.6 * np.exp(-tt * 3) + 0.25
        x = np.sin(2 * np.pi * f * tt + ind * np.sin(2 * np.pi * f * tt)) * np.exp(-tt * 1.4)
        x += 0.25 * np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt * 4)
        a = np.minimum(1, tt / 0.004)
        return x * a * hiz

    def koy(sig, i0, p):
        i1 = min(N, i0 + len(sig))
        if i0 < N:
            kuru[i0:i1] += pan(sig[:i1 - i0], p)

    n_akor = int(np.ceil(cfg["sure"] / akor_s))
    for k in range(n_akor):
        ak = akorlar[k % len(akorlar)]; t0 = k * akor_s; i0 = int(t0 * SR)
        # pad: akor notaları, yavaş giriş/çıkış, alçak geçiren
        L = int((akor_s + 3) * SR); tt = np.arange(L) / SR
        zarf = np.minimum(1, tt / 2.5) * np.minimum(1, np.maximum(0, (akor_s + 3 - tt) / 3))
        pad = sum(np.sin(2 * np.pi * mtof(n) * tt * (1 + d)) for n in ak for d in (-0.0025, 0.0025)) / (2 * len(ak))
        koy(lp(pad, 1500) * zarf * M.get("pad", 0.25), i0, 0)
        # bas
        Lb = int(akor_s * SR); tb = np.arange(Lb) / SR
        koy(np.sin(2 * np.pi * mtof(ak[0] - 12) * tb) * np.exp(-tb * 0.5) * np.minimum(1, tb / 0.05) * M.get("bas", 0.22), i0, 0)
        # akor vuruşu (piyano), yumuşak arpej
        for j, n in enumerate(ak[1:]):
            koy(ep(mtof(n), 5, 0.12), i0 + int(j * 0.07 * SR), -0.2 + 0.15 * j)
        # melodi: vuruşlarda seyrek notalar
        for b_ in range(8):
            if mr.random() < M.get("yogunluk", 0.4):
                n = olcek[mr.integers(len(olcek))]
                ofs = (b_ + (0.5 if mr.random() < 0.3 else 0)) * vurus
                koy(ep(mtof(n), 4, mr.uniform(0.08, 0.15)), i0 + int(ofs * SR), mr.uniform(-0.4, 0.4))
    # yankı: üstel sönen gürültü IR
    Lr = int(3.5 * SR); tr = np.arange(Lr) / SR
    islak = np.zeros_like(kuru)
    for k in range(2):
        ir = np.random.default_rng(90 + k).standard_normal(Lr) * np.exp(-tr / 0.9)
        ir = lp(ir, 5000); ir /= np.sqrt((ir ** 2).sum())
        islak[:, k] = fftconvolve(kuru[:, k], ir)[:N]
    muz = lp(kuru * 0.75 + islak * 0.9, 7000)
    print("rms ortam", np.sqrt((out ** 2).mean()), "muzik", np.sqrt((muz ** 2).mean()) * M.get("seviye", 1.0))
    out += muz * M.get("seviye", 1.0)

# beyin dalgası katmanı (binaural): sol taşıyıcı, sağ taşıyıcı+fark; kulaklıkla
BN = cfg.get("binaural")
if BN:
    tasiyici, fark, kaz = BN
    out[:, 0] += np.sin(2 * np.pi * tasiyici * t) * kaz
    out[:, 1] += np.sin(2 * np.pi * (tasiyici + fark) * t) * kaz

# baş/son yumuşak geçiş, normalize
f = int(1.5 * SR)
out[:f] *= np.linspace(0, 1, f)[:, None]; out[-f:] *= np.linspace(1, 0, f)[:, None]
out *= 0.7 / np.abs(out).max()
import os
os.makedirs(os.path.dirname(sys.argv[2]) or ".", exist_ok=True)
wavfile.write(sys.argv[2], SR, (out * 32767).astype(np.int16))
print("ses:", sys.argv[2], f"{cfg['sure']} sn")
