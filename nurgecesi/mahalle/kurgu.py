"""python nurgecesi/mahalle/kurgu.py 1 <ses klasörü> <çıktı.wav> → iso/sahneler/ng_mahalle1.json + ses miksi (ağır anlatım, kar rüzgârı, bekçi adımı, uzak su, çok seyrek ney/tanbur benzeri tel)."""
import json, os, subprocess, sys, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, sosfiltfilt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from ses import bolumler
K = os.path.dirname(os.path.abspath(__file__)); SR = 48000; HIZ = .9; ARA, BOL, KUYRUK, SURE = 1.55, 7., 4., 2700.
# (bölüm, paragraf başı, bakış, ışık, ek)
R = lambda a, b, **k: dict(rec=[a, b], **k); I = lambda ad: dict(insan=ad)
C = [(1, "Bu gece İstanbul", "ust", "gece", R(-54, -40)), (1, "Yerine iyice", "halic", "gece", {}), (1, "Şimdi yokuşun", "sokakA", "gece", R(-38, -26)), (1, "Kar yağarken", "catilar", "gece", {}), (1, "O yıllarda", "sokakB", "gece", R(-30, -20)), (1, "Recep bir an", "cinar", "gece", R(-55, -55, recYon=0.3)),
 (2, "Sabah olduğunda", "catilar", "sabah", {}), (2, "Deftere bir ev", "imam", "sabah", {}), (2, "Hasan Efendi pencereye", "imam2", "sabah", {}), (2, "Sonunda tahta", "catilar2", "gunduz", {}), (2, "Yan bahçenin", "imam", "gunduz", {}),
 (3, "Öğleye doğru", "kuyu", "gunduz", I("kuyu")), (3, "Aralarında en", "halic", "gunduz", {}), (3, "Veli mahallede", "ust", "gunduz", I("kuyu")), (3, "O gün Veli", "ummu", "gunduz", {}), (3, "Akşam olurken", "sokakA", "aksam", I("kuyu")),
 (4, "Üçüncü akşam", "ust", "gece", R(-50, -40)), (4, "O yüzyılın", "boza", "gece", I("boza")), (4, "On maşrapa", "catilar", "gece", {}), (4, "Bakır maşrapaları", "boza2", "gece", I("boza")), (4, "Dışarıda kar", "sokakB", "gece", R(-34, -14)),
 (5, "Bu mahallede hayal", "halic2", "aksam", {}), (5, "Mahallenin çocukları", "kuyu2", "gunduz", {}), (5, "Kardan bir duvar", "oda", "sabah", {}), (5, "Sonra yukarıdan", "sokakA", "aksam", R(-39, -33, dur=.4)),
 (6, "Sekizinci gün", "imam2", "sabah", {}), (6, "Şehirde yiyecek", "halic", "sabah", {}), (6, "Mahalle şimdilik", "catilar2", "sabah", {}), (6, "Sonra odunu", "ust2", "aksam", {}), (6, "Hasan Efendi bunun", "sokakA", "gece", R(-40, -24)), (6, "Ümmügülsüm Hatun kapısının", "ummu2", "sabah", {}),
 (7, "Karın on birinci", "mescit", "aksam", {}), (7, "O tarihte", "mescit2", "kandil", {}), (7, "Kar o saatte", "serefeUst", "kandil", {}), (7, "Mescidin içi", "mescit", "kandil", {}), (7, "Okuma bitince", "cemaat", "kandil", I("mescit")), (7, "O gece mahallede", "serefeUst2", "kandil", {}),
 (8, "Kar ertesi", "halic", "aksam", {}), (8, "Burada bir", "buzUst", "buz", I("buz")), (8, "Haberi mahalleye", "kuyu", "buz", I("kuyu")), (8, "Yirmi kişi", "buzUst2", "buz", I("buz")), (8, "Kıyıyı izleyerek", "buzdan", "buz", I("buz")), (8, "O gece Recep", "halic2", "son", {}),
 (9, "Buzun tam", "catilar2", "buz", {}), (9, "Yolun iki", "kuyu2", "buz", {}), (9, "Kayıkçılar", "halic", "aksam", {}), (9, "Boğaz sonra", "serefeUst", "son", {}), (9, "Şimdi yeniden", "sokakA", "son", R(-40, -30)), (9, "İmamın evinde", "imam", "son", {}), (9, "Bozacı Yusuf", "catilar", "son", {}), (9, "Ümmügülsüm Hatun", "ummu", "son", {}), (9, "Yokuşun dibindeki", "sokakB", "son", R(-32, -20, dur=.35)), (9, "Bu mahalleye", "ust", "son", R(-46, -46))]
