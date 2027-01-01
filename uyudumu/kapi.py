"""Anneyim, Soruyorum KONTROL KAPISI. Bebek ve çocuk en hassas konu: buradan geçmeyen video yüklenmez (uy.py yukle bunu sorar).
python uyudumu/kapi.py metin <ad>         seslendirmeden ÖNCE: kaynak, yasaklı söz, uyarı
python uyudumu/kapi.py video <ad>         bitmiş mp4: ses, karartı, donma, kelime kelime dinleme + kare tablosu cikti/kapi_<ad>_N.jpg
python uyudumu/kapi.py onay <ad> "<not>"  bütün kareler ve kapak GÖZLE görüldükten sonra; mp4 + kapak + yayın metninin parmak izini yazar

is/<ad>.json içinde her paragrafın hesabı verilir:
  "kaynak": [{"p": [3, 6], "url": "https://...", "kanit": "kaynaktaki cümle, aynen"}]
  "kaynaksiz": {"0": "annenin sorusu"}   (bilgi vermeyen paragraf, nedeni yazılır)
  "uyarisiz": "neden doktor uyarısı gerekmiyor"   (yalnız sağlıkla ilgisiz videoda)
GÖZLE BAKARKEN: çıplak çocuk yok · yüzüstü/yastıklı/yorganlı/koltukta uyuyan bebek yok (yanlış örnek olarak bile) · bebek yaşı söylenenle uyuyor · anne üzgün/suçlu gösterilmiyor ·
yazı yüzün üstünde değil · görüntü söylenen cümleyi anlatıyor · yazı hatası yok."""
import sys, os, json, re, hashlib, subprocess, difflib
sys.stdout.reconfigure(encoding='utf-8'); K = os.path.dirname(os.path.abspath(__file__)); I = K + '/../iso'; C = K + '/cikti'; OY = K + '/onay.json'
YASAK = [(r'\b(mg|ml)\s*(ilaç|şurup|doz)|\bdoz(u|unu|aj\w*)?\b|antibiyotik|ağrı kesici|ateş düşürücü|parasetamol|ibuprofen|aspirin', 'ilaç / doz'), (r'takviye|vitamin ver|damla ver|bitki çayı|rezene|papatya çayı', 'takviye / bitkisel'), (r'tedavi ed(er|iyor)|iyileştirir|şifa|mucize|kesin çözüm|garantili|yüzde yüz (etkili|işe)|hiç ağlamayacak', 'vaat'), (r'otizm(li)? (belirtisi|olabilir)|teşhis|hastalığı var', 'teşhis'), (r'kötü anne|senin suçun|senin yüzünden|yanlış yapıyorsun|(?-i:\b[Ss]akın\b)|asla affetme', 'suçlama / korkutma'), (r'doktora gerek yok|doktora sormadan|aşı(ya|lar)? (gerek|zararl)', 'doktordan uzaklaştırma'), (r'ağlatarak|ağlasın bırak|odada yalnız ağla', 'ağlatma yöntemi'), (r'\b(pkk|seksi)\b', 'uygunsuz')]
J = lambda ad: json.load(open(f'{K}/is/{ad}.json', encoding='utf-8')); temiz = lambda s: re.sub(r'\s*\{\d+\}\s*', ' ', s).strip()
def yayin(ad): return json.load(open(f'{K}/videolar.json', encoding='utf-8')).get(ad)
def metin(ad, tam=True):
    j = J(ad); P = j['paragraf']; h = []; ks = j.get('kaynak', []); kz = j.get('kaynaksiz', {}); var = {p for q in ks for p in q['p']}
    for i in range(len(P)):
        if i not in var and not kz.get(str(i)): h.append(f'{i}. paragrafın kaynağı yok: {temiz(P[i]["soz"])[:80]}')
        if str(i) in kz and re.search(r'\d|yüzde|araştırma|bilim|uzman', temiz(P[i]['soz'])): h.append(f'{i}. paragraf kaynaksız sayılmış ama bilgi veriyor')
    for q in ks:
        if not q['url'].startswith('https://') or len(q.get('kanit', '')) < 15: h.append(f'kaynak eksik: {q}')
    Y = yayin(ad) or {}; hepsi = ' '.join([temiz(p['soz']) for p in P] + [json.dumps(p['goruntu'], ensure_ascii=False) for p in P] + [Y.get('baslik', ''), Y.get('aciklama', '')])
    if not Y.get('video'):  # kullanıcı, 1 Oca 2027: gövde gerçek görüntü, çizim yalnız destek grafiği
        G = [(p.get('sn', 1) * g.get('pay', 1) / sum(q.get('pay', 1) for q in p['goruntu']), g) for p in P for g in p['goruntu']]; pay = sum(s for s, g in G if g.get('klip') or g.get('foto')) / (sum(s for s, _ in G) or 1)
        if any(g['tip'] in ('iki', 'ezgi') for _, g in G): h.append('çizgi karakterli sahne var (kullanıcı istemiyor)')
        if pay < .7: h.append(f'gerçek görüntü payı %{pay * 100:.0f}, en az %70 olmalı')
    for r, a in YASAK:
        for m in re.finditer(r, hepsi, re.I): h.append(f'yasaklı söz ({a}): …{hepsi[max(0, m.start() - 40):m.end() + 30]}…')
    if not j.get('uyarisiz') and not re.search(r'doktor|ebe(n|ye|ni)|112', ' '.join(temiz(p['soz']) for p in P), re.I): h.append('videoda "doktorunu ara" uyarısı yok')
    L = json.load(open(f'{K}/klip.json', encoding='utf-8')) if os.path.exists(f'{K}/klip.json') else {}; kay = json.dumps(json.load(open(f'{I}/uy/kaynak.json', encoding='utf-8')))
    for p in P:
        for g in p['goruntu']:
            for kl in ([g['klip']] if g.get('klip') else []) + [f.split('/')[1] for f in g.get('foto', []) if f.startswith('klip/')]:
                v = L.get(str(kl).split('_')[0], {})
                if 'Free' not in v.get('lisans', '') or 'Restricted' in v.get('lisans', ''): h.append(f'klip {kl} lisansı serbest değil')
                if not v.get('bakildi'): h.append(f'klip {kl} gözle bakılıp onaylanmamış (klip.json "bakildi")')
            for a in (g.get('g'), g.get('g2')):
                if a and f'"{a}' not in kay: h.append(f'görsel {a} kaynak.json içinde yok')
    if tam:
        if not Y: h.append('videolar.json içinde yayın metni yok')
        else:
            for q in {q['url'] for q in ks}:
                if q not in Y['aciklama']: h.append(f'açıklamada kaynak bağlantısı yok: {q}')
            if not j.get('sessiz') and 'yapay zek' not in Y['aciklama'].lower(): h.append('açıklamada yapay ses notu yok')
            if 'muayene' not in Y['aciklama'].lower(): h.append('açıklamada "muayene yerine geçmez" notu yok')
    return h
