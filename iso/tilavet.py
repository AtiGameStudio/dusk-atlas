"""Tilavet hattı (Nur Gecesi): everyayah.com ayet dosyaları + Türkçe meal altyazısı + sakin ortam sesi.

1) Hazırla (yerelde, hafif): ayetleri indirir, sürelerini ölçer, zamanlama + meal altyazısı JSON'u yazar.
   python iso/tilavet.py hazirla --okuyucu Hani_Rifai_192kbps --parca 67 --parca 67 --cikti iso/tilavet/mulk.json
   parca: "67" (tüm sure, başına besmele), "2:255" (tek ayet), "2:255-257" (aralık)
2) Karıştır (bulutta, ses.py çağırır): cfg["tilavet"] zamanlamasıyla ayetleri yerleştirir, altına ortam sesi koyar.
"""
import argparse, json, math, os, subprocess, sys, urllib.request
import numpy as np

SR = 48000
KOK = os.path.dirname(os.path.abspath(__file__))
ONBELLEK = os.environ.get("TILAVET_CACHE", os.path.join(KOK, "..", ".tilavet_cache"))
MEAL = "tur-elmalilihamdiya"
ADLAR = {1: "Fâtiha", 2: "Bakara", 17: "İsrâ", 18: "Kehf", 19: "Meryem", 32: "Secde", 36: "Yâsîn", 48: "Fetih", 55: "Rahmân", 56: "Vâkıa", 57: "Hadîd", 59: "Haşr",
         67: "Mülk", 73: "Müzzemmil", 78: "Nebe", 93: "Duhâ", 94: "İnşirâh", 97: "Kadir", 103: "Asr", 112: "İhlâs", 113: "Felak", 114: "Nâs"}
BESMELE = "Rahmân ve Rahîm olan Allah'ın adıyla"


def ffmpeg():
    if os.environ.get("FFMPEG"):
        return os.environ["FFMPEG"]
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        return "ffmpeg"


def indir(url, yol):
    if not os.path.exists(yol):
        os.makedirs(os.path.dirname(yol), exist_ok=True)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as r, open(yol + ".tmp", "wb") as f:
            f.write(r.read())
        os.replace(yol + ".tmp", yol)
    return yol


def mp3(okuyucu, s, a):
    ad = f"{s:03d}{a:03d}.mp3"
    return indir(f"https://everyayah.com/data/{okuyucu}/{ad}", os.path.join(ONBELLEK, okuyucu, ad))


