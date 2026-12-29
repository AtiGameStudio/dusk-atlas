"""python dortvida/park1000/ses.py <ses klasörü> <çıktı.wav> [osl_park_tr] : anlatım + her arabanın gerçek bitiş anı (park = tahta marimba notası, kaza = tok vuruş) + hafif zemin müziği"""
import json, os, sys, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
K = os.path.dirname(os.path.abspath(__file__)); SR = 48000; G = np.random.default_rng(11); H = f"{K}/../../iso/sahneler"
C = json.load(open(f"{H}/{sys.argv[3] if len(sys.argv) > 3 else "osl_park"}.json", encoding="utf-8")); L = json.load(open(f"{H}/veri_park/liste.json")); n = int(C["sure"] * SR); an = np.zeros(n); ef = np.zeros((n, 2)); mu = np.zeros((n, 2))
sz = lambda x, b, t: sosfiltfilt(butter(2, b, t, fs=SR, output="sos"), x)
for t, f in C["anlat"]:
    x = wavfile.read(f"{sys.argv[1]}/{f}")[1].astype(float); i = int(t * SR); m = min(len(x), n - i); an[i:i + m] += x[:m]
an *= .13 / np.sqrt(np.mean(an[np.abs(an) > .01] ** 2))
def nota(f, d=.5): t = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * f * t) * np.exp(-t * 9) + .35 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t * 26)) * np.minimum(1, t / .002)
def vur(f): t = np.arange(int(.16 * SR)) / SR; return np.sin(2 * np.pi * f * t * (1 - t)) * np.exp(-t * 34) + .25 * sz(G.standard_normal(len(t)), [300, 1800], "band") * np.exp(-t * 60)
NO = [nota(f) for f in (392, 440, 523.25, 587.33, 659.25, 784, 880)]; VU = [vur(f) for f in (95, 110, 128, 145)]
def koy(b, t, x, k, p):
    i = int(t * SR); m = min(len(x), n - i)
    if m > 0 and i >= 0: b[i:i + m, 0] += x[:m] * k * np.sqrt((1 - p) / 2); b[i:i + m, 1] += x[:m] * k * np.sqrt((1 + p) / 2)
for p in C["plan"]:
    d = L[p["veri"]]; N = len(d["n"]); yak = p["kam"][0][0] in ("tek", "yan", "ust") and p["kam"][-1][0] in ("tek", "yan", "ust"); s = p["kam"][0][1]
    for i in range(N):
        t = p["t"][0] + ((d["n"][i] - 1) / 15 - p["bas"]) / p["hiz"]
        if not p["t"][0] <= t < p["t"][1] or (not d["ok"][i] and not d["c"][i]): continue
        if yak and N == 1000 and i != s: continue
        k = .5 if yak else (.10 if N == 1000 else .3); koy(ef, t, (NO if d["ok"][i] else VU)[G.integers(7 if d["ok"][i] else 4)], k * G.uniform(.5, 1), ((i % 20) / 9.5 - 1) * .7)
ef = np.tanh(ef * 1.3) * .32
AK = [(196, 246.94, 293.66), (164.81, 196, 246.94), (130.81, 196, 261.63), (146.83, 220, 293.66)]; tt = np.arange(8 * SR + 2 * SR) / SR; z = np.minimum(1, tt / 2) * np.minimum(1, (10 - tt) / 2)
for q in range(int(C["sure"] / 8) + 1):
    for j, f in enumerate(AK[q % 4]): koy(mu, q * 8, (np.sin(2 * np.pi * f * tt) + .4 * np.sin(2 * np.pi * f * 1.004 * tt)) * z, .02, (j - 1) * .5)
    for v in range(16): koy(mu, q * 8 + v * .5, nota(AK[q % 4][(v * 2 + v // 4) % 3] * 2, .4), .022 if v % 4 else .035, -.3 + .6 * (v % 2))
e = np.convolve(np.abs(an[::480]), np.ones(40) / 40, "same"); dk = 1 - .6 * np.interp(np.arange(n) / 480, np.arange(len(e)), np.clip(e / .04, 0, 1)); y = an[:, None] + (ef + mu) * dk[:, None]; son = int(1.5 * SR); y[-son:] *= np.linspace(1, 0, son)[:, None]
y *= min(1.35, .92 / np.abs(y).max()); wavfile.write(sys.argv[2], SR, (y * 32767).astype(np.int16)); print("süre", n / SR, "tepe", round(float(np.abs(y).max()), 2))
