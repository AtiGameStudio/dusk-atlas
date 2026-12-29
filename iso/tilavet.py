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
ADLAR = {3: "Âl-i İmrân", 7: "A'râf", 20: "Tâhâ", 21: "Enbiyâ", 25: "Furkân", 27: "Neml", 76: "İnsân", 77: "Mürselât", 79: "Nâziât", 50: "Kâf", 1: "Fâtiha", 2: "Bakara", 17: "İsrâ", 18: "Kehf", 19: "Meryem", 32: "Secde", 36: "Yâsîn", 48: "Fetih", 55: "Rahmân", 56: "Vâkıa", 57: "Hadîd", 59: "Haşr",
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
        for den in range(4):
            try:
                ham = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=60).read(); break
            except Exception:
                if den == 3: raise
                import time; time.sleep(10 * (den + 1))
        cache[s] = {v["verse"]: v["text"].strip() for v in json.loads(ham)["chapter"]}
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


# ---------- dua planı: tilavet + Gemini TTS (Türkçe dua) + sessiz boşluk ----------
# plan: {"okuyucu":..., "ses":"Algieba", "uslup":"...", "bolum":[{"tilavet":"2:255"}, {"tts":"metin", "etiket":"Uyku Duası"}, {"bosluk":8}]}
DEV = os.path.join(KOK, "..", "..", "..")
# iki PC'de klasörler farklı: iş PC'si DEV/DİĞER/Claude Sesli Kitap + DEV/OYUN/GoJump, diğeri repo yanında sesli-kitap + GoJump
_ilk = lambda *y: next((p for p in y if os.path.exists(p)), y[0])
KITAP = _ilk(os.path.join(DEV, "DİĞER", "Claude Sesli Kitap", "cikti"), os.path.join(KOK, "..", "..", "sesli-kitap", "cikti"))
GEMINI = _ilk(os.path.join(DEV, "OYUN", "GoJump", "imza", "google", "gemini_key.txt"), os.path.join(KOK, "..", "..", "GoJump", "imza", "google", "gemini_key.txt"))


def anahtar_listesi():  # sadece ÜCRETSİZ anahtarlar (Sesli Kitap). GoJump anahtarı KULLANILMAZ: faturalı hesaba bağlı, 29 Ara'da aylık harcama sınırını doldurdu
    out = []
    try:
        d = json.load(open(os.path.join(KITAP, "_anahtarlar.json"), encoding="utf-8"))
        out += [a["anahtar"] for a in d["gemini"] if not a.get("ucretli")]
    except OSError:
        pass
    if not out:
        raise SystemExit("Gemini anahtarı bulunamadı")
    return out
def ucretli_anahtar():  # 29 Ara: harcama sınırı doldu, KAPALI. Kullanıcı yeniden izin verirse UCRETLI_TTS=1 ile açılır (günde EN FAZLA 20 TL)
    if os.environ.get("UCRETLI_TTS") != "1": return None
    try:
        d = json.load(open(os.path.join(KITAP, "_anahtarlar.json"), encoding="utf-8"))
        return next((a["anahtar"] for a in d["gemini"] if a.get("ucretli")), None)
    except OSError:
        return None


UCRET_DOSYA = os.path.join(KITAP, "_ucretli_gunluk.json")
UCRET_SINIR_TL, TL_DK = 20.0, 0.67  # ~30 dk ses = 20 TL


def ucretli_harcama(ekle_tl=0.0):
    import datetime
    gun = datetime.date.today().isoformat()
    try:
        d = json.load(open(UCRET_DOSYA, encoding="utf-8"))
    except (OSError, ValueError):
        d = {}
    d[gun] = round(d.get(gun, 0) + ekle_tl, 2)
    if ekle_tl:
        json.dump(d, open(UCRET_DOSYA, "w", encoding="utf-8"))
    return d[gun]


TTS_MODEL = os.environ.get("TTS_MODEL", "gemini-3.8-flash-tts")
_anahtar_i = [0]


