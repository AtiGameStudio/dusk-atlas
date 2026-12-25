"""Iso sahne sesi (cfg.ortam: "yagmur" varsayılan, "kar" = rüzgâr + uzak çan, tıkırtı/damla yok): yağmur + tente pıtırtısı + şehir uğultusu + damla + geçen araba + müzik + binaural.
Kullanım: python iso/ses.py <ayar.json> <çıktı.wav>
Uzun videolar için 60 sn'lik bloklar halinde üretilir (4 sn örtüşmeli geçiş), bellek sabit kalır.
Olay zamanları JSON'dan okunur (görüntüyle senkron)."""
import json, math, os, sys
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile

SR = 48000
cfg = json.load(open(sys.argv[1], encoding="utf-8"))
if cfg.get("tilavet"):  # Nur Gecesi: tilavet + sakin ortam, müzik yok
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from tilavet import karisim
    karisim(cfg, sys.argv[2]); sys.exit(0)
SURE = cfg["sure"]
NT = int(SURE * SR)
AZ = math.radians(40)
BLOK, ON = 60.0, 4.0  # blok uzunluğu, örtüşme (sn)


def bp(x, lo, hi, o=2):
    return sosfilt(butter(o, [lo, hi], "bandpass", fs=SR, output="sos"), x)


def lp(x, f, o=2):
    return sosfilt(butter(o, f, "lowpass", fs=SR, output="sos"), x)


def hp(x, f, o=2):
    return sosfilt(butter(o, f, "highpass", fs=SR, output="sos"), x)


def pan(m, p):  # p: -1 sol .. 1 sağ (eşit güç)
    a = (np.clip(p, -1, 1) + 1) * math.pi / 4
    return np.stack([m * np.cos(a), m * np.sin(a)], 1)


def ekran_x(x, z):
    return (x * math.cos(AZ) - z * math.sin(AZ)) / 7


def egri(k, t, v0=1.0):
    if not k:
        return np.full_like(t, v0)
    return np.interp(t, [a for a, _ in k], [b for _, b in k])


def jshash(x):
    s = math.sin(x * 127.1 + 311.7) * 43758.5453
    return s - math.floor(s)


def mtof(m):
    return 440 * 2 ** ((m - 69) / 12)


def celesta(f, sure, hiz):  # çan/çelesta: parlak kısa tını, yumuşak sönüm
    L = int(sure * SR); tt = np.arange(L) / SR
    x = np.sin(2 * np.pi * f * tt + 0.5 * np.exp(-tt * 6) * np.sin(2 * np.pi * 4 * f * tt)) * np.exp(-tt * 1.8)
    x += 0.18 * np.sin(2 * np.pi * 4.02 * f * tt) * np.exp(-tt * 7)
    return x * np.minimum(1, tt / 0.003) * hiz


def can(f, sure=9):  # uzak kilise çanı: uyumsuz kısmi sesler
    L = int(sure * SR); tt = np.arange(L) / SR
    x = sum(a * np.sin(2 * np.pi * f * r * tt) * np.exp(-tt / d) for r, a, d in
            ((0.5, .6, 4), (1, 1, 2.6), (1.19, .45, 1.8), (1.5, .35, 1.5), (2, .3, 1.1), (2.51, .15, .7), (3.01, .1, .5)))
    return lp(x * np.minimum(1, tt / 0.01), 2500)


def ep(f, sure, hiz):  # FM elektrik piyano
    L = int(sure * SR); tt = np.arange(L) / SR
    ind = 1.6 * np.exp(-tt * 3) + 0.25
    x = np.sin(2 * np.pi * f * tt + ind * np.sin(2 * np.pi * f * tt)) * np.exp(-tt * 1.4)
    x += 0.25 * np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt * 4)
    return x * np.minimum(1, tt / 0.004) * hiz


DUSUS = math.sqrt(2.78 / 4.9)
KAR = cfg.get("ortam") == "kar"
KUL = cfg.get("ortam") == "kulube"  # orman kulübesi: yağmur + şömine, şehir/araba yok
DEN = cfg.get("ortam") == "deniz"  # gece denizi: dalga + kıyı + hafif rüzgâr; yağmur/şehir yok
KURU = KAR or DEN  # yağmursuz ortamlar
FRK = cfg.get("ortam") == "frekans"
PAD = cfg.get("ortam") == "pad"  # saf frekans pedi (eski delta videosu gibi): bas dron + detune kümeli akorlar, 1 kHz altı, başka ses yok  # frekans/meditasyon: doğa sesi yok; derin drone + akor pedi + kâse + kayan binaural
M = cfg.get("muzik")
IR = []
for k in range(2):
    Lr = int(3.5 * SR); tr = np.arange(Lr) / SR
    ir = lp(np.random.default_rng(90 + k).standard_normal(Lr) * np.exp(-tr / 0.9), 5000)
    IR.append(ir / np.sqrt((ir ** 2).sum()))


