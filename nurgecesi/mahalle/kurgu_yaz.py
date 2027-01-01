"""Yaz gecesi (2. hikâye). python nurgecesi/mahalle/kurgu_yaz.py 2 <ses klasörü> <çıktı.wav> → iso/sahneler/ng_mahalle2.json + miks (cırcır böceği, yaprak rüzgârı, su, katır çanı, adım, seyrek tel)."""
import json, os, subprocess, sys, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, sosfiltfilt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from ses import bolumler; from kurgu import es as es_
K = os.path.dirname(os.path.abspath(__file__)); SR = 48000; HIZ = .9; ARA, BOL, KUYRUK, SURE = 1.55, 7., 4., 2400.
R = lambda a, b, **k: dict(rec=[a, b], **k); I = lambda ad, **k: dict(insan=ad, **k); KR = dict(yer="karlik"); KK = dict(yer="karlik", kis=True, insan="karcilar"); DG = lambda x: dict(yer="dag", insan="katirci", takip=.62, x0=x)
C = [(1, "Yine aynı", "ust", "ygece", R(-54, -42)), (1, "Hava bütün", "catilar", "ygece", {}), (1, "Sen de yerine", "suda", "ygece", {}), (1, "İlk gelişimizde", "catilar2", "gece", dict(kis=True)), (1, "Yokuşun başında", "cinar", "ygece", R(-55, -55, recYon=.3)), (1, "Çınar da başka", "halic", "ygece", {}), (1, "Recep yürümeye", "sokakA", "ygece", R(-38, -22)), (1, "Bu gece saydıkça", "serefeUst", "ygece", {}),
 (2, "Sıcakta ev", "imam", "ygece", {}), (2, "Köşedeki incir", "imam2", "ygece", {}), (2, "Hatice sırtüstü", "catilar2", "ygece", {}), (2, "Hepsi değil", "sokakB", "ygece", R(-30, -18)), (2, "Hatice'nin artık", "halic2", "ygece", {}),
 (3, "Recep doğru", "karlikUz", "yaksam", KR), (3, "Bu işi bize", "halic", "yaksam", {}), (3, "Karlık kışın", "karlikUz", "sabah", KK), (3, "Kuyuya inen", "karlik", "sabah", KK), (3, "İlk bakışta", "karlik2", "yogle", KR), (3, "Kar böylece", "karlikUz2", "yogle", KR), (3, "O kışı düşün", "karlik", "ygece", KR),
 (4, "Bir de daha", "catilar", "yogle", {}), (4, "Dağın yukarısında", "dagUz", "ydag", DG(-60)), (4, "Gözünün önüne", "dag", "ydag", DG(-30)), (4, "Çamların arasından", "dagUz2", "ydag", DG(25)), (4, "İskelede kayıklar", "suda2", "ygece", {}), (4, "Bu işin derdi", "halic2", "yaksam", {}), (4, "Buz saraya", "serefeUst", "yogle", {}), (4, "Düşün, biri", "kuyu2", "yogle", {}),
 (5, "Ertesi gün", "catilar2", "yogle", {}), (5, "Yazları şerbet", "boza", "yogle", I("boza")), (5, "Yusuf bir testiyi", "boza2", "yogle", I("boza")), (5, "Yokuşun altından", "sokakA", "yogle", I("kuyu")), (5, "İkisi de güldü", "boza", "yaksam", I("boza")), (5, "Salih cevabı", "ust", "yaksam", {}),
 (6, "O akşamüstü", "ummu", "yaksam", {}), (6, "Safiye bunu", "kuyu", "yaksam", I("kuyu")), (6, "Kar satan", "halic", "yaksam", {}), (6, "Veli ömründe", "sokakB", "yaksam", {}), (6, "Yusuf onu", "sokakA", "yaksam", I("kuyu")),
 (7, "Keçeyi kuyunun", "kuyuK", "yaksam", I("karbasi")), (7, "Hatice öne", "kuyuK2", "yaksam", I("karbasi")), (7, "Recep fenerini", "kuyuK", "ygece", I("karbasi", **R(5.35, 5.35, recX=-3.35, recYon=3.0))), (7, "Ümmügülsüm Hatun sedirde", "ummu", "ygece", {}), (7, "Yukarıda kalan", "kuyuK2", "ygece", I("karbasi", **R(5.35, 5.35, recX=-3.35, recYon=3.0))), (7, "Kaça aldın", "ust2", "ygece", {}),
 (8, "Rüzgâr gece", "cinar2", "ygece", R(-55, -55, recYon=.3)), (8, "Recep o saatte", "sokakB", "ygece", R(-30, -14)), (8, "Su karşılarındaydı", "suda", "ygece", {}), (8, "Ay Galata'nın", "halic", "ygece", {}), (8, "Veli yere", "suda2", "ygece", {}), (8, "Bir süre orada", "serefeUst2", "ygece", {}), (8, "Yokuşu ağır", "sokakA", "ygece", R(-22, -32)),
 (9, "Serinlik eve", "catilar", "yson", {}), (9, "Belki sen de", "suda", "yson", {}), (9, "İmamın avlusunda", "imam", "yson", {}), (9, "Bozacı Yusuf", "catilar2", "yson", {}), (9, "Ümmügülsüm Hatun", "ummu", "yson", {}), (9, "Yokuşun dibindeki", "sokakB", "yson", {}), (9, "Haliç'in yukarısında", "karlik", "yson", KR), (9, "Recep çınarın", "cinar", "yson", R(-55, -55, recYon=.3)), (9, "Bu mahalleye", "ust", "yson", R(-46, -46))]