_WM = []
def sizinti(yol, uslup):
    """Gemini üslup talimatını sesli okudu mu? İlk 25 sn whisper ile dökülür; talimat kelimelerinin
    %35+'ı duyuluyorsa True (y08/y12'de oldu: "Bir hikâye anlatıcısı gibi oku…" seste kaldı)."""
    if not uslup: return False
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        print("  (faster-whisper yok: sızıntı kontrolü atlandı)"); return False
    import re
    nr = lambda t: set(w for w in re.findall(r"\w+", t.lower().replace("ı", "i")) if len(w) > 3)
    x = coz(yol)[: 25 * SR, 0]
    x16 = x[:: 3].astype(np.float32)  # 48k -> 16k
    duyulan = nr(" ".join(sg.text for sg in _wm(os.environ.get("WHISPER_KONTROL", "base")).transcribe(x16, language=os.environ.get("DIL", "tr"), beam_size=1)[0]))
    us = nr(uslup) - nr(metin_gecici[0])
    oran = len(us & duyulan) / max(1, len(us))
    if oran >= .35: print(f"  !! talimat sesli okunmuş (%{oran * 100:.0f}), yeniden üretiliyor")
    return oran >= .35
metin_gecici = [""]


def tts(metin, ses, uslup, yol):
    if os.path.exists(yol):
        return yol
    if len(metin.split()) < 4 and not os.environ.get("KISA_TTS_IZIN"):
        # Gemini çok kısa metinde bozuk/kalın/cızırtılı ses üretiyor (t01 ST2, 23 Ara). Tekrarlı kısa metin = "zikir" bölümü.
        raise SystemExit(f"TTS: çok kısa metin ({metin!r}); plan'da 'zikir' bölümü kullan ya da cümleyi uzat")
    for _ in range(4):
        _tts_bir(metin, ses, uslup, yol)
        metin_gecici[0] = metin
        if not sizinti(yol, uslup): return yol
        os.remove(yol)
    raise SystemExit("TTS: talimat 4 denemede de sesli okundu: " + metin[:60])


