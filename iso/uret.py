"""Uzun iso videosu ayarı üretir: olaylar (araba, yaya, damla, yudum), kamera planları,
yağmur/pencere değişimi saate yayılır. Aynı tohum = aynı video.
Kullanım: python iso/uret.py iso/sahneler/sokak.json iso/videolar/002_rainy_street.json --sure 3600 --tohum 2
--ek taslak/002.json: video başlığı, küçük resim, müzik gibi alanlar."""
import argparse, json, random

ap = argparse.ArgumentParser()
ap.add_argument("taban"); ap.add_argument("cikti")
ap.add_argument("--sure", type=float, default=3600); ap.add_argument("--tohum", type=int, default=1)
ap.add_argument("--ek", help="üstüne yazılacak alanlar (yt, thumb, muzik...)")
ap.add_argument("--tilavet", help="tilavet.py hazirla çıktısı: süre buradan, ses+altyazı (Nur Gecesi)")
a = ap.parse_args()
c = json.load(open(a.taban, encoding="utf-8"))
if a.ek:
    c.update(json.load(open(a.ek, encoding="utf-8")))
r = random.Random(a.tohum)
S = a.sure
if a.tilavet:
    c["tilavet"] = json.load(open(a.tilavet, encoding="utf-8")); S = c["tilavet"]["sure"]


def dizi(bas, aralik, f):
    out, t = [], bas
    while t < S - 20:
        out.append(f(round(t, 2))); t += r.uniform(*aralik)
    return out


c["sure"] = S
c["sahne"] = c.get("sahne", c.get("ad", "sokak"))
c["araba"] = dizi(3, (45, 150), lambda t: [t, r.choice([1, -1]), r.randrange(3)])
c["yaya"] = dizi(0, (50, 140), lambda t: [t, r.choice([-0.2, 7.6]), r.choice([1, -1]), round(r.uniform(.9, 1.3), 2), r.randrange(3)])
c["damla"] = [] if c.get("ortam") == "kar" else dizi(2, (2, 7), lambda t: t)
if c.get("ortam") == "kulube":  # orman kulübesi: araba/yaya yok, saçak damlası seyrek; gece ilerledikçe ateş kora, lamba söner
    c["araba"], c["yaya"] = [], []
    c["damla"] = dizi(4, (5, 14), lambda t: t)
    c["atesSon"] = round(S * .55); c["lambaSon"] = round(S * .8)
if c.get("ortam") == "kar":
    c["can"] = dizi(90, (420, 900), lambda t: t)  # uzak çan, 7-15 dk arayla
c["yudum"] = dizi(25, (120, 260), lambda t: t)
# yağmur yoğunluğu: 6-10 dk'da bir yumuşak değişim
yk, t = [[0, 1.0]], 0
while t < S:
    t = min(S, t + r.uniform(360, 600)); yk.append([round(t), round(r.uniform(.55, 1.15), 2)])
yk[-1][1] = 1.0
c["yagmur"] = yk
c["pencere"] = [S * .17, S * .92]   # komşu pencereler bu aralıkta tek tek söner
c["ustSon"] = round(S * .66)        # kafenin üst kat ışığı
# kamera: hazır planlar arasında 45-80 sn'de yumuşak geçiş; ilk ve son = genel plan (döngü)
P = c.get("planlar") or {
    "genel": [42, 30, -1.5, 2.4, -1.5, 9], "figur": [38, 28, -2.4, 1.3, -0.9, 4.2], "neon": [47, 30, -0.4, 1.6, -1.6, 4.8],
    "kavsak": [44, 31, 1.0, 2.0, 1.0, 7.5], "solSokak": [40, 30, -9, 2.5, -0.5, 6.5], "cati": [45, 34, -3, 6, -3.5, 5.5],
    "durak": [42, 29, -6, 1.5, 7, 5], "yuksek": [42, 36, -3, 3, -3, 11]}
adlar = list(P)
kk, t, son, isimler = [[0] + P["genel"]], 0, "genel", ["genel"]
while True:
    t += r.uniform(45, 80)
    if t > S - 50:
        break
    ad = r.choice([x for x in adlar if x != son]); son = ad
    v = P[ad][:]
    v[0] += r.uniform(-2, 2); v[2] += r.uniform(-.4, .4); v[4] += r.uniform(-.4, .4); v[5] *= r.uniform(.93, 1.07)
    kk.append([round(t, 1)] + [round(x, 2) for x in v]); isimler.append(ad)
kk.append([S] + P["genel"])
c["kamera"] = kk
c.pop("planlar", None)
th = c.get("thumb")
if th and th.get("t") is None:  # küçük resim: istenen planın ilk anahtar karesi
    i = isimler.index(th.get("plan", "genel")) if th.get("plan", "genel") in isimler else 0
    th["t"] = kk[i][0]
json.dump(c, open(a.cikti, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(a.cikti, f"araba {len(c['araba'])}, yaya {len(c['yaya'])}, damla {len(c['damla'])}, kamera {len(kk)}")
