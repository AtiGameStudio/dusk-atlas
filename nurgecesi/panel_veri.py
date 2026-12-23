"""Nur Gecesi Paneli verisi: ofis/public/veri/yt.json + kapaklar (ofis/public/veri/k/<kod>.jpg).
python nurgecesi/panel_veri.py   → sonra ofis'i deploy et (cd ofis; npx wrangler@4 pages deploy public --project-name para-ofisi --branch main)
Kaynak: plan_html.py'deki UZUN/SHORT listeleri, iso/videolar/*.json (yt), iso/nur_shorts/*.json, D:/NurGecesi/metinler/*.txt (varsa).
"Yükledim" durumu panelde tutulur (KV yt:yuklendi); burada sadece varsayılan (plan_html'deki 1/0) yazılır.
"""
import json, os, glob, io, re, urllib.request
from PIL import Image

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ISO = KOK + '/iso'; D = 'D:/NurGecesi'
OUT = KOK + '/ofis/public/veri'; os.makedirs(OUT + '/k', exist_ok=True)
src = open(os.path.join(KOK, 'nurgecesi/plan_html.py'), encoding='utf8').read()
ns = {}; exec(src[src.index('UZUN = ['):src.index('def yil')], ns)
UZUN, SHORT_TARIH = ns['UZUN'], ns['SHORT_TARIH']
AY = {'Aralık': 12, 'Ocak': 1, 'Şubat': 2, 'Mart': 3}


def iso(tar, saat):
    g, ay = tar.split(); y = 2027 if AY[ay] < 12 else 2026
    return f'{y}-{AY[ay]:02d}-{int(g):02d}T{saat}'


def txt_oku(p):
    s = open(p, encoding='utf8').read(); r = {}
    for blok in s.split('=== ')[1:]:
        bas, _, govde = blok.partition(' ===\n'); r[bas.strip()] = govde.strip()
    return r.get('BAŞLIK', ''), r.get('AÇIKLAMA', ''), r.get('ETİKETLER', '')


def kapak(kod, hedef, w=360):
    yol = f'{OUT}/k/{hedef}.jpg'
    if os.path.exists(yol): return f'/veri/k/{hedef}.jpg'
    try:
        ham = urllib.request.urlopen(f'https://github.com/AtiGameStudio/dusk-atlas/releases/download/hazir/{kod}.jpg', timeout=60).read()
        im = Image.open(io.BytesIO(ham)).convert('RGB'); im = im.resize((w, int(w * im.height / im.width)), Image.LANCZOS); im.save(yol, 'JPEG', quality=82)
        return f'/veri/k/{hedef}.jpg'
    except Exception as e:
        print('kapak yok', kod, e); return None


uzun = []
for no, kod, tar, gun, kisa, v, *sa in UZUN:
    saat = (sa or ['21:00'])[0]; ad = f'{no:02d} - {tar} - {kisa}'
    tp = f'{D}/metinler/{ad}.txt'
    if os.path.exists(tp): b, a, t = txt_oku(tp)
    else:
        y = json.load(open(f'{ISO}/videolar/{kod}.json', encoding='utf8')).get('yt', {})
        b, a, t = y.get('title', ''), y.get('description', ''), ', '.join(y.get('tags', []))
    uzun.append({'id': kod, 'no': 'T1' if kod.startswith('t') else f'{no:02d}', 'zaman': iso(tar, saat), 'kisa': kisa, 'baslik': b, 'aciklama': a, 'etiket': t,
                 'dosya': ad + '.mp4', 'indir': f'https://github.com/AtiGameStudio/dusk-atlas/releases/download/hazir/{kod}.mp4', 'kapak_indir': f'https://github.com/AtiGameStudio/dusk-atlas/releases/download/hazir/{kod}.jpg', 'kapak': kapak(kod, kod), 'klasorde': os.path.exists(f'{D}/videolar/{ad}.mp4')})
    uzun[-1]['varsayilan'] = bool(v) or not uzun[-1]['klasorde']  # klasörde yoksa yüklenmiş (kullanıcı yükleyince siler)

shorts = []
for pj in sorted(glob.glob(f'{ISO}/nur_shorts/*.json')):
    for s in json.load(open(pj, encoding='utf8')):
        kaynak = s['kaynak']; uz = next(u for u in UZUN if u[1] == kaynak)
        if 'tarih' in s: etk, tar, saat, dosya = s['etiket'], s['tarih'], s['saat'], s['dosya']
        else:
            n = int(s['ad'][1:3]); etk, tar, saat, dosya = f'{n:02d}', SHORT_TARIH[n - 1], '19:00', f'S{n:02d} - {SHORT_TARIH[n - 1]} - Short'
        ub = json.load(open(f'{ISO}/videolar/{kaynak}.json', encoding='utf8'))['yt']['title']
        shorts.append({'id': 's_' + s['ad'], 'no': 'S' + etk, 'zaman': iso(tar, saat), 'kisa': s['title'].replace(' #shorts', ''), 'baslik': s['title'],
                       'aciklama': s['description'] + f'\n\nTamamı kanalda: {ub}\n\n#shorts', 'etiket': ', '.join(s.get('tags', [])),
                       'dosya': dosya + '.mp4', 'indir': f'https://github.com/AtiGameStudio/dusk-atlas/releases/download/shorts/short_{s["ad"]}.mp4', 'kapak': kapak(kaynak, kaynak), 'ilgili': f"{uz[0]:02d} · {ub}", 'klasorde': os.path.exists(f'{D}/videolar/{dosya}.mp4')})
        shorts[-1]['varsayilan'] = not shorts[-1]['klasorde']

# Henüz üretilmemiş Shorts (her uzun videodan 1, uzundan 1 gün sonra 19:00): Claude'un işi
shorts = list({s['id']: s for s in shorts}.values())  # aynı Short birden çok partide (yeniden üretim): sonuncusu geçerli
var = {s['no'] for s in shorts}
eksik = [{'no': f'S{i:02d}', 'zaman': iso(SHORT_TARIH[i - 1], '19:00'), 'kaynak': next(u[4] for u in UZUN if u[0] == i)}
         for i in range(1, 13) if f'S{i:02d}' not in var]

json.dump({'uzun': uzun, 'shorts': shorts, 'eksik_shorts': eksik}, open(OUT + '/yt.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(f'yt.json: {len(uzun)} uzun, {len(shorts)} short, {len(eksik)} eksik short')