def _tts_bir(metin, ses, uslup, yol):
    import base64, time, hashlib
    anahtarlar = anahtar_listesi()
    body = {"contents": [{"parts": [{"text": f"{uslup}:\n{metin}" if uslup else metin}]}],
            "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": ses}}}}}
    for deneme in range(len(anahtarlar) * 3):
        k = anahtarlar[_anahtar_i[0] % len(anahtarlar)]
        req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{TTS_MODEL}:generateContent?key={k}",
                                     data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
        try:
            r = json.load(urllib.request.urlopen(req, timeout=600)); break
        except urllib.error.HTTPError as e:
            print("  TTS hata", e.code, "-> sonraki anahtar"); _anahtar_i[0] += 1; time.sleep(5 if e.code == 429 else 2)
    else:
        ua = ucretli_anahtar()
        if not ua or ucretli_harcama() >= UCRET_SINIR_TL:
            raise SystemExit(f"TTS: ücretsiz anahtarlar bitti; ücretli günlük sınır ({UCRET_SINIR_TL:.0f} TL) doldu ya da anahtar yok, yarın devam")
        req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{TTS_MODEL}:generateContent?key={ua}",
                                     data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
        r = json.load(urllib.request.urlopen(req, timeout=600))
        dk = len(base64.b64decode(r["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])) / (24000 * 2) / 60
        print(f"  TTS ücretli anahtar: {dk:.1f} dk ses, bugün toplam {ucretli_harcama(dk * TL_DK):.1f} TL")
    d = base64.b64decode(r["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
    i = d.find(b"RIFF")
    ham = yol + ".wav"
    os.makedirs(os.path.dirname(yol) or ".", exist_ok=True)
    if i >= 0:
        open(ham, "wb").write(d[i:])
        girdi = ["-i", ham]
    else:
        open(ham, "wb").write(d); girdi = ["-f", "s16le", "-ar", "24000", "-ac", "1", "-i", ham]
    os.makedirs(os.path.dirname(yol), exist_ok=True)
    subprocess.run([ffmpeg(), "-v", "error", "-y", *girdi, "-c:a", "libopus", "-b:a", "64k", yol], check=True)
    os.remove(ham)
    return yol


def cumleler(m):
    import re
    return [c.strip() for c in re.split(r"(?<!\bHz\.)(?<!\bb\.)(?<=[.!?])\s+", m) if c.strip()]


def sessizlikler(x, w=0.02, esik=0.08, en_az=0.22):
    """Konuşmadaki duraklamaların orta noktaları (sn)."""
    m = x.mean(axis=1) if x.ndim > 1 else x
    n = len(m) // int(w * SR)
    e = np.sqrt(np.mean(m[: n * int(w * SR)].reshape(n, -1) ** 2, axis=1))
    sus = e < np.percentile(e, 70) * esik
    out, i = [], 0
    while i < n:
        if sus[i]:
            j = i
            while j < n and sus[j]:
                j += 1
            if (j - i) * w >= en_az:
                out.append(((i + j) / 2 * w, (j - i) * w))
            i = j
        else:
            i += 1
    return out


def hizala(parcalar, n, x):
    """Uzunlukla orantılı parça sınırlarını en yakın (tercihen uzun) duraklamaya oturt."""
    top = sum(len(p) for p in parcalar) or 1
    sinir, u = [], 0
    for p in parcalar[:-1]:
        u += n * len(p) / top; sinir.append(u)
    bos = sessizlikler(x)
    out, onceki = [], 0.0
    for b in sinir:
        aday = [(abs(c - b) - d * 2, c) for c, d in bos if onceki + 0.4 < c and abs(c - b) < 3.5]
        k = min(aday)[1] if aday else b
        out.append(max(k, onceki + 0.4)); onceki = out[-1]
    return [0.0] + out + [n]


def _wm(boy="small"):
    from faster_whisper import WhisperModel
    if not _WM or _WM[0][0] != boy: _WM[:] = [(boy, WhisperModel(boy, device="cpu", compute_type="int8"))]
    return _WM[0][1]


def _nr(t):
    import re
    return "".join(c for c in t.lower().replace("â", "a").replace("î", "i").replace("û", "u").replace("ı", "i") if c.isalnum())


def whisper_kelime(x):
    """48k stereo -> faster-whisper kelime listesi [(bas, son, kelime)]."""
    x16 = x[::3, 0].astype(np.float32) if x.ndim == 2 else x[::3].astype(np.float32)
    segs = _wm(os.environ.get("WHISPER", "small")).transcribe(x16, language=os.environ.get("DIL", "tr"), word_timestamps=True, beam_size=5)[0]
    return [(w.start, w.end, w.word) for sg in segs for w in (sg.words or []) if _nr(w.word)]


def talimat_kes(yol, uslup):
    """Ses başında sesli okunmuş üslup talimatı varsa keser (dosyanın üstüne yazar). Kesilen saniyeyi döner."""
    if not uslup or not os.path.exists(yol): return 0.0
    x = coz(yol); kel = whisper_kelime(x[: 45 * SR])
    us = set(_nr(w) for w in uslup.split())
    us |= set(u[:5] for u in us if len(u) > 5)
    son, kac = None, 0
    for i, (a, b, w) in enumerate(kel[:40]):
        k = _nr(w)
        if k in us or k[:5] in us: son, kac = b, kac + 1
        elif i - (kac) > 3: break  # talimat bitti
    if son is None or kac < 4: return 0.0
    kes = son + 0.25
    subprocess.run([ffmpeg(), "-v", "error", "-y", "-ss", f"{kes:.2f}", "-i", yol, "-c:a", "libopus", "-b:a", "64k", yol + ".tmp.ogg"], check=True)
    os.replace(yol + ".tmp.ogg", yol)
    print(f"  talimat kesildi: {yol} ({kes:.1f} sn)")
    return kes


def hizala_whisper(parcalar, n, x):
    """Altyazı satır sınırlarını gerçek konuşmaya oturt (whisper kelime zamanları + karakter hizalama); olmazsa hizala()."""
    try:
        kel = whisper_kelime(x)
    except Exception as e:
        print("  (whisper yok:", e, ") tahmini hizalama"); return hizala(parcalar, n, x)
    import difflib
    H, Hz = "", []
    for a, b, w in kel:
        k = _nr(w); H += k; Hz += [a] * len(k)
    S, Sb = "", []
    for p in parcalar: Sb.append(len(S)); S += _nr(p)
    es = {}
    for bl in difflib.SequenceMatcher(None, S, H, autojunk=False).get_matching_blocks():
        for q in range(bl.size): es[bl.a + q] = bl.b + q
    tahmin = hizala(parcalar, n, x); out = [0.0]
    for i in range(1, len(parcalar)):
        ilk = [es[c] for c in range(Sb[i], min(Sb[i] + 12, len(S))) if c in es]
        t = Hz[ilk[0]] - 0.15 if ilk else tahmin[i]
        out.append(max(out[-1] + 0.3, t))
    return out + [n]


def zikir_parcalari(metin, ses, akis=10):
    """Zikri tek TTS çağrısında `akis` kez art arda okut (doğal tonlama), sessizliklerden tek tek kayıtlara böl.
    Döner: [(ogg yolu, süre sn)]. Kısa tek kelimelik çağrılar bozuk/kalın ses veriyordu (t01 ST2)."""
    import hashlib
    h = hashlib.sha1(f"zikir|{ses}|{akis}|{metin}".encode()).hexdigest()[:12]
    ana = os.path.join("iso", "dua", "ses", f"{h}.ogg")
    tts("\n\n".join([metin] * akis), ses, "", ana)
    x = coz(ana); m = np.abs(x).mean(axis=1)
    w = int(.02 * SR); e = np.sqrt(np.mean(m[: len(m) // w * w].reshape(-1, w) ** 2, axis=1))
    ses_var = e > max(np.percentile(e, 90) * .08, 1e-4)
    bolge, i = [], 0
    while i < len(ses_var):  # konuşma bölgeleri; 0,3 sn'den kısa susmalar bölmez
        if not ses_var[i]: i += 1; continue
        j = i; sus = 0
        while j < len(ses_var) and sus < 15:
            sus = 0 if ses_var[j] else sus + 1; j += 1
        bolge.append((i, j - sus)); i = j
    out = []
    for k, (a, b_) in enumerate(bolge):
        d = (b_ - a) * .02
        if d < .35 or d > 6: continue
        y = x[max(0, a * w - int(.08 * SR)): b_ * w + int(.15 * SR)].copy()
        f = int(.03 * SR); y[:f] *= np.linspace(0, 1, f)[:, None]; y[-f:] *= np.linspace(1, 0, f)[:, None]
        yol = os.path.join("iso", "dua", "ses", f"{h}_{k}.ogg")
        if not os.path.exists(yol):
            subprocess.run([ffmpeg(), "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "libopus", "-b:a", "64k", yol],
                           input=y.astype(np.float32).tobytes(), check=True)
        out.append((yol.replace(os.sep, "/"), round(len(y) / SR, 3)))
    if len(out) < max(3, akis // 2):
        raise SystemExit(f"zikir bölünemedi: {metin} -> {len(out)} parça")
    med = float(np.median([n for _, n in out]))
    out = [o for o in out if .6 * med <= o[1] <= 1.5 * med]  # birleşmiş (2 tekrar) ya da kesik kayıtları at
    # uç değerleri at (ilk/son genelde farklı tonlanır): ortadakiler
    return out[1:-1] if len(out) > 4 else out


def plan_hazirla(plan_yol, cikti):
    import hashlib
    P = json.load(open(plan_yol, encoding="utf-8"))
    os.environ["DIL"] = P.get("dil", os.environ.get("DIL", "tr"))  # whisper dili (en: İngilizce kanal)
    say = sayac(); oku = P["okuyucu"]; ses = P.get("ses", "Algieba")
    uslup = P.get("uslup", "Gece yatmadan önce, sakin, yavaş, sıcak ve huşu dolu bir sesle, cümleler arasında kısa duraklarla oku")
    t, seg, alt = P.get("giris", 8), [], []
    for b in P["bolum"]:
        if "bosluk" in b:
            t += b["bosluk"]; continue
        if "zikir" in b:  # tekrarlı zikir: tek çağrıda akış halinde üret, sessizliklerden kes, sırayla diz
            bs = b.get("ses", ses)
            P_ = zikir_parcalari(b["zikir"], bs, b.get("akis", 10))
            for k in range(b.get("adet", 33)):
                yol, n = P_[k % len(P_)]
                seg.append(["tts", yol, round(t, 3)])
                alt.append([round(t, 2), round(t + n, 2), b.get("etiket", "zikir"), b["zikir"]])
                t += max(b.get("ara", 3.4), n + .6)
            print(f"  zikir {b['zikir']} x{b.get('adet', 33)} ({len(P_)} farklı kayıt)")
            continue
        if "meal" in b:  # sadece Türkçe meal: ayetler tek seste, altyazı ayet ayet
            s_, r_ = b["meal"].split(":"); s_ = int(s_); a0, a1 = map(int, r_.split("-"))
            M = meal(s_); import re
            temiz = lambda m: re.sub(r"\s+", " ", re.sub(r"[()\[\]]", "", m)).strip().rstrip(".") + "."
            ay = []
            for k in range(a0, a1 + 1):
                if ay and temiz(M[k]) == ay[-1][1]:
                    ay[-1] = (f"{str(ay[-1][0]).split('-')[0]}-{k}", ay[-1][1])
                else:
                    ay.append((k, temiz(M[k])))
            b = dict(b, tts="\n".join(m for _, m in ay), _ayet=ay)
        if "tts" in b:
            bs, bu = b.get("ses", ses), b.get("uslup", uslup)
            h = hashlib.sha1((bs + bu + b["tts"]).encode()).hexdigest()[:12]
            yol = os.path.join("iso", "dua", "ses", f"{h}.ogg")
            tts(b["tts"], bs, bu, yol)
            n = len(coz(yol)) / SR
            seg.append(["tts", yol.replace(os.sep, "/"), round(t, 3)])
            if "_ayet" in b:
                C = [m for _, m in b["_ayet"]]; E = [f"{b.get('etiket', '')} · {k}" for k, _ in b["_ayet"]]
            elif b.get("satir"):  # her satır ayrı öğe (Esmâ gibi listeler)
                C = [l.strip() for l in b["tts"].split("\n") if l.strip()]; E = [b.get("etiket", "")] * len(C)
            else:
                C = cumleler(b["tts"]); E = [b.get("etiket", "Dua")] * len(C)
            if os.environ.get("TALIMAT_KES"): talimat_kes(yol, bu); n = len(coz(yol)) / SR
            S_ = hizala_whisper(C, n, coz(yol)) if os.environ.get("WHISPER_HIZALA") else hizala(C, n, coz(yol))
            for k, c in enumerate(C):  # altyazı: duraklamalara oturtulmuş
                alt.append([round(t + S_[k], 2), round(t + S_[k + 1], 2), E[k], c])
            t += n + 1.2
            print(f"  tts {b.get('etiket','')}: {n:.0f} sn")
            continue
        p = b["tilavet"]; s, r = p.split(":") if ":" in p else (p, None); s = int(s)
        if r:
            a0, a1 = (map(int, r.split("-")) if "-" in r else (int(r), int(r)))
        else:
            a0, a1 = 1, say[s - 1]
        tekrar = b.get("tekrar", 1)
        M = meal(s)
        for _ in range(tekrar):
            if not r and s not in (1, 9):
                n = len(coz(mp3(oku, 1, 1))) / SR; seg.append([1, 1, round(t, 3)]); alt.append([round(t, 2), round(t + n, 2), f"{ADLAR.get(s, s)} Suresi", BESMELE]); t += n + .6
            for k in range(a0, a1 + 1):
                n = len(coz(mp3(oku, s, k))) / SR
                seg.append([s, k, round(t, 3)]); alt.append([round(t, 2), round(t + n, 2), b.get("etiket", f"{ADLAR.get(s, s)} Suresi · {k}"), M[k]]); t += n + .6
            t += 2
        print(f"  tilavet {p} x{tekrar} -> {t / 60:.1f} dk")
    son = round(t + P.get("cikis", 12), 1)
    json.dump({"okuyucu": oku, "meal": MEAL, "sure": son, "segment": seg, "altyazi": alt}, open(cikti, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print(cikti, f"toplam {son / 60:.1f} dk")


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
        elif tur == "sessiz":  # sadece çok hafif oda tonu
            out[:, k] = 0.006 * f(rng.standard_normal(n), 60, 400)
        elif tur == "col":  # çöl/gece rüzgârı: uzun dalgalı, kumlu hışırtı
            g = (0.35 + 0.65 * (0.5 + 0.5 * np.sin(2 * np.pi * t / (17 + 5 * k) + k)) * (0.6 + 0.4 * np.sin(2 * np.pi * t / 53)))
            out[:, k] = 0.03 * ruzgar * g + 0.006 * f(rng.standard_normal(n), 2000, 7000) * g ** 2
        elif tur == "ates":  # soba: alçak uğultu + seyrek çıtırtı
            cit = np.zeros(n); m = rng.random(n) < 2.2 / SR
            cit[m] = rng.standard_normal(m.sum()) * 3
            cit = f(cit, 1500, 8000) + f(cit, 300, 1500) * .5
            out[:, k] = 0.014 * f(rng.standard_normal(n), 40, 220) + 0.05 * cit + 0.008 * ruzgar
        elif tur == "gece":  # yaz gecesi: cırcır böceği (aralıklı) + hafif rüzgâr
            fr = 4300 + 300 * k
            zarf = (np.sin(2 * np.pi * 30 * t) > 0) * (np.sin(2 * np.pi * (0.9 + .13 * k) * t + k) > 0.2)
            out[:, k] = 0.004 * np.sin(2 * np.pi * fr * t) * zarf + 0.012 * ruzgar + 0.003 * su
        elif tur == "kalem":  # gece masası: oda tonu + uzak saat tıkırtısı
            tik = np.zeros(n); tik[(np.arange(n) % SR) == 0] = 1
            out[:, k] = 0.006 * f(rng.standard_normal(n), 60, 400) + 0.03 * f(tik, 2000, 6000)
    return out


def kenar_temizle(x, kenar=0.6, w=0.02):
    """Gemini TTS'in baş/sondaki tiz gürültü patlaması: kenarlarda konuşma yoksa sustur, varsa >5 kHz bandı gövde seviyesine sınırla."""
    from scipy.signal import butter, sosfiltfilt
    lo = sosfiltfilt(butter(4, 5000, "lowpass", fs=SR, output="sos"), x, axis=0)
    hi = x - lo
    W, K = int(w * SR), int(kenar * SR)
    n = len(x) // W
    if n < 10:
        return x
    rms = lambda a: np.sqrt(np.mean(a[: n * W].reshape(n, W, -1) ** 2, axis=(1, 2))) + 1e-9
    rl, rh = rms(lo), rms(hi)
    govde = slice(n // 5, n - n // 5)
    hi_tavan = np.percentile(rh[govde], 90)
    lo_konusma = np.percentile(rl[govde], 50)
    g_hi, g_hepsi = np.ones(n), np.ones(n)
    for i in list(range(0, min(n, K // W))) + list(range(max(0, n - K // W), n)):
        if rl[i] < lo_konusma * 0.06:      # konuşma yok (~-24 dB altı): sadece gürültü -> sustur
            g_hepsi[i] = 0.0
        elif rh[i] > hi_tavan:             # konuşma var ama tiz patlama -> sınırla
            g_hi[i] = hi_tavan / rh[i]
    up = lambda g: np.interp(np.arange(len(x)), np.arange(n) * W + W / 2, g)[:, None].astype(np.float32)
    return ((lo + hi * up(g_hi)) * up(g_hepsi)).astype(np.float32)


def temizle(x, tts=False):
    """Tık/cızırtı önleme: 70 Hz altı süzülür (DC, boğuk pat), baş ve sona yumuşak geçiş (yükseltilmiş kosinüs)."""
    from scipy.signal import butter, sosfiltfilt
    x = sosfiltfilt(butter(2, 70, "highpass", fs=SR, output="sos"), x, axis=0).astype(np.float32)
    if tts:
        x = kenar_temizle(x)
    fi, fo = int((0.025 if tts else 0.012) * SR), int((0.09 if tts else 0.04) * SR)
    fi, fo = min(fi, len(x) // 4), min(fo, len(x) // 4)
    x[:fi] *= (0.5 - 0.5 * np.cos(np.linspace(0, np.pi, fi)))[:, None]
    x[len(x) - fo:] *= (0.5 + 0.5 * np.cos(np.linspace(0, np.pi, fo)))[:, None]
    return x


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
        x = temizle(coz(a) if s == "tts" else coz(mp3(T["okuyucu"], s, a)), s == "tts")
        rms = math.sqrt(float(np.mean(x ** 2))) + 1e-9
        x = x * min(hedef / rms, 3.0)
        i = int(t * SR); j = min(N, i + len(x))
        son[i:j] += x[: j - i]
    fon = cfg.get("fon", {}) if any(s == "tts" for s, _, _ in T["segment"]) else False
    if fon is not False:  # çok kısık ney+makam fon müziği; tilavet bölümlerinde susar
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "nurgecesi"))
        import muzik
        mk = fon.get("makam", ["hicaz", "ussak", "rast", "nihavend"][hash(cfg.get("ad", "")) % 4])
        seviye = 10 ** (fon.get("db", -36) / 20)
        kat = np.ones(N, np.float32)  # susturma zarfı
        r = int(2.5 * SR)
        sg = sorted(T["segment"], key=lambda z: z[2])
        for n_, (s, a, t) in enumerate(sg):
            if s == "tts": continue
            bit = sg[n_ + 1][2] if n_ + 1 < len(sg) else S  # tilavet bir sonraki bölüme kadar sürer
            i = max(0, int(t * SR) - r); j = min(N, int(bit * SR) + r)
            kat[i:j] = 0
        kat = np.convolve(kat, np.ones(r) / r, "same").astype(np.float32)
        BL, XF = 150 * SR, 5 * SR
        for k, b in enumerate(range(0, N, BL - XF)):
            e = min(N, b + BL); m = muzik.uret((e - b) / SR, mk, fon.get("tohum", 1) + k)
            if len(m) != e - b:  # muzik.uret yuvarlama: 1 örnek eksik/fazla olabilir
                m = np.pad(m, ((0, max(0, e - b - len(m))), (0, 0)))[: e - b]
            m *= seviye / (math.sqrt(float(np.mean(m ** 2))) + 1e-9)
            if b > 0: m[:XF] *= np.linspace(0, 1, XF)[:, None]
            son[b:e] += m * kat[b:e, None]
            if e >= N: break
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
    ap.add_argument("is", choices=["hazirla", "karistir", "plan"])
    ap.add_argument("--plan")
    ap.add_argument("--okuyucu", default="Hani_Rifai_192kbps")
    ap.add_argument("--parca", action="append", default=[])
    ap.add_argument("--giris", type=float, default=8); ap.add_argument("--cikis", type=float, default=12)
    ap.add_argument("--ara", type=float, default=0.6); ap.add_argument("--sure_ara", type=float, default=4)
    ap.add_argument("--cikti"); ap.add_argument("--cfg")
    a = ap.parse_args()
    if getattr(a, "is") == "hazirla":
        hazirla(a)
    elif getattr(a, "is") == "plan":
        plan_hazirla(a.plan, a.cikti)
    else:
        karisim(json.load(open(a.cfg, encoding="utf-8")), a.cikti)