def coz(yol):  # mp3 -> float32 stereo 48 kHz
    raw = subprocess.run([ffmpeg(), "-v", "error", "-i", yol, "-f", "s16le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).reshape(-1, 2).astype(np.float32) / 32768


def sayac():
    return json.load(urllib.request.urlopen("https://everyayah.com/data/recitations.js", timeout=60))["ayahCount"]


def meal(s, cache={}):
    if s not in cache:
        url = f"https://cdn.jsdelivr.net/gh/fawazahmed0/quran-api@1/editions/{MEAL}/{s}.json"
        cache[s] = {v["verse"]: v["text"].strip() for v in json.load(urllib.request.urlopen(url, timeout=60))["chapter"]}
    return cache[s]


def hazirla(a):
    say = sayac()
    giris, ara, sure_ara = a.giris, a.ara, a.sure_ara
    t, seg, alt = giris, [], []
    for i, p in enumerate(a.parca):
        if ":" in p:
            s, r = p.split(":"); s = int(s)
            a0, a1 = (map(int, r.split("-")) if "-" in r else (int(r), int(r)))
            besmele = False
        else:
            s = int(p); a0, a1 = 1, say[s - 1]; besmele = s not in (1, 9)
        if i:
            t += sure_ara
        liste = ([(1, 1, True)] if besmele else []) + [(s, k, False) for k in range(a0, a1 + 1)]
        M = meal(s)
        for (ss, aa, bes) in liste:
            n = len(coz(mp3(a.okuyucu, ss, aa))) / SR
            seg.append([ss, aa, round(t, 3)])
            yazi = BESMELE if bes else M[aa]
            etiket = f"{ADLAR.get(s, str(s))} Suresi" + ("" if bes else f" · {aa}")
            alt.append([round(t, 2), round(t + n, 2), etiket, yazi])
            t += n + ara
        print(f"{p}: {ADLAR.get(s, s)} {a0}-{a1} -> {t / 60:.1f} dk")
    son = round(t + a.cikis, 1)
    out = {"okuyucu": a.okuyucu, "meal": MEAL, "sure": son, "segment": seg, "altyazi": alt}
    os.makedirs(os.path.dirname(a.cikti) or ".", exist_ok=True)
    json.dump(out, open(a.cikti, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(a.cikti, f"toplam {son / 60:.1f} dk, {len(seg)} ayet")


# ---------- ortam: şadırvan suyu + hafif rüzgâr + oda tonu (sakin, sabit) ----------
def ortam(n, rng, tur="cami"):
    from scipy.signal import butter, sosfilt
    t = np.arange(n) / SR
    def f(x, lo, hi):
        return sosfilt(butter(2, [lo, hi], "bandpass", fs=SR, output="sos"), x)
    out = np.zeros((n, 2), np.float32)
    for k in range(2):
        su = f(rng.standard_normal(n), 900, 6000) * (0.6 + 0.4 * np.abs(np.sin(2 * np.pi * (0.37 + 0.11 * k) * t + k)))
        su += f(rng.standard_normal(n), 300, 1200) * 0.5
        ruzgar = f(rng.standard_normal(n), 80, 500) * (0.5 + 0.5 * np.sin(2 * np.pi * t / (23 + 7 * k) + k * 2)) ** 2
        out[:, k] = 0.010 * su + 0.020 * ruzgar
        if tur == "yagmur":  # taşa düşen yağmur: geniş bant hışırtı + seyrek damla
            out[:, k] += 0.022 * f(rng.standard_normal(n), 500, 9000) * (0.85 + 0.15 * np.sin(2 * np.pi * t / 31 + k))
        elif tur == "kar":  # kar sessizliği: su biraz kısılır, rüzgâr biraz artar
            out[:, k] = 0.006 * su + 0.03 * ruzgar
    return out


def karisim(cfg, cikti):
    from scipy.io import wavfile
    T = cfg["tilavet"]; S = cfg["sure"]; N = int(S * SR)
    son = np.zeros((N, 2), np.float32)
    rng = np.random.default_rng(7)
    B = 60 * SR
    for b in range(0, N, B):  # ortam blok blok (bellek)
        e = min(N, b + B); son[b:e] = 1.6 * ortam(e - b, rng, cfg.get("ortam", "cami"))
    hedef = 10 ** (-18 / 20)  # tilavet RMS ~ -18 dBFS
    for s, a, t in T["segment"]:
        x = coz(mp3(T["okuyucu"], s, a))
        rms = math.sqrt(float(np.mean(x ** 2))) + 1e-9
        x = x * min(hedef / rms, 3.0)
        i = int(t * SR); j = min(N, i + len(x))
        son[i:j] += x[: j - i]
    f = int(3 * SR)
    son[:f] *= np.linspace(0, 1, f)[:, None]; son[-f:] *= np.linspace(1, 0, f)[:, None]
    tepe = float(np.max(np.abs(son)))
    if tepe > 0.95:
        son *= 0.95 / tepe
    os.makedirs(os.path.dirname(cikti) or ".", exist_ok=True)
    wavfile.write(cikti, SR, (son * 32767).astype(np.int16))
    print("tilavet ses:", cikti, f"{S / 60:.1f} dk")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("is", choices=["hazirla", "karistir"])
    ap.add_argument("--okuyucu", default="Hani_Rifai_192kbps")
    ap.add_argument("--parca", action="append", default=[])
    ap.add_argument("--giris", type=float, default=8); ap.add_argument("--cikis", type=float, default=12)
    ap.add_argument("--ara", type=float, default=0.6); ap.add_argument("--sure_ara", type=float, default=4)
    ap.add_argument("--cikti"); ap.add_argument("--cfg")
    a = ap.parse_args()
    if getattr(a, "is") == "hazirla":
        hazirla(a)
    else:
        karisim(json.load(open(a.cfg, encoding="utf-8")), a.cikti)