def faz_egri(k, t):
    """Parçalı doğrusal frekans eğrisi f(t) için mutlak faz 2π∫f dt (bloklar arası kesintisiz)."""
    ts = np.array([a for a, _ in k], float); fs = np.array([b for _, b in k], float)
    tc = np.clip(t, ts[0], ts[-1]); i = np.clip(np.searchsorted(ts, tc, "right") - 1, 0, len(ts) - 2)
    alan = np.concatenate([[0], np.cumsum((fs[1:] + fs[:-1]) / 2 * np.diff(ts))])
    eg = (fs[i + 1] - fs[i]) / np.maximum(ts[i + 1] - ts[i], 1e-9); dt = tc - ts[i]
    f = alan[i] + fs[i] * dt + eg * dt * dt / 2 + fs[0] * np.minimum(t - ts[0], 0) + fs[-1] * np.maximum(t - ts[-1], 0)
    return 2 * np.pi * f


def kase(f, sure=22):  # şarkı söyleyen kâse: harmonik olmayan kısmi sesler, uzun sönüm, hafif vuru
    L = int(sure * SR); tt = np.arange(L) / SR
    x = sum(a * np.sin(2 * np.pi * f * r * tt + 0.3 * np.sin(2 * np.pi * v * tt)) * np.exp(-tt / d) for r, a, d, v in
            ((1, 1, 9, .7), (1.003, .5, 8, .4), (2.76, .32, 5, 1.1), (5.4, .12, 2.5, 1.6), (8.9, .05, 1.2, 2)))
    return lp(x * np.minimum(1, tt / 0.02), 4000)


