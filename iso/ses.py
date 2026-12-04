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

# ince damla tıkırtıları (zemin)
def olaylar(hiz, sure_ms, renk, kazanc, pan_aralik, seed):
    r = np.random.default_rng(seed)
    L = int(SR * sure_ms / 1000)
    zarf = np.exp(-np.arange(L) / (L / 5))
    m = np.zeros((N, 2))
    n_olay = int(hiz * cfg["sure"])
    for _ in range(n_olay):
        i = r.integers(0, N - L)
        b = renk(r.standard_normal(L)) * zarf * kazanc * r.uniform(0.3, 1)
        m[i:i + L] += pan(b, r.uniform(*pan_aralik))
    return m

out += olaylar(260, 6, lambda x: hp(x, 2500), 0.05, (-1, 1), 11)
# tente pıtırtısı (kanvas, daha boğuk, sol-orta)
out += olaylar(70, 25, lambda x: bp(x, 250, 1400), 0.09, (-0.6, 0.0), 12)

# uzak şehir uğultusu
u = np.cumsum(rng.standard_normal(N)); u -= np.convolve(u, np.ones(SR) / SR, "same")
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
for s in cfg["araba"]:
    a, b = max(0, int((s - 3) * SR)), min(N, int((s + 12) * SR))
    if a >= b:
        continue
    ts = t[a:b] - s
    x = 9 - ts * 2.25
    d2 = (x + 2.35) ** 2 + (2.0 + 0.95) ** 2
    yakin = 1 / (1 + d2 / 10)
    n = rng.standard_normal(b - a)
    hisirti = bp(n, 700, 5000) * 0.9 + lp(n, 300) * 0.8
    motor = np.sin(2 * np.pi * np.cumsum(55 + 6 * np.sin(ts)) / SR) * 0.25
    m = (hisirti + motor) * yakin * 0.5
    kenar = np.minimum(1, np.minimum(ts + 3, 12 - ts) / 2)
    out[a:b] += pan(m * kenar, np.clip(ekran_x(x, 2.0), -1, 1))

# baş/son yumuşak geçiş, normalize
f = int(1.5 * SR)
out[:f] *= np.linspace(0, 1, f)[:, None]; out[-f:] *= np.linspace(1, 0, f)[:, None]
out *= 0.7 / np.abs(out).max()
import os
os.makedirs(os.path.dirname(sys.argv[2]) or ".", exist_ok=True)
wavfile.write(sys.argv[2], SR, (out * 32767).astype(np.int16))
print("ses:", sys.argv[2], f"{cfg['sure']} sn")
