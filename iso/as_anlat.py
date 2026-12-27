"""Asecko Studio anlatıcısı: sahne json'undaki "anlatim" {ses, satir[]} tek çağrıda okunur, whisper ile satırlara kesilir. python iso/as_anlat.py <sahne> <klasör>"""
import sys, os, json, re, difflib, numpy as np
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, K); os.environ["DIL"] = "tr"
import tilavet as tv, scipy.signal as sg
from scipy.io import wavfile
from faster_whisper import WhisperModel
sys.stdout.reconfigure(encoding="utf-8"); ad, cik = sys.argv[1:3]; A0 = json.load(open(f"{K}/sahneler/{ad}.json", encoding="utf-8"))["anlatim"]; S = A0["satir"]; os.makedirs(cik, exist_ok=True)
yol = f"{K}/dua/ses/{ad}_tr.ogg"; tv.tts("\n\n".join(S), A0["ses"], "", yol); x = tv.coz(yol)
w = [k for p in WhisperModel("small", device="cpu", compute_type="int8").transcribe(sg.resample_poly(x.mean(1), 1, 3).astype("float32"), language="tr", word_timestamps=True)[0] for k in p.words]
print(" ".join(k.word.strip() for k in w)); nr = lambda t: re.sub(r"[^a-z0-9çğıöşü]", "", t.replace("I", "ı").replace("İ", "i").lower())
A = [nr(k.word) for k in w]; H = []; sinir = []
for c in S: sinir.append(len(H)); H += [nr(q) for q in c.split()]
esle = {b + i: a + i for a, b, n in difflib.SequenceMatcher(None, A, H, autojunk=False).get_matching_blocks() for i in range(n)}
print("eşleşen kelime", len(esle), "/", len(H)); bas = []
for i, x0 in enumerate(sinir):  # satır başı: önceki satırın son eşleşeni ile bu satırın ilk eşleşeni arasındaki en uzun sessizlik (sayılar rakamla yazıldığı için kelime saymak yanıltıyor)
    e = next((esle[k] for k in range(x0, len(H)) if k in esle), len(w)-1); o = max([esle[k] for k in range(x0) if k in esle], default=-1); bas.append(0 if i == 0 else max(range(o+1, e+1), key=lambda j: w[j].start-w[j-1].end, default=e))
son = []
for i, b in enumerate(bas):
    e = (bas[i + 1] if i + 1 < len(bas) else len(w)) - 1; t0 = max(0, w[b].start - .08); t1 = min(len(x) / 48000, w[e].end + .22)
    if i + 1 < len(bas): t1 = min(t1, max(w[e].end + .02, w[bas[i + 1]].start - .05))
    y = x[int(t0 * 48000):int(t1 * 48000)].mean(1).copy(); f = 480; y[:f] *= np.linspace(0, 1, f); y[-f * 4:] *= np.linspace(1, 0, f * 4)
    wavfile.write(f"{cik}/{ad}_{i}.wav", 48000, y.astype("float32")); son.append(round(len(y) / 48000, 2)); print(i, son[-1], S[i])
json.dump(son, open(f"{cik}/{ad}.json", "w"))