def frekans(t, n, b0, b1, koy, out):
    F = cfg.get("frekans", {}); nefes = F.get("nefes", 11.0)
    ay = 12 * math.log2(F.get("a4", 440) / 440)  # akort: a4=432 → tüm notalar ~-0,32 yarım ses
    mtof = lambda m: 440 * 2 ** ((m + ay - 69) / 12)
    kok = F.get("kok", 45)  # MIDI kök (A2=45)
    inis = egri(F.get("inis"), t, 1.0)  # 1 → 0: zamanla daha karanlık/alçak
    br = 0.5 - 0.5 * np.cos(2 * np.pi * t / nefes)  # görüntüdeki nefesle aynı faz
    # drone: kök + beşli + oktav, yavaş koro, kesim frekansı nefesle açılır
    for k in range(2):
        d = 0
        for q, a in ((0, 1), (7, .45), (12, .35), (-12, .5)):
            f0 = mtof(kok + q)
            d = d + a * np.sin(2 * np.pi * f0 * t * (1 + (-.0011 if k else .0011)) + 0.6 * np.sin(2 * np.pi * t / (19 + 3 * k + q)))
        gov = lp(d, 500 + 300 * inis.mean()) * (0.78 + 0.22 * br)
        out[:, k] += gov * 0.11
    # akor pedi: 40 sn'lik akorlar, birbirine geçerek
    AK = F.get("akorlar", [[57, 64, 69, 71], [53, 60, 65, 69], [55, 62, 67, 71], [52, 59, 64, 67]]); AS = F.get("akor_sn", 40.0)
    kuru = np.zeros((n, 2))
    for j in range(max(0, int((b0 - AS - 8) // AS)), int(b1 // AS) + 1):
        ak = AK[j % len(AK)]; t0 = j * AS; L = int((AS + 16) * SR); tp = np.arange(L) / SR
        zarf = np.sin(np.pi * np.clip(tp / (AS + 16), 0, 1)) ** 2
        pd = sum(np.sin(2 * np.pi * mtof(q - 12 * (1 - inis.mean() > .5)) * tp * (1 + dd)) for q in ak for dd in (-0.002, 0.002)) / (2 * len(ak))
        koy(lp(pd, 900) * zarf * 0.16, t0, 0.25 * math.sin(j * 1.7), kuru)
    # kâse: ~50–90 sn'de bir, deterministik (mutlak sıra numarasından)
    KS = F.get("kase_sn", 70.0)
    for j in range(max(0, int((b0 - 25) // KS)), int(b1 // KS) + 1):
        h = jshash(j * 3.1 + 7); tk = j * KS + h * KS * 0.6 + 5
        if F.get("kase", True) and jshash(j * 1.3) < 0.8:
            f = mtof(kok + 12 + [0, 7, 12, 3][int(jshash(j * 5.7) * 4)])
            koy(kase(f) * (0.10 + 0.05 * h), tk, (h - .5) * 1.2, kuru)
    islak = np.stack([fftconvolve(kuru[:, k], IR[k])[:n] for k in range(2)], 1)
    out += lp(kuru * 0.5 + islak * 1.1, 6000)
    # çok kısık kahverengi gürültü (derinlik)
    rng = np.random.default_rng(int(b0 * 7) + 11)
    for k in range(2):
        out[:, k] += lp(rng.standard_normal(n), 220, 1) * 0.05
    # kayan binaural: taşıyıcı sol, taşıyıcı+fark sağ
    BE = F.get("binaural") or [[0, 2.0]]; ta = F.get("tasiyici", 150.0); kz = F.get("binaural_kaz", 0.05)
    out[:, 0] += np.sin(2 * np.pi * ta * t) * kz
    out[:, 1] += np.sin(2 * np.pi * ta * t + faz_egri(BE, t)) * kz
    return out


def pad_sesi(t, n, b0, b1, out):
    """Eski kanal videosunun ses analizine göre (24 Ara): her nota 4 sesli detune küme (yavaş vuru), kanal başına farklı detune
    (geniş stereo / binaural benzeri), kök + bir alt oktav bas dronu, akorlar cfg.pad.akor_sn'de bir uzun geçişle; LP ~1 kHz."""
    P = cfg.get("pad", {}); AK = P.get("akorlar", [[41, 53, 57, 60, 64], [36, 48, 55, 62, 64], [33, 45, 55, 60, 64], [36, 48, 55, 62, 67]])
    AS = P.get("akor_sn", 180.0); G = P.get("gecis", 60.0)
    DL = np.array(P.get("detune_l", [-1.15, -0.35, 0.42, 1.3])); DR = np.array(P.get("detune_r", [-1.45, -0.55, 0.3, 0.95]))
    sm = lambda x: np.sin(np.pi / 2 * np.clip(x, 0, 1)) ** 2
    kuru = np.zeros((n, 2))
    for j in range(max(0, int((b0 - G) // AS)), int((b1 + G) // AS) + 1):
        w = sm((t - (j * AS - G / 2)) / G) * (1 - sm((t - ((j + 1) * AS - G / 2)) / G))
        if j == 0: w = 1 - sm((t - (AS - G / 2)) / G)
        if not w.any(): continue
        ak = AK[j % len(AK)]
        notalar = [(ak[0] - 12, .55), (ak[0], .8)] + [(q, .5 - .06 * i) for i, q in enumerate(ak[1:])]
        for q, a in notalar:
            f = mtof(q); olc = f / 261.6
            for k, D in ((0, DL), (1, DR)):
                x = 0
                for v, d in enumerate(D):
                    lfo = 0.75 + 0.25 * np.sin(2 * np.pi * t / (23 + 7 * v + 3 * k + q % 5) + v + q)
                    x = x + np.sin(2 * np.pi * (f + d * olc) * t + v * 1.7 + q) * lfo
                kuru[:, k] += x * w * a / len(D)
    for k in range(2):
        out[:, k] += lp(lp(kuru[:, k], P.get("lp", 950)), P.get("lp", 950) * 1.3) * 0.2
    BE = P.get("binaural")
    if BE:
        ta = P.get("tasiyici", 130.8); kz = P.get("binaural_kaz", 0.02)
        out[:, 0] += np.sin(2 * np.pi * ta * t) * kz
        out[:, 1] += np.sin(2 * np.pi * ta * t + faz_egri(BE, t)) * kz
    return out


def blok(b0, b1, bi):
    """[b0, b1) saniye aralığının sesi (stereo float)."""
    n = int(round((b1 - b0) * SR)); i_b = int(round(b0 * SR))
    t = b0 + np.arange(n) / SR
    rng = np.random.default_rng(1000 + bi)
    out = np.zeros((n, 2))
    yog = egri(cfg.get("yagmur"), t)

    def koy(sig, t_bas, p, hedef=out):  # mutlak zamanda başlayan sinyali bloğa yerleştir
        i0 = int(round(t_bas * SR)) - i_b
        a, b = max(0, i0), min(n, i0 + len(sig))
        if a < b:
            hedef[a:b] += pan(sig[a - i0:b - i0], p)

    if FRK:
        return frekans(t, n, b0, b1, koy, out)
    if PAD:
        return pad_sesi(t, n, b0, b1, out)

    # kar: yumuşak rüzgâr (yavaş esintiler), uzak şehir sessizliği
    if KAR:
        for k in range(2):
            g = rng.standard_normal(n)
            es = 0.55 + 0.3 * np.sin(2 * np.pi * t / 37 + k * 1.3) + 0.15 * np.sin(2 * np.pi * t / 11.3 + 2 * k)
            out[:, k] += (lp(g, 380, 2) * 0.55 + bp(g, 600, 2400) * 0.05) * es * 0.22
    # deniz: sürekli alçak dalga uğultusu + deterministik dalga kırılmaları (~9–15 sn) + geri çekilen köpük hışırtısı
    if DEN:
        for k in range(2):
            g = rng.standard_normal(n)
            out[:, k] += lp(g, 240, 2) * (0.5 + 0.12 * np.sin(2 * np.pi * t / 29 + k)) * 0.3
            out[:, k] += lp(g, 420, 2) * (0.55 + 0.3 * np.sin(2 * np.pi * t / 41 + 1.7 * k)) * 0.05  # rüzgâr
        DS = 12.0
        for j in range(max(0, int((b0 - 22) // DS)), int(b1 // DS) + 1):
            h = jshash(j * 2.3 + 1); td = j * DS + h * 4.5; guc = 0.55 + 0.45 * jshash(j * 4.1 + 2)
            dr = np.random.default_rng(3000 + j); L = int(16 * SR); tt = np.arange(L) / SR
            sis = np.clip(tt / 3.2, 0, 1) ** 2 * np.exp(-np.maximum(tt - 3.2, 0) / 1.6)   # kabarma + kırılma
            cek = np.clip((tt - 4.0) / 1.5, 0, 1) * np.exp(-np.maximum(tt - 5.5, 0) / 3.2)  # geri çekilen köpük
            for k, p_ in ((0, (h - .5) * 1.1), (1, (h - .5) * 1.1 + 0.15)):
                gg = dr.standard_normal(L)
                w = lp(gg, 520, 2) * sis * 0.5 + bp(gg, 700, 2600) * sis ** 3 * 0.10 + bp(gg, 1100, 4200) * cek * 0.05
                w *= np.minimum(1, np.minimum(tt, 16 - tt) / 0.5) * guc * 0.42
                koy(w, td, p_ + (0.2 if k else -0.2))
    # yağmur yatağı
    for k in range(2 if not KURU else 0):
        g = rng.standard_normal(n)
        yatak = bp(g, 500, 9000) * 0.5 + lp(g, 900) * 0.6
        mod = 1 + 0.12 * np.sin(2 * np.pi * t / 23 + k) + 0.06 * np.sin(2 * np.pi * t / 7.3 + 2 * k)
        out[:, k] += yatak * mod * 0.16 * (0.45 + 0.55 * yog)

    # tıkırtılar: darbe dizisi * kısa zarf
    def tikirti(hiz, sure_ms, renk, kazanc):
        L = int(SR * sure_ms / 1000); zarf = np.exp(-np.arange(L) / (L / 5))
        m = np.zeros((n, 2))
        for k in range(2):
            d = np.zeros(n); idx = rng.integers(0, n, int(hiz * (b1 - b0) / 2))
            np.add.at(d, idx, rng.uniform(0.3, 1, idx.size))
            m[:, k] = renk(rng.standard_normal(n)) * fftconvolve(d, zarf)[:n] * kazanc
        return m * yog[:, None]
    if not KURU:
        out += tikirti(260, 6, lambda x: hp(x, 2500), 0.05)
        out += pan(tikirti(70, 25, lambda x: bp(x, 250, 1400), 0.09)[:, 0], -0.3)

    # uzak şehir uğultusu
    u = hp(np.cumsum(rng.standard_normal(n)), 8); u = lp(u, 140, 4); u /= np.abs(u).max() + 1e-9
    out += pan(u * (0.09 + 0.02 * np.sin(2 * np.pi * t / 31)) * (0.5 if KAR else 1) * (0 if KUL or DEN else 1), 0.1)

    # şömine (kulübe): alçak alev uğultusu + seyrek çıtırtı; cfg.atesSon'dan sonra yavaşça kora döner
    if KUL:
        a_s = cfg.get("atesSon")
        guc = 1 - 0.55 * np.clip((t - a_s) / 600, 0, 1) if a_s else np.ones(n)
        g = rng.standard_normal(n)
        ug = lp(g, 160, 2) * (0.75 + 0.25 * np.sin(2 * np.pi * t / 5.3) * np.sin(2 * np.pi * t / 2.1))
        out += pan(ug * 0.5 * guc, -0.25)
        cit = np.zeros(n)
        for _ in range(int(7 * (b1 - b0))):
            i0 = int(rng.integers(0, n)); L = int(SR * rng.uniform(0.002, 0.012))
            if i0 + L >= n: continue
            e = np.exp(-np.arange(L) / (L / 4)) * rng.uniform(0.15, 1) ** 2
            cit[i0:i0 + L] += rng.standard_normal(L) * e
        for _ in range(int((b1 - b0) / 5)):  # ara sıra daha belirgin odun patlaması
            i0 = int(rng.integers(0, n)); L = int(SR * 0.03)
            if i0 + L < n: cit[i0:i0 + L] += rng.standard_normal(L) * np.exp(-np.arange(L) / (L / 6)) * 1.6
        cit = bp(cit, 900, 7000)
        out += pan(cit * 0.07 * guc, -0.25)

    # uzak çan (kar): cfg.can zamanlarında 3-5 vuruş, yankılı ve kısık
    for i, tc in enumerate(cfg.get("can", [])):
        if tc + 40 < b0 or tc > b1:
            continue
        cr = np.random.default_rng(700 + i); f0 = mtof(cr.choice([55, 57, 60]))
        for v in range(int(cr.integers(3, 6))):
            koy(can(f0) * 0.05, tc + v * 3.2, 0.45)

    # tente damlası
    L = int(0.25 * SR); tt = np.arange(L) / SR
    for i, td in enumerate([] if KURU else cfg.get("damla", [])):
        ta = td + DUSUS
        if ta + 0.25 < b0 or ta > b1:
            continue
        x = -4.4 + jshash(i + 1) * 3.6
        f = 900 + 500 * np.exp(-tt * 40)
        plip = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 28) * 0.22
        plip += hp(np.random.default_rng(i).standard_normal(L), 3000) * np.exp(-tt * 120) * 0.08
        koy(plip, ta, ekran_x(x, -0.24))

    # geçen arabalar
    for j, (s, ser, _) in enumerate(cfg.get("araba", [])):
        if s + 18 < b0 or s > b1:
            continue
        L = int(18 * SR); ts = np.arange(L) / SR
        x = 26 - ts * 3 if ser > 0 else -26 + ts * 3
        z = 2.0 if ser > 0 else 5.0
        yakin = 1 / (1 + ((x + 1.5) ** 2 + (z + 1.5) ** 2) / 10)
        g = np.random.default_rng(500 + j).standard_normal(L)
        m = (bp(g, 700, 5000) * 0.9 + lp(g, 300) * 0.8 + np.sin(2 * np.pi * np.cumsum(55 + 6 * np.sin(ts)) / SR) * 0.25) * yakin * 0.5
        if KAR:  # karda boğuk teker sesi
            m = lp(m, 900) * 0.8
        m *= np.minimum(1, np.minimum(ts, 18 - ts) / 2)
        i0 = int(round(s * SR)) - i_b; a, b = max(0, i0), min(n, i0 + L)
        if a < b:
            p = np.clip(ekran_x(x[a - i0:b - i0], z) / 2, -1, 1)
            out[a:b] += pan(m[a - i0:b - i0], p)

    # müzik
    if M:
        kuru = np.zeros((n, 2))
        vurus = 60 / M["bpm"]; akor_s = vurus * 8
        for k in range(max(0, int((b0 - 12) // akor_s)), int(b1 // akor_s) + 1):
            ak = M["akorlar"][k % len(M["akorlar"])]; t0 = k * akor_s
            mr = np.random.default_rng(M.get("tohum", 3) * 100003 + k)
            Lp = int((akor_s + 3) * SR); tp = np.arange(Lp) / SR
            zarf = np.minimum(1, tp / 2.5) * np.minimum(1, np.maximum(0, (akor_s + 3 - tp) / 3))
            pad = sum(np.sin(2 * np.pi * mtof(q) * tp * (1 + d)) for q in ak for d in (-0.0025, 0.0025)) / (2 * len(ak))
            koy(lp(pad, 1500) * zarf * M.get("pad", 0.25), t0, 0, kuru)
            Lb = int(akor_s * SR); tb = np.arange(Lb) / SR
            koy(np.sin(2 * np.pi * mtof(ak[0] - 12) * tb) * np.exp(-tb * 0.5) * np.minimum(1, tb / 0.05) * M.get("bas", 0.22), t0, 0, kuru)
            for j, q in enumerate(ak[1:]):
                koy(ep(mtof(q), 5, 0.12), t0 + j * 0.07, -0.2 + 0.15 * j, kuru)
            for b_ in range(8):
                if mr.random() < M.get("yogunluk", 0.4):
                    q = M["olcek"][mr.integers(len(M["olcek"]))]
                    ofs = (b_ + (0.5 if mr.random() < 0.3 else 0)) * vurus
                    ins = celesta if M.get("ses") == "celesta" else ep
                    koy(ins(mtof(q), 4, mr.uniform(0.08, 0.15) * (0.8 if ins is celesta else 1)), t0 + ofs, mr.uniform(-0.4, 0.4), kuru)
        islak = np.stack([fftconvolve(kuru[:, k], IR[k])[:n] for k in range(2)], 1)
        out += lp(kuru * 0.75 + islak * 0.9, 7000) * M.get("seviye", 1.0)

    # binaural (mutlak zamana bağlı faz → bloklar arası kesintisiz)
    BN = cfg.get("binaural")
    if BN:
        ta, fark, kaz = BN
        out[:, 0] += np.sin(2 * np.pi * ta * t) * kaz
        out[:, 1] += np.sin(2 * np.pi * (ta + fark) * t) * kaz
    return out


# bloklar: her blok ON sn erken başlar; örtüşen kısım önceki bloğun sonuyla çapraz geçilir
son = np.zeros((NT, 2), np.int16)
kazanc = None
onceki = None
b = 0.0; bi = 0
while b < SURE:
    b0, b1 = max(0.0, b - ON), min(SURE, b + BLOK)
    x = blok(b0, b1, bi)
    if kazanc is None:
        kazanc = 0.85 / (np.abs(x).max() + 1e-9) * (0.5 if FRK or PAD else 1)
    x *= kazanc
    nO = int(round((b - b0) * SR))
    if onceki is not None and nO > 0:
        w = np.linspace(0, 1, nO)[:, None]
        x[:nO] = onceki[-nO:] * (1 - w) + x[:nO] * w
    i0 = int(round(b0 * SR)); m = min(len(x), NT - i0)
    son[i0:i0 + m] = (np.tanh(x[:m]) * 32767).astype(np.int16)  # yumuşak sınırlayıcı
    onceki = x[-int(ON * SR):].copy()
    b += BLOK; bi += 1
    print(f"ses: {b1:.0f}/{SURE} sn", flush=True)

f = int(min(1.5, SURE / 4) * SR)
son[:f] = (son[:f] * np.linspace(0, 1, f)[:, None]).astype(np.int16)
son[-f:] = (son[-f:] * np.linspace(1, 0, f)[:, None]).astype(np.int16)
os.makedirs(os.path.dirname(sys.argv[2]) or ".", exist_ok=True)
if son.nbytes < float(os.environ.get('WAV_SINIR', 3.9e9)): wavfile.write(sys.argv[2], SR, son)
else:  # WAV 4 GB sınırı (~6 saat üstü): aynı ada FLAC yazılır, ffmpeg içerikten tanır
    import subprocess
    q = subprocess.Popen([os.environ.get("FFMPEG", "ffmpeg"), "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", "-", "-f", "flac", sys.argv[2]], stdin=subprocess.PIPE)
    for i in range(0, NT, SR * 60): q.stdin.write(son[i:i + SR * 60].tobytes())
    q.stdin.close(); assert q.wait() == 0, "ffmpeg flac"
print("ses:", sys.argv[2], f"{SURE} sn")