def video(ad):
    import numpy as np; from PIL import Image, ImageDraw
    import imageio_ffmpeg; F = imageio_ffmpeg.get_ffmpeg_exe(); v = f'{C}/{ad}.mp4'; cfg = json.load(open(f'{I}/sahneler/uy_{ad}.json', encoding='utf-8')); h = []
    from concurrent.futures import ThreadPoolExecutor
    def olc(): return subprocess.run([F, '-hide_banner', '-i', v, '-vf', 'scale=320:-2,blackdetect=d=0.3:pix_th=0.08,freezedetect=n=0.0005:d=3', '-af', 'volumedetect,silencedetect=n=-45dB:d=2', '-f', 'null', '-'], capture_output=True, text=True, encoding='utf-8', errors='replace').stderr
    def kare(t):
        p = f'{C}/_kp_{ad}_{int(t * 100)}.jpg'; subprocess.run([F, '-v', 'error', '-y', '-ss', str(t), '-i', v, '-frames:v', '1', '-vf', 'scale=480:-2', p]); m = Image.open(p).convert('RGB'); m.load(); os.remove(p); return t, m
    O = cfg['olay']; Z = [0.0] + [round(o['t0'] + (o['t1'] - o['t0']) * k, 2) for o in O for k in ((.5, .93) if o['t1'] - o['t0'] > 5 else (.7,))]
    with ThreadPoolExecutor(3) as e: f = e.submit(olc); R = list(e.map(kare, Z)); s = f.result()
    d = re.search(r'Duration: (\d+):(\d+):([\d.]+)', s); sn = int(d[1]) * 3600 + int(d[2]) * 60 + float(d[3]); ort = float(re.search(r'mean_volume: (\S+)', s)[1]); tep = float(re.search(r'max_volume: (\S+)', s)[1]); print(f'süre {sn:.1f}, ses ort {ort}, tepe {tep}')
    if abs(sn - cfg['sure']) > .5: h.append(f'süre {sn} beklenen {cfg["sure"]}')
    if not -24 < ort < -12 or tep > -.1: h.append('ses düzeyi')
    h += ['karartı ' + m for m in re.findall(r'black_start:\S+ black_end:\S+', s)] + ['donmuş görüntü ' + m for m in re.findall(r'freeze_start: \S+', s)] + ['uzun sessizlik ' + m for m in re.findall(r'silence_start: \S+', s)]
    if cfg.get('dikey') and sn > 58: h.append('Short 58 sn üstü')
    w, b = R[0][1].size; n = 5 if w > b else 8; sat = 5 if w > b else 3
    for q in range(0, len(R), n * sat):
        P = R[q:q + n * sat]; T = Image.new('RGB', (n * (w if w > b else w * 2 // 3), sat * ((b if w > b else b * 2 // 3) + 16))); D = ImageDraw.Draw(T); ww = T.width // n; hh = T.height // sat
        for i, (t, m) in enumerate(P): T.paste(m.resize((ww - 4, hh - 16)), (i % n * ww, i // n * hh)); D.text((i % n * ww + 4, i // n * hh + hh - 14), f'{t:.1f} sn', fill='#fff')
        y = f'{C}/kapi_{ad}_{q // (n * sat)}.jpg'; T.save(y, quality=86); print('BAK:', y)
    if J(ad).get('sessiz'): return h  # konuşma yok, dinlenecek kelime yok
    from faster_whisper import WhisperModel; a = np.frombuffer(subprocess.run([F, '-v', 'error', '-i', v, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True).stdout, 'f4'); nr = lambda t: re.sub(r'[^a-z0-9çğıöşü]', '', t.replace('I', 'ı').replace('İ', 'i').replace('â', 'a').lower())
    D_ = [nr(k) for s_ in WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=4).transcribe(a, language='tr')[0] for k in s_.text.split()]; B = [nr(k) for p in J(ad)['paragraf'] if not p.get('efekt') for k in temiz(p['soz']).split()]; M = difflib.SequenceMatcher(None, D_, B, autojunk=False); print('dinleme uyumu', round(M.ratio(), 3)); print('   farklar:', [(' '.join(B[x:y]), ' '.join(D_[i:j])) for t, i, j, x, y in M.get_opcodes() if t != 'equal'])
    if M.ratio() < .8: h.append('dinleme uyumu düşük')
    return h
def iz(ad):
    f = hashlib.sha1(); [f.update(open(y, 'rb').read()) for y in (f'{C}/{ad}.mp4', f'{K}/kanal/k_{ad}.jpg') if os.path.exists(y)]; y = yayin(ad) or {}; f.update((y.get('baslik', '') + y.get('aciklama', '')).encode()); return f.hexdigest()
def onayli(ad): return os.path.exists(OY) and json.load(open(OY, encoding='utf-8')).get(ad, {}).get('iz') == iz(ad)
if __name__ == '__main__':
    k, ad = sys.argv[1:3]; h = metin(ad, k != 'metin') if k != 'video' else metin(ad, False) + video(ad)
    if k == 'onay' and not h:
        assert len(sys.argv) > 3 and len(sys.argv[3]) > 30, 'ne gördüğünü yaz'; O = json.load(open(OY, encoding='utf-8')) if os.path.exists(OY) else {}; O[ad] = {'iz': iz(ad), 'not': sys.argv[3]}; json.dump(O, open(OY, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'{ad} {k}: ' + ('GEÇTİ' if not h else 'KALDI\n - ' + '\n - '.join(h))); sys.exit(bool(h))
