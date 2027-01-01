"""Mahalle uyku hikâyesi sesi. python nurgecesi/mahalle/ses.py oku <no> <klasör> [bölüm]  → bölüm başına tek TTS çağrısı, whisper ile paragraflara keser, metni karşılaştırır."""
import sys, os, re, json, difflib, numpy as np
K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(K, "../../iso")); sys.stdout.reconfigure(encoding="utf-8")
SES = "Enceladus"; nr = lambda t: re.sub(r"[^a-z0-9çğıöşüâî]", "", t.replace("I", "ı").replace("İ", "i").lower())
def bolumler(no):
    B = []
    for x in re.split(r"^## ", open(f"{K}/{no}.txt", encoding="utf-8").read(), flags=re.M)[1:]:
        bas, govde = x.split("\n", 1); B.append((bas.split("|")[1].strip(), [p.strip() for p in govde.split("\n\n") if p.strip()]))
    return B
if __name__ == "__main__":
    import tilavet as tv, scipy.signal as sg; from scipy.io import wavfile; from faster_whisper import WhisperModel
    if os.environ.get("UCRETLI") == "1":  # ücretsiz hak bitince: ön ödemeli anahtar + Pro model (Flash'ın günlük hakkından ayrı)
        Y = next(y for y in (os.path.join(K, "../..", *q, "GoJump", "imza", "google", "gemini_key.txt") for q in (("..", "..", "OYUN"), ("..",))) if os.path.exists(y)); bos = tv.anahtar_listesi(); A_ = [q for q in open(Y).read().split() if q not in bos][:1]; assert A_, "ücretli anahtar yok"; tv.anahtar_listesi = lambda: A_; tv.TTS_MODEL = "gemini-2.5-pro-preview-tts"
    no, C = sys.argv[2:4]; os.makedirs(C, exist_ok=True); sec = [int(sys.argv[4])] if len(sys.argv) > 4 else None; W = WhisperModel("small", device="cpu", cpu_threads=3, compute_type="int8")
    for i, (ad, P) in enumerate(bolumler(no), 1):
        if (sec and i not in sec) or os.path.exists(f"{C}/b{i}.json"): continue
        yol = f"{C}/b{i}.ogg"; tv.tts("\n\n".join(P), SES, "", yol); x = tv.coz(yol).mean(1)
        w = [k for p in W.transcribe(sg.resample_poly(x, 1, 3).astype("float32"), language="tr", word_timestamps=True)[0] for k in p.words]
        A = [nr(k.word) for k in w]; H = []; s = []
        for p in P: s.append(len(H)); H += [nr(q) for q in p.split()]
        m = difflib.SequenceMatcher(None, A, H, autojunk=False); es = {b + q: a + q for a, b, n in m.get_matching_blocks() for q in range(n)}
        T = [0.]
        for q in s[1:]:
            j = next((q + d for d in range(6) if q + d in es), None); j0 = next((q - 1 - d for d in range(6) if q - 1 - d in es), None); a, b = w[es[j0]].end if j0 is not None else None, w[es[j]].start if j is not None else None
            if a is None or b is None: sys.exit(f"bölüm {i}: sınır bulunamadı")
            a, b = min(a, b) - .25, max(a, b) + .25; n = int(.02 * 48000); E = [(np.sqrt(np.mean(x[int(t * 48000):int(t * 48000) + n] ** 2)), t) for t in np.arange(max(0, a), b, .02)]; sus = min(e for e, _ in E) * 1.6 + 1e-5; g = [t for e, t in E if e <= sus]; T.append(float(g[len(g) // 2]))
        T.append(len(x) / 48000)
        for q in range(len(P)): wavfile.write(f"{C}/b{i}_{q}.wav", 48000, (np.clip(x[int(T[q] * 48000):int(T[q + 1] * 48000)], -1, 1) * 32767).astype(np.int16))
        fark = [(" ".join(H[c:d]), " ".join(A[a:b])) for t, a, b, c, d in m.get_opcodes() if t != "equal" and max(d - c, b - a) >= 3]; [print("  TEKRAR?", x) for x in fark if len(x[1].split()) - len(x[0].split()) > 3]
        json.dump([round(T[q + 1] - T[q], 2) for q in range(len(P))], open(f"{C}/b{i}.json", "w")); print(f"bölüm {i} {ad}: {len(x) / 48000:.0f} sn, {len(P)} paragraf, benzerlik {m.ratio():.3f}", "FARK", fark, flush=True)