ES = {"ust": "ust2", "sokakA": "sokakB", "sokakB": "sokakA", "ust2": "ust", "serefeUst2": "serefeUst"}
def es(k): return ES.get(k) or (k[:-1] if k.endswith("2") else k + "2")
def main():
    no, kl, cik = sys.argv[1:4]; B = bolumler(no); FF = os.environ.get("FFMPEG") or __import__("imageio_ffmpeg").get_ffmpeg_exe(); T = 5.; Y = {}; bas = {}; an = np.zeros(int(SURE * SR), "f4"); bolT = []
    for i, (_, P) in enumerate(B, 1):
        bolT.append(T)
        for j, p in enumerate(P):
            h = subprocess.run([FF, "-v", "error", "-i", f"{kl}/b{i}_{j}.wav", "-af", f"atempo={HIZ},silenceremove=start_periods=1:start_threshold=-46dB:start_silence=0.06,areverse,silenceremove=start_periods=1:start_threshold=-46dB:start_silence=0.12,areverse", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout
            x = np.frombuffer(h, "f4").copy(); assert len(x) > SR * .25, (i, j, p); f = int(.03 * SR); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f); a = int(T * SR); an[a:a + len(x)] += x; Y[i, j] = (T, len(x) / SR); bas[i, j] = p; T += len(x) / SR + ARA * (1 + .25 * (i > 6)) + (.8 if len(p) < 60 and i == 9 else 0)
        T += BOL - ARA
    son = T; bul = lambda b, s: next((Y[k][0], k) for k in Y if k[0] == b and bas[k].startswith(s))
    bs = [0.] + [bul(c[0], c[1])[0] - 1.6 for c in C[1:]]; assert bs == sorted(bs), "sıra"; kt = son + KUYRUK
    PL = [{"t": [round(a, 2), round(b, 2)], "kam": [c[2], es(c[2])], "isik": c[3], **c[4]} for c, a, b in zip(C, bs, bs[1:] + [kt])]
    n = 5; g = (SURE - kt) / n; PL += [{"t": [round(kt + g * q, 2), round(kt + g * (q + 1), 2)], "kam": k, "isik": "son"} for q, k in enumerate([["halic", "halic2"], ["catilar", "catilar2"], ["serefeUst2", "serefeUst"], ["halic2", "halic"], ["catilar2", "catilar"]])]
    t = lambda s: round(sum(bul(9, s)[0:1]) + Y[bul(9, s)[1]][1] - 1.2, 2); sd = [[t("İmamın evinde"), "imam"], [t("Bozacı Yusuf"), "yusuf"], [t("Ümmügülsüm Hatun"), "ummu"], [round(son, 2), "hepsi"]]
    json.dump({"sahne": "ng_mahalle", "sure": SURE, "fps": 24, "buyut": "yumusak", "kis": [round(son - 60, 1), SURE - 60, .62], "sondur": sd, "yazi": [{"t": [2, 9], "s": ["Karda Kapanan Mahalle", "İstanbul, 24 Ocak 1621"]}, {"t": [bul(1, "Anlatacağım")[0], bul(1, "Anlatacağım")[0] + 12], "b": 34, "y": 960, "s": ["Kış ve tarihler kayıtlardan, mahalleli hayalî"]}], "plan": PL}, open(f"{K}/../../iso/sahneler/ng_mahalle{no}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    N = len(an); an *= .1 / np.sqrt(np.mean(an[np.abs(an) > .01] ** 2)); G = np.random.default_rng(1621); z = np.arange(N) / SR
    # yumuşak rüzgâr/kar: yavaş salınan, tiz yok; kar sahnesinde biraz fazla
    w = G.standard_normal(N + SR).astype("f4"); s1 = sosfilt(butter(2, [90, 420], "band", fs=SR, output="sos"), w).astype("f4"); s2 = sosfilt(butter(1, [400, 1500], "band", fs=SR, output="sos"), w).astype("f4"); dg = (.62 + .25 * np.sin(z * .19 + 1.7 * np.sin(z * .053)) + .13 * np.sin(z * .47)).astype("f4")
    KY = {"gece": .9, "sabah": .75, "gunduz": .7, "aksam": .65, "kandil": .4, "buz": .55, "son": .3}; SU = {"son": 1.}; kt_, kv, sv = [], [], []
    for p in PL:
        for q in (p["t"][0] + 2, p["t"][1] - 2): kt_.append(q); kv.append(KY[p["isik"]]); sv.append(1. if p["isik"] == "son" and p["t"][0] > bolT[8] else 0.)
    kz = np.interp(z, kt_, kv).astype("f4"); su = np.interp(z, kt_, sv).astype("f4"); amb = np.zeros((N, 2), "f4"); amb[:, 0] = (s1[:N] * .085 + s2[:N] * .018) * dg * kz; amb[:, 1] = (s1[SR // 2:SR // 2 + N] * .085 + s2[SR // 2:SR // 2 + N] * .018) * dg * kz
    lap = (np.clip(np.sin(z * 2 * np.pi / 9.5 + 1.2 * np.sin(z * .11)), 0, 1) ** 2).astype("f4"); d = sosfilt(butter(1, [250, 1100], "band", fs=SR, output="sos"), w[:N]).astype("f4") * lap * su * .05; amb[:, 0] += d; amb[:, 1] += np.roll(d, 700); del s1, s2, w
    def koy(b, t, x, k, p=0.):
        i = int(t * SR); m = min(len(x), N - i)
        if m > 0: b[i:i + m, 0] += x[:m] * k * np.sqrt((1 - p) / 2); b[i:i + m, 1] += x[:m] * k * np.sqrt((1 + p) / 2)
    def adim(tas):  # karda gıcırtı ya da ıslak taş
        q = np.arange(int(.34 * SR)) / SR; h = G.standard_normal(len(q)); f = [140, 700] if tas else [260, 1500]; return sosfiltfilt(butter(1, f, "band", fs=SR, output="sos"), h) * np.exp(-q * (30 if tas else 13)) * np.minimum(1, q / (.01 if tas else .05))
    for p in PL:
        if "rec" not in p or p["rec"][0] == p["rec"][1]: continue
        a, b = p["t"]; b = a + (b - a) * p.get("dur", 1); q = a + 2
        while q < b - 2: koy(amb, q, adim(p["isik"] == "son"), .075 * G.uniform(.7, 1), G.uniform(-.2, .2)); q += 1.257 + G.uniform(-.03, .03)
    # tel: bölüm aralarında ve kuyruğun başında, pes ve yumuşak; hüseynî benzeri diziden
    def tel(f, d=6.): q = np.arange(int(d * SR)) / SR; return (np.sin(2 * np.pi * f * q) + .28 * np.sin(4 * np.pi * f * q) * np.exp(-q * 1.6) + .08 * np.sin(6 * np.pi * f * q) * np.exp(-q * 3)) * np.exp(-q * .85) * np.minimum(1, q / .02)
    DZ = [146.8, 163.5, 174.6, 196, 220, 243.5, 261.6]; mz = np.zeros((N, 2), "f4")
    def cumle(t0, uz, k):
        q = t0; i = 4
        while q < t0 + uz: koy(mz, q, tel(DZ[i]), k * G.uniform(.75, 1), G.uniform(-.3, .3)); i = int(np.clip(i + G.choice([-2, -1, -1, 1, 1, 2]), 0, 6)); q += G.choice([1.4, 2.1, 2.8])
        koy(mz, q, tel(DZ[0] / 2, 9), k * 1.3)
    cumle(.5, 5, .05)
    for q in bolT[1:]: cumle(q - 6.5, 5, .045)
    for q in np.arange(son + 8, son + 240, 38): cumle(q, 13, .04 * (1 - (q - son) / 300))
    y = an[:, None] + amb * .8 + mz; del amb, mz; f = int(14 * SR); y[-f:] *= np.linspace(1, 0, f)[:, None] ** 1.5; y[:SR] *= np.linspace(0, 1, SR)[:, None]; tp = float(np.abs(y).max()); y *= min(1.5, .85 / tp); wavfile.write(cik, SR, (y * 32767).astype(np.int16))
    print("anlatım sonu", round(son, 1), "çekim", len(PL), "tepe", round(tp, 2), "bölümler", [f"{int(q // 60)}:{int(q % 60):02d}" for q in bolT])
if __name__ == "__main__": main()
