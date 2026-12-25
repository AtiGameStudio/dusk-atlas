"""One Screw Left anlatıcı sesi: hikâye tek çağrıda okunur, whisper ile satırlara kesilir. python iso/osl_anlat.py <sahne> <çıktı klasörü>"""
import sys, os, json, re, difflib, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tilavet as tv
M = {
 "osl_turk": ("Charon", ["This machine plays chess. And there is a man hidden inside it.", "Door one. Gears, and a candle shining straight through.", "The drawer. Only chess pieces.", "Doors two and three. A cushion and some brass.", "Every door is open now. So where is he?", "He's behind the gears. They only fill the front third.", "When door one opens, his seat slides right. When the others open, he slides back.", "Magnets under the board showed him every move.", "In 1809 it played Napoleon. Napoleon lost."]),
 "osl_bira": ("Algieba", ["London, 1814. A flood of beer has just killed eight people.", "Let's run it backwards.", "Two houses stand back up.", "The brewery wall closes, and three and a half thousand barrels pour back into one vat.", "Just before it burst, this clerk was holding a note. It said the vat had a problem.", "He had already told his boss. The answer was: no harm whatever would ensue.", "An hour earlier, one iron hoop had slipped off.", "That happened two or three times a year. So nobody ran."]),
}
ad, cik = sys.argv[1:3]; ses, S = M[ad]; os.makedirs(cik, exist_ok=True)
yol = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dua", "ses", ad + "_en.ogg")
tv.tts("\n\n".join(S), ses, "", yol); x = tv.coz(yol)
from faster_whisper import WhisperModel
import scipy.signal as sg
w = [k for p in WhisperModel("small", compute_type="int8").transcribe(sg.resample_poly(x.mean(1), 1, 3).astype("float32"), language="en", word_timestamps=True)[0] for k in p.words]
print(" ".join(k.word.strip() for k in w)); nr = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
A = [nr(k.word) for k in w]; H = []; sinir = []
for c in S: sinir.append(len(H)); H += [nr(q) for q in c.split()]
esle = {b + i: a + i for a, b, n in difflib.SequenceMatcher(None, A, H, autojunk=False).get_matching_blocks() for i in range(n)}
bas = []
for s in sinir: j = next(esle[k] - (k - s) for k in range(s, len(H)) if k in esle); bas.append(max(0, j))
from scipy.io import wavfile
son = []
for i, b in enumerate(bas):
    e = (bas[i + 1] if i + 1 < len(bas) else len(w)) - 1; t0 = max(0, w[b].start - .08); t1 = min(len(x) / 48000, w[e].end + .22)
    if i + 1 < len(bas): t1 = min(t1, max(w[e].end + .02, w[bas[i + 1]].start - .05))
    y = x[int(t0 * 48000):int(t1 * 48000)].mean(1).copy(); f = 480; y[:f] *= np.linspace(0, 1, f); y[-f * 4:] *= np.linspace(1, 0, f * 4)
    wavfile.write(f"{cik}/{ad}_{i}.wav", 48000, y.astype("float32")); son.append(round(len(y) / 48000, 2)); print(i, son[-1], S[i])
json.dump(son, open(f"{cik}/{ad}.json", "w"))
