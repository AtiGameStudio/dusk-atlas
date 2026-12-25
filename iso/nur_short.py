"""Nur Gecesi Shorts: uzun videodan dikey kesit.
python iso/nur_short.py <parti.json> <kaynak_klasor> <cikti_klasor>
parti.json: [{"ad","kaynak" (videolar/x.json adı),"bas","son"?,"ust":[satırlar],"title","description","tags"}]
Kaynak mp4: <kaynak_klasor>/<kaynak>.mp4. Çıktı: short_<ad>.mp4 + short_<ad>.txt
Düzen 1080x1920: bulanık arka plan + ortada kare kırpılmış 1080x1080 video + üstte kanca yazısı + altta büyük altyazı."""
import json, sys, os, subprocess, glob

parti, KAY, CIK = sys.argv[1:4]
os.makedirs(CIK, exist_ok=True)
FF = os.environ.get('FFMPEG', 'ffmpeg')


def zt(s):
    s = max(0, s); h = int(s // 3600); m = int(s % 3600 // 60)
    return f"{h}:{m:02d}:{s % 60:05.2f}"


def norm(t):
    t = str(t).lower().replace('â', 'a').replace('î', 'i').replace('û', 'u').replace('ı', 'i')
    return ''.join(c for c in t if c.isalnum())


_MODEL = []; _RAPOR = []; HATA = []; DOKUM = []
def whisper_hizala(kaynak_mp4, bas, D, satirlar):
    """Satır başlarını gerçek konuşmaya oturt: faster-whisper kelime zamanları + karakter hizalama.
    satirlar: [(t0, t1, yazi)] (kesit zamanı). Eşleşmeyen satır (ör. Arapça tilavet meali) eski zamanında kalır."""
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        HATA.append('faster-whisper kurulu degil'); return satirlar
    import difflib, tempfile
    wav = tempfile.mktemp(suffix='.wav')
    try:
        import numpy as np  # sesi kendimiz çözeriz (faster-whisper'ın PyAV okuyucusu sürüm uyumsuzluğu verdi)
        ham = subprocess.run([FF, '-loglevel', 'error', '-ss', str(bas), '-t', f"{D:.2f}", '-i', kaynak_mp4, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], check=True, capture_output=True).stdout
        ses = np.frombuffer(ham, np.int16).astype(np.float32) / 32768
        if not _MODEL: _MODEL.append(WhisperModel(os.environ.get('WHISPER', 'small'), device='cpu', compute_type='int8'))
        segs, _ = _MODEL[0].transcribe(ses, language=DIL, word_timestamps=True, vad_filter=False, beam_size=5)
        segs = list(segs); DOKUM.append(' / '.join(f"{sg.start:.1f} {sg.text.strip()}" for sg in segs))
        kel = [(w.start, w.end, norm(w.word)) for sg in segs for w in (sg.words or []) if norm(w.word)]
    except Exception:
        import traceback; HATA.append(traceback.format_exc()); print(HATA[-1]); return satirlar
    if os.path.exists(wav): os.remove(wav)
    if not kel: return satirlar
    H, Hz = '', []  # whisper karakterleri ve her karakterin (başlangıç, bitiş) zamanı
    for a, b, w in kel:
        H += w; Hz += [(a, b)] * len(w)
    S, Sb = '', []  # altyazı karakterleri, satır sınırları
    for _, _, y in satirlar:
        Sb.append(len(S)); S += norm(y)
    Sb.append(len(S))
    es = {}
    for blk in difflib.SequenceMatcher(None, S, H, autojunk=False).get_matching_blocks():
        for q in range(blk.size): es[blk.a + q] = blk.b + q
    out = []
    for i, (t0, t1, y) in enumerate(satirlar):
        idx = [es[c] for c in range(Sb[i], Sb[i + 1]) if c in es]
        if len(idx) >= 0.5 * max(1, Sb[i + 1] - Sb[i]):
            out.append((Hz[idx[0]][0], Hz[idx[-1]][1], y))
        else:
            out.append((t0, t1, y))
    for i in range(1, len(out)):  # sıra bozulmasın
        if out[i][0] < out[i - 1][0]: out[i] = (out[i - 1][0] + .3, out[i][1], out[i][2])
    kay = [round(float(o[0] - s_[0]), 1) for o, s_ in zip(out, satirlar)]
    print('  whisper kayma (sn):', [float(q) for q in kay])
    _RAPOR.append((kay, [round(float(o[0]), 1) for o in out], [o[2][:50] for o in out]))
    return out


USLUP = set()  # TTS üslup talimatlarının kelimeleri (Gemini bunları bazen sesli okudu)
for _f in glob.glob('iso/dua/*.json'):
    _u = json.load(open(_f, encoding='utf8')).get('uslup', '')
    USLUP |= {norm(w) for w in _u.split() if len(norm(w)) > 1}


def temiz_pencere(mp4, bas, ALT, yasak=()):
    """[bas-5, bas+95] dökümünde sesli okunmuş talimatları bul; talimatsız en uzun pencereyi (≤58 sn, altyazı satır başından) döndür."""
    try:
        from faster_whisper import WhisperModel
        import numpy as np
        b0 = max(0, bas - 5)
        ham = subprocess.run([FF, '-loglevel', 'error', '-ss', str(b0), '-t', '100', '-i', mp4, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], check=True, capture_output=True).stdout
        if not _MODEL: _MODEL.append(WhisperModel(os.environ.get('WHISPER', 'small'), device='cpu', compute_type='int8'))
        segs = list(_MODEL[0].transcribe(np.frombuffer(ham, np.int16).astype(np.float32) / 32768, language=DIL, word_timestamps=True, beam_size=5)[0])
        kel = [(b0 + w.start, b0 + w.end, norm(w.word)) for sg in segs for w in (sg.words or []) if norm(w.word)]
        # cümle sınırları: whisper kelimelerinde nokta/soru/ünlem ile biten yerler
        cumle = [(b0 + sg.words[0].start, b0 + sg.words[-1].end) for sg in segs if sg.words]
        _cb, _bas = [], None
        for sg in segs:
            for w in (sg.words or []):
                if _bas is None: _bas = b0 + w.start
                if w.word.strip()[-1:] in '.?!': _cb.append((_bas, b0 + w.end)); _bas = None
        cumle = _cb or cumle
    except Exception:
        import traceback; HATA.append(traceback.format_exc()); return None
    us = lambda w: w in USLUP or any(len(w) > 4 and u[:5] == w[:5] for u in USLUP)
    kotu, i = [], 0
    while i < len(kel):
        if not us(kel[i][2]): i += 1; continue
        j, son_iyi, bosluk = i, i - 1, 0
        while j < len(kel) and bosluk <= 1:  # talimat dizisi: tek kelimelik kaçağa izin
            if us(kel[j][2]): son_iyi, bosluk = j, 0
            else: bosluk += 1
            j += 1
        if son_iyi - i + 1 >= 4: kotu.append((kel[i][0] - .3, kel[son_iyi][1] + .4))
        i = max(son_iyi + 1, i + 1)
    if not kotu and not any(a < bas + 60 and b > bas for a, b in yasak): return None
    kotu += [(a - .3, b + .3) for a, b in yasak]
    en = None  # pencere: gerçek cümle başından başlar, cümle sonunda biter (whisper)
    for c0, _ in cumle:
        if not (b0 <= c0 <= bas + 60) or any(a - .2 <= c0 < b for a, b in kotu): continue
        bit = min([a for a, b in kotu if a > c0] + [c0 + 58, b0 + 99])
        sonlar = [c1 for q0, c1 in cumle if q0 >= c0 and c1 <= bit - .1]
        if not sonlar: continue
        if not en or max(sonlar) - c0 > en[1] - en[0]: en = (max(0, c0 - .25), max(sonlar) + .7)
    print('  talimat bölgeleri:', [(round(float(a), 1), round(float(b), 1)) for a, b in kotu], '-> pencere', en)
    return en if en and en[1] - en[0] >= 20 else None


def temiz(t):
    return str(t).replace('{', '').replace('}', '').replace('\n', ' ')


PARTI = json.load(open(parti, encoding='utf8'))
DIL = os.environ.get('DIL') or PARTI[0].get('dil', 'tr')  # en: Noor at Night
for k in PARTI:
    v = json.load(open(f"iso/videolar/{k['kaynak']}.json", encoding='utf8'))
    ALT = v['tilavet']['altyazi']
    bas = k['bas']
    # bitiş: verilmediyse bas+30..58 arasında biten son altyazı satırı
    son = k.get('son') or max([a[1] for a in ALT if bas + 30 <= a[1] <= bas + 58] or [bas + 50])
    son += .8
    _sg = sorted(v['tilavet']['segment'], key=lambda z: z[2])
    yasak = [] if k.get('tilavet_ok') else [(z[2], _sg[i + 1][2] if i + 1 < len(_sg) else 1e9) for i, z in enumerate(_sg) if z[0] != 'tts']
    # sabit: aralık elle seçildi (kaynak zaten kalite kapısından geçmiş v2) -> pencere kaydırma yok; kalite.py yine Short'u denetler
    tp = None if k.get('sabit') else temiz_pencere(os.path.abspath(f"{KAY}/{k['kaynak']}.mp4"), bas, ALT, yasak)
    if tp: bas, son = tp
    D = son - bas
    sg = sorted(v['tilavet']['segment'], key=lambda z: z[2])  # tilavet (everyayah) = Content ID hak talebi: kesitte olmasın
    til = [z for i, z in enumerate(sg) if z[0] != 'tts' and z[2] < son and (sg[i + 1][2] if i + 1 < len(sg) else 1e9) > bas]
    if til and not k.get('tilavet_ok'):
        print(f"ATLANDI {k['ad']}: kesitte tilavet var ({til[0][:2]}) -> Content ID; baska 'bas' sec ya da 'tilavet_ok': true")
        open(os.path.join(CIK, f"short_{k['ad']}_hizala.txt"), 'w', encoding='utf8').write('ATLANDI: kesitte tilavet var'); continue
    gor = {'font': 'Noto Serif', 'boy': 76, 'yazi': '&H00A8E6FF', 'kenar': '&H00100804', 'kutu': 1, 'kalin': 5, 'italik': 0, 'ust_y': 250, 'zemin': None, **k.get('gor', {})}
    ass = ("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 0\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\n"
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
           f"Style: Ust,{gor['font']},{gor['boy']},{gor['yazi']},&H000000FF,{gor['kenar']},{gor['kenar']},-1,{gor['italik']},0,0,100,100,0,0,{gor['kutu']},{gor['kalin']},0,8,60,60,{gor['ust_y']},1\n"
           "Style: Alt,Noto Serif,54,&H00F5F5F5,&H000000FF,&H00100804,&H64000000,-1,0,0,0,100,100,0,0,1,4,1,8,80,80,1585,1\n"
           "Style: Kanal,Noto Serif,38,&H00A8E6FF,&H000000FF,&H00100804,&H00000000,0,-1,0,0,100,100,0,0,1,3,0,2,60,60,70,1\n\n"
           "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    ass += f"Dialogue: 0,{zt(0)},{zt(D)},Ust,,0,0,0,,{{\\fad(0,300)}}{'\\N'.join(temiz(x) for x in k['ust'])}\n"
    ass += f"Dialogue: 0,{zt(D - 6)},{zt(D)},Kanal,,0,0,0,,{{\\fad(400,300)}}{k.get('son_yazi') or ('Full story on ▸ Noor at Night' if DIL == 'en' else 'Tamamı kanalda ▸ Nur Gecesi')}\n"
    sat = []
    for i, (t0, t1, _, yazi) in enumerate(ALT if k.get('altyazi', True) else []):
        if max(t1, t0 + .5) < bas or t0 > son: continue
        sat.append((max(0, t0 - bas), t1 - bas, yazi))
    sat = whisper_hizala(os.path.abspath(f"{KAY}/{k['kaynak']}.mp4"), bas, D, sat)
    for i, (t0, t1, yazi) in enumerate(sat):
        e = min(sat[i + 1][0] - .1, t1 + .7) if i + 1 < len(sat) else t1 + .7
        ass += f"Dialogue: 0,{zt(t0)},{zt(min(e, D))},Alt,,0,0,0,,{{\\fad(150,150)}}{temiz(yazi)}\n"
    af = os.path.join(CIK, f"short_{k['ad']}.ass"); open(af, 'w', encoding='utf8').write(ass)
    # Düzen v2 (24 Ara): 16:9 kare ortadan KARE kırpılır (gömülü altyazı bandı dışarıda kalır) ve 1080x1080 büyük gösterilir;
    # ilk kare SİYAH OLMAZ (IG/YT kapağı ilk kare + ilk saniyede kaydırma) -> görüntüde fade-in yok. kirp: [oran, üst pay] (kaynak yüksekliğine göre)
    ko, ky = 0.8, 0.03
    if v.get('altyazi'):  # kaynağa gömülü altyazı bandını kare dışında bırak (marj/boy 720p ölçeğinde)
        st = v.get('altyaziStil') or {}; band = (st.get('marj', 64) + 2.6 * st.get('boy', 44)) / 720
        if st.get('konum') == 'ust': ky = min(band, .4); ko = min(.8, .99 - ky)
        else: ko = max(.5, min(.8, 1 - band - .02 - ky))
    ko, ky = k.get('kirp', [ko, ky])
    kx = k.get('kx', .5)  # kare kırpmanın yatay yeri (0 sol, 1 sağ)
    # gor.zemin "0xRRGGBB": bulanık arka plan yerine o renge boyanmış zemin (her Short farklı görünsün)
    zem = f"drawbox=c={gor['zemin']}@0.82:t=fill" if gor['zemin'] else 'eq=brightness=-0.25'
    fc = (f"[0:v]split[a][b];[a]scale=-2:1920,crop=1080:1920,gblur=sigma=40,{zem}[bg];"
          f"[b]crop=ih*{ko}:ih*{ko}:(iw-ih*{ko})*{kx}:ih*{ky},scale=1080:1080[fg];[bg][fg]overlay=0:470,subtitles={os.path.basename(af)},"
          f"fade=out:st={D - .8:.2f}:d=0.8[v];[0:a]afade=in:st=0:d=0.15,afade=out:st={D - 1:.2f}:d=1[au]")
    out = f"short_{k['ad']}.mp4"
    subprocess.run([FF, '-y', '-loglevel', 'error', '-ss', str(bas), '-t', f"{D:.2f}", '-i', os.path.abspath(f"{KAY}/{k['kaynak']}.mp4"),
                    '-filter_complex', fc, '-map', '[v]', '-map', '[au]', '-c:v', 'libx264', '-crf', '20', '-preset', 'medium',
                    '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out], check=True, cwd=CIK)
    open(os.path.join(CIK, f"short_{k['ad']}_metin.bek"), 'w', encoding='utf8').write('\n'.join(y for _, _, y in sat))  # kalite.py --bek
    os.remove(af)
    if HATA:
        open(os.path.join(CIK, f"short_{k['ad']}_hizala.txt"), 'w', encoding='utf8').write('HATA\n' + HATA[-1])
    elif _RAPOR:
        kay, zs, ys = _RAPOR.pop()
        open(os.path.join(CIK, f"short_{k['ad']}_hizala.txt"), 'w', encoding='utf8').write('\n'.join(f'{z:6.1f}  ({q:+.1f})  {y}' for z, q, y in zip(zs, kay, ys)) + '\n\nDUYULAN:\n' + (DOKUM[-1] if DOKUM else ''))
    tags = k.get('tags', [])
    txt = (f"BAŞLIK:\n{k['title']}\n\nAÇIKLAMA:\n{k['description']}\n\n{'Full video on the channel' if DIL == 'en' else 'Tamamı kanalda'}: {v['yt']['title']}\n\n#shorts\n\n"
           f"ETİKETLER:\n{', '.join(tags)}\n\nİLGİLİ VİDEO: {v['yt']['title']}\n")
    open(os.path.join(CIK, f"short_{k['ad']}.txt"), 'w', encoding='utf8').write(txt)
    print('tamam', k['ad'], round(D, 1), 'sn')