es = lambda k: {"ust2": "ust", "karlikUz2": "karlikUz"}.get(k) or es_(k)
def main():
    no, kl, cik = sys.argv[1:4]; B = bolumler(no); FF = os.environ.get("FFMPEG") or __import__("imageio_ffmpeg").get_ffmpeg_exe(); T = 5.; Y = {}; bas = {}; an = np.zeros(int(SURE * SR), "f4"); bolT = []
    for i, (_, P) in enumerate(B, 1):
        bolT.append(T)
        for j, p in enumerate(P):
            h = subprocess.run([FF, "-v", "error", "-i", f"{kl}/b{i}_{j}.wav", "-af", f"atempo={HIZ},silenceremove=start_periods=1:start_threshold=-46dB:start_silence=0.06,areverse,silenceremove=start_periods=1:start_threshold=-46dB:start_silence=0.12,areverse", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
            x = np.frombuffer(h, "f4").copy(); assert len(x) > SR * .25, (i, j, p); f = int(.03 * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); a = int(T * SR); an[a:a + len(x)] += x; Y[i, j] = (T, len(x) / SR); bas[i, j] = p; kisa = len(p) < 45 and i < 9; T += len(x) / SR + (.95 if kisa else ARA * (1 + .25 * (i > 7))) + (.8 if len(p) < 60 and i == 9 else 0)
        T += BOL - ARA
    son = T; bul = lambda b, s: next((Y[k][0], k) for k in Y if k[0] == b and bas[k].startswith(s)); bs = [0.] + [bul(c[0], c[1])[0] - 1.6 for c in C[1:]]; assert bs == sorted(bs), "sıra"; kt = son + KUYRUK; assert kt < SURE - 240, kt
    PL = [{"t": [round(a, 2), round(b, 2)], "kam": [c[2], es(c[2])], "isik": c[3], **c[4]} for c, a, b in zip(C, bs, bs[1:] + [kt])]
    KY_ = [["suda", "suda2"], ["catilar", "catilar2"], ["halic", "halic2"], ["karlikUz", "karlikUz2"], ["suda2", "suda"]]; g = (SURE - kt) / 5; PL += [{"t": [round(kt + g * q, 2), round(kt + g * (q + 1), 2)], "kam": k, "isik": "yson", **(KR if k[0][:3] == "kar" else {})} for q, k in enumerate(KY_)]
    t = lambda s: round(bul(9, s)[0] + Y[bul(9, s)[1]][1] - 1.2, 2); sd = [[t("İmamın avlusunda"), "imam"], [t("Bozacı Yusuf"), "yusuf"], [t("Ümmügülsüm Hatun"), "ummu"], [round(son, 2), "hepsi"]]; b0 = bul(1, "İlk gelişimizde")[0]
    json.dump({"sahne": "ng_mahalle", "yaz": True, "sure": SURE, "fps": 24, "buyut": "yumusak", "kis": [round(son - 60, 1), SURE - 60, .62], "sondur": sd, "yazi": [{"t": [2, 9], "s": ["Ağustosta Satılan Kar", "İstanbul, 30 Ağustos 1621"]}, {"t": [b0 + 8, b0 + 20], "b": 34, "y": 960, "s": ["Kar ticareti kayıtlardan, mahalleli hayalî"]}], "plan": PL}, open(f"{K}/../../iso/sahneler/ng_mahalle{no}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    N = len(an); an *= .1 / np.sqrt(np.mean(an[np.abs(an) > .01] ** 2)); G = np.random.default_rng(1630); z = (np.arange(N) / SR).astype("f8"); bp = lambda x, lo, hi, o=2: sosfilt(butter(o, [lo, hi], "band", fs=SR, output="sos"), x).astype("f4"); amb = np.zeros((N, 2), "f4"); w = G.standard_normal(N + SR).astype("f4")
    yer = lambda p: "dag" if p.get("yer") == "dag" else "kis" if p.get("kis") else "su" if p["kam"][0][:4] in ("suda", "hali") else "kir" if p.get("yer") == "karlik" else "mah"
    def egri(f): X = [q for p in PL for q in (p["t"][0] + 1.5, p["t"][1] - 1.5)]; V = [f(p) for p in PL for _ in "ab"]; return np.interp(z, X, V).astype("f4")
    gun = lambda p: p["isik"] == "yogle"; sek8 = bolT[7]
    # cırcır böcekleri: her biri kendi perdesinde 3 vuruşlu kısa öbekler; uzak, yumuşak, tizi kısık
    cr = egri(lambda p: 0 if p.get("kis") else {"dag": .75, "su": .28, "kir": 1., "mah": .7}[yer(p)] * (.35 if gun(p) else .75 if p["isik"] == "yaksam" else .8 if p["isik"] == "yson" else 1))
    for f, per, pan, k in ((3350, .92, -.7, .8), (3720, 1.13, .6, .7), (3050, 1.37, .1, .55), (4010, .78, -.25, .35), (3520, 1.61, .85, .45)):
        fz = (z / per + .12 * np.sin(z * .07 + f)) % 1; zarf = np.zeros(N, "f4"); [np.maximum(zarf, np.clip(1 - np.abs(fz - m) / .035, 0, 1).astype("f4") ** 1.5, out=zarf) for m in (.10, .19, .28)]; nef = (.5 + .5 * np.sin(z * (.05 + f % 7 * .006) + f)).astype("f4") ** .7; s = (np.sin(2 * np.pi * f * z + .6 * np.sin(2 * np.pi * 31 * z)) * zarf * nef * k * .0075).astype("f4") * cr; amb[:, 0] += s * np.sqrt((1 - pan) / 2); amb[:, 1] += s * np.sqrt((1 + pan) / 2)
    # yaprak rüzgârı: 8. bölümde gelir, sonda nefes gibi
    rz = egri(lambda p: .55 if p.get("kis") else .75 if p["t"][0] >= sek8 - 2 else .45 if yer(p) == "dag" else .14); nf = (np.clip(np.sin(z * 2 * np.pi / 13 + 1.1 * np.sin(z * .09)), -.3, 1) * .5 + .5).astype("f4") ** 1.6
    for c, o in ((0, 0), (1, SR // 2)): amb[:, c] += (bp(w[o:o + N], 110, 520) * .075 + bp(w[o:o + N], 900, 3200, 1) * .018) * rz * (.25 + .75 * nf)
    # su
    su = egri(lambda p: 0 if p.get("kis") else 1. if yer(p) == "su" else .35 if p["isik"] == "yson" and yer(p) != "kir" else .0); lap = (np.clip(np.sin(z * 2 * np.pi / 6.1 + 1.4 * np.sin(z * .13)), 0, 1) ** 2 * .8 + .2).astype("f4"); d = bp(w[:N], 260, 1200, 1) * lap * su * .045; amb[:, 0] += d; amb[:, 1] += np.roll(d, 900); del w, d
    def koy(b, t, x, k, p=0.):
        i = int(t * SR); m = min(len(x), N - i)
        if m > 0: b[i:i + m, 0] += x[:m] * k * np.sqrt((1 - p) / 2); b[i:i + m, 1] += x[:m] * k * np.sqrt((1 + p) / 2)
    def adim(tas, u=.34): q = np.arange(int(u * SR)) / SR; f = [140, 700] if tas else [200, 1100]; return sosfiltfilt(butter(1, f, "band", fs=SR, output="sos"), G.standard_normal(len(q))) * np.exp(-q * (30 if tas else 22)) * np.minimum(1, q / .01)
    can = lambda f: (lambda q: (np.sin(2 * np.pi * f * q) + .45 * np.sin(2 * np.pi * f * 2.41 * q) * np.exp(-q * 5) + .2 * np.sin(2 * np.pi * f * 3.9 * q) * np.exp(-q * 9)) * np.exp(-q * 3.2) * np.minimum(1, q / .006))(np.arange(int(1.6 * SR)) / SR)
    tahta = lambda: (lambda q: sosfiltfilt(butter(1, [220, 620], "band", fs=SR, output="sos"), G.standard_normal(len(q))) * np.exp(-q * 26) * np.minimum(1, q / .008))(np.arange(int(.3 * SR)) / SR)
    for p in PL:
        a, b = p["t"]
        if "rec" in p and p["rec"][0] != p["rec"][1]:
            q = a + 2
            while q < b - 2: koy(amb, q, adim(True), .07 * G.uniform(.7, 1), G.uniform(-.2, .2)); q += 1.257 + G.uniform(-.03, .03)
        if yer(p) == "dag":
            for m, (f, pn) in enumerate(((620, .3), (540, 0), (700, -.3), (585, -.5))):
                q = a + 1.5 + m * .4
                while q < b - 2: koy(amb, q, can(f * G.uniform(.995, 1.005)), .0085 * G.uniform(.4, 1), pn); q += 1.083 * G.choice([1, 1, 2]) + G.uniform(-.06, .06)
            q = a + 1.5
            while q < b - 1.5: koy(amb, q, adim(False, .2), .045 * G.uniform(.5, 1), G.uniform(-.5, .5)); q += G.uniform(.2, .36)
        if yer(p) == "su":
            q = a + G.uniform(3, 6)
            while q < b - 2: koy(amb, q, tahta(), .06 * G.uniform(.4, 1), G.uniform(-.6, .6)); q += G.uniform(5, 11)
    def tel(f, d=6.): q = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * f * q) + .28 * np.sin(4 * np.pi * f * q) * np.exp(-q * 1.6) + .08 * np.sin(6 * np.pi * f * q) * np.exp(-q * 3)) * np.exp(-q * .85) * np.minimum(1, q / .02)
    DZ = [146.8, 165.2, 185.0, 196, 220, 246.9, 261.6]; mz = np.zeros((N, 2), "f4")
    def cumle(t0, uz, k):
        q = t0; i = 4
        while q < t0 + uz: koy(mz, q, tel(DZ[i]), k * G.uniform(.75, 1), G.uniform(-.3, .3)); i = int(np.clip(i + G.choice([-2, -1, -1, 1, 1, 2]), 0, 6)); q += G.choice([1.4, 2.1, 2.8])
        koy(mz, q, tel(DZ[0] / 2, 9), k * 1.3)
    cumle(.5, 5, .05)
    for q in bolT[1:]: cumle(q - 6.5, 5, .045)
    for q in np.arange(son + 8, son + 240, 38): cumle(q, 13, .04 * (1 - (q - son) / 300))
    o_an = an.copy(); db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9); print("anlatım %.1f dB, ortam %.1f dB, kuyruk ortam %.1f dB" % (db(o_an[np.abs(o_an) > .01]), db(amb[:int(son * SR)]), db(amb[int(kt * SR):]))); del o_an
    y = an[:, None] + amb + mz; del amb, mz; f = int(14 * SR); y[-f:] *= np.linspace(1, 0, f)[:, None] ** 1.5; y[:SR] *= np.linspace(0, 1, SR)[:, None]; tp = float(np.abs(y).max()); y *= min(1.5, .85 / tp); wavfile.write(cik, SR, (y * 32767).astype(np.int16))
    print("anlatım sonu", round(son, 1), "çekim", len(PL), "tepe", round(tp, 2), "bölümler", [f"{int(q // 60)}:{int(q % 60):02d}" for q in bolT], "en uzun çekim", max((round(p["t"][1] - p["t"][0]), p["kam"][0]) for p in PL))
if __name__ == "__main__": main()
