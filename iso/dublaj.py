"""Dublaj sesi: mevcut anlatımlı videonun her TTS bölümünü çevrilmiş metinle yeniden seslendirir, aynı zamanlamaya oturtur,
orijinal ortam + fon müziğiyle karıştırır → YouTube "ek ses kanalı" (çok dilli ses) için m4a.
Kullanım: python iso/dublaj.py iso/dublaj/en001_id.json [çıktı.m4a]
dublaj json: {plan, video, tilavet, dil, ses, metin:[TTS bölümü başına çeviri, sırayla], makam?}
Yerleştirme: bölüm orijinal başlangıcında (önceki bitmediyse 0,8 sn sonra) başlar; bir sonraki bölüme sığmazsa en fazla %15 hızlanır.
Tilavet (Arapça Kur'an) bölümleri olduğu gibi kalır."""
import hashlib, json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(sys.argv[1], encoding="utf-8"))
os.environ["DIL"] = D["dil"]
import tilavet as TL

cfg = json.load(open(D["video"], encoding="utf-8"))
T = json.load(open(D["tilavet"], encoding="utf-8"))
S = cfg["sure"]
tts_i = [i for i, s in enumerate(T["segment"]) if s[0] == "tts"]
assert len(tts_i) == len(D["metin"]), f"metin sayısı {len(D['metin'])} != TTS bölümü {len(tts_i)}"
seg = [list(s) for s in T["segment"]]
basla = [s[2] for s in seg]
onceki_son, kayma = 0.0, []
for k, i in enumerate(tts_i):
    m = D["metin"][k]
    h = hashlib.sha1((D["ses"] + D["dil"] + m).encode()).hexdigest()[:12]
    yol = os.path.join("iso", "dua", "ses", f"d{D['dil']}_{h}.ogg")
    TL.tts(m, D["ses"], D.get("uslup", ""), yol)
    n = len(TL.coz(yol)) / TL.SR
    t0 = max(basla[i], onceki_son + 0.8)
    son_sinir = (basla[i + 1] - 0.6) if i + 1 < len(seg) else S - 2.5
    f = n / max(son_sinir - t0, 1)
    if f > 1:
        f = min(f, 1.15)
        hz = yol.replace(".ogg", f"_x{f:.3f}.ogg")
        if not os.path.exists(hz):
            subprocess.run([TL.ffmpeg(), "-v", "error", "-y", "-i", yol, "-af", f"atempo={f:.4f}", "-c:a", "libopus", "-b:a", "64k", hz], check=True)
        yol, n = hz, n / f
    seg[i] = ["tts", yol.replace(os.sep, "/"), round(t0, 3)]
    onceki_son = t0 + n
    kayma.append(round(t0 - basla[i], 1))
    print(f"  bölüm {k}: {n:.1f} sn, başlangıç kayması {t0 - basla[i]:+.1f} sn, hız x{max(f, 1):.2f}")
assert onceki_son < S - 0.5, f"dublaj videoya sığmadı: {onceki_son:.1f} > {S}"
cfg = dict(cfg, tilavet=dict(T, segment=seg))
fon = cfg.get("fon") if isinstance(cfg.get("fon"), dict) else {}
cfg["fon"] = dict(fon, makam=D.get("makam", fon.get("makam", "ussak")))
cikti = sys.argv[2] if len(sys.argv) > 2 else os.path.join("output", "dublaj", os.path.basename(sys.argv[1]).replace(".json", ".m4a"))
os.makedirs(os.path.dirname(cikti) or ".", exist_ok=True)
wav = cikti + ".wav"
TL.karisim(cfg, wav)
subprocess.run([TL.ffmpeg(), "-v", "error", "-y", "-i", wav, "-c:a", "aac", "-b:a", "160k", "-ar", "48000", cikti], check=True)
os.remove(wav)
print("dublaj:", cikti, f"son anlatım {onceki_son:.1f}/{S} sn, en büyük kayma {max(kayma):+.1f} sn")
