"""Openverse'ten SADECE CC0 gerçek ses kaydı arar ve indirir (anahtar istemez).
python araclar/ses_bul.py <istek.json> <klasör>   istek: {"ad": ["arama 1", "arama 2", enFazlaSaniye]}
Çıktı: <klasör>/<ad>__<n>.wav (48 kHz) + kaynak.json (başlık, yazar, adres, lisans)."""
import sys, os, json, time, urllib.request, urllib.parse, subprocess, concurrent.futures as cf
istek, kl = json.load(open(sys.argv[1], encoding="utf-8")), sys.argv[2]; os.makedirs(kl, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (sound search script)"}
FF = os.environ.get("FFMPEG", "ffmpeg")
def al(u): return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40).read()
def bul(ad, sorgular, ust, kac=5):
    gor, L = set(), []
    for q in sorgular:
        time.sleep(4)   # anahtarsız sınır: dakikada ~20, günde ~200 arama
        try: d = json.loads(al("https://api.openverse.org/v1/audio/?" + urllib.parse.urlencode({"q": q, "license": "cc0", "page_size": 12, "source": "freesound"})))
        except Exception as e: print(ad, q, "HATA", e); continue
        k = 0
        for r in d["results"]:
            if r["license"] != "cc0" or r["id"] in gor or not 80 < (r["duration"] or 0) < ust * 1000: continue
            gor.add(r["id"]); L.append(r); k += 1
            if k >= kac: break
    return ad, L
kaynak = json.load(open(f"{kl}/kaynak.json", encoding="utf-8")) if os.path.exists(f"{kl}/kaynak.json") else {}
istek = {a: v for a, v in istek.items() if not any(k.startswith(a + "__") for k in kaynak)}   # bulunanları yeniden arama
sonuc = [bul(a, v[:-1], v[-1]) for a, v in istek.items()]   # arama sırayla: servisi yormadan
def indir(ad, i, r):
    y = f"{kl}/{ad}__{i}.wav"
    if not os.path.exists(y):
        ham = y + ".ham"; open(ham, "wb").write(al(r["url"]))
        # uzunsa ilk 40 sn yeter; yalnız ses akışı çözülür
        subprocess.run([FF, "-v", "error", "-y", "-i", ham, "-vn", "-t", "40", "-ar", "48000", "-ac", "2", y], check=True); os.remove(ham)
    return os.path.basename(y), {k: r.get(k) for k in ("title", "creator", "foreign_landing_url", "license", "duration")}
with cf.ThreadPoolExecutor(4) as p:
    for f in [p.submit(indir, a, i, r) for a, L in sonuc for i, r in enumerate(L)]:
        try: n, b = f.result(); kaynak[n] = b
        except Exception as e: print("indirilemedi", str(e)[:120])
json.dump(kaynak, open(f"{kl}/kaynak.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for a, L in sonuc: print(a, len(L))
