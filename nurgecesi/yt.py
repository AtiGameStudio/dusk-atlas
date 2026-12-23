"""YouTube bulut yükleme kuyruğu (KV 'yt:sira'; worker nur-gecesi her ~10 dk bir adım işler).
  python nurgecesi/yt.py ekle --ad y08_mesnevi_papagan_v2 [--etiket hazir] [--kanal ng|en|da] --yayin "2026-12-28 21:00"
        [--eski VIDEO_ID] [--kapak-yok] [--cocuk] [--dil tr] [--kategori 22]
     Başlık/açıklama/etiket <ad>.txt'den (=== BAŞLIK/AÇIKLAMA/ETİKETLER ===), video <ad>.mp4, kapak <ad>.jpg.
     Bölüm zamanları 00:00 ile başlamıyorsa "00:00 Giriş" eklenir. --eski: yeni yüklenince eski video SİLİNİR.
  python nurgecesi/yt.py liste | sil <id> | tekrar <id>
"""
import json, os, re, sys, time, urllib.request
from datetime import datetime, timedelta, timezone
sys.path.insert(0, os.path.dirname(__file__))
import ig

GH = 'https://github.com/AtiGameStudio/dusk-atlas/releases/download/'
TR = timezone(timedelta(hours=3))


def arg(ad, vars_=None):
    return sys.argv[sys.argv.index(ad) + 1] if ad in sys.argv else vars_


def txt_ayir(metin):
    bol, cur = {}, None
    for satir in metin.splitlines():
        m = re.match(r'^=== (.+) ===$', satir.strip())
        if m: cur = m.group(1); bol[cur] = []; continue
        if cur: bol[cur].append(satir)
    al = lambda *k: next(('\n'.join(bol[x]).strip() for x in k if x in bol), '')
    return al('BAŞLIK', 'TITLE'), al('AÇIKLAMA', 'DESCRIPTION'), [t.strip() for t in al('ETİKETLER', 'TAGS').replace('\n', ',').split(',') if t.strip()]


def bolum_duzelt(acik):
    sat = acik.splitlines()
    zi = [i for i, s in enumerate(sat) if re.match(r'^\d{1,2}:\d{2}(:\d{2})?\s', s)]
    if zi and not re.match(r'^0?0:00\s', sat[zi[0]]):
        sat.insert(zi[0], '00:00 Giriş' if '--dil' not in sys.argv or arg('--dil') == 'tr' else '00:00 Intro')
    return '\n'.join(sat)


def sira(): return ig.al('yt:sira', []) or []


k = sys.argv[1] if len(sys.argv) > 1 else 'liste'
if k == 'ekle':
    ad, et = arg('--ad'), arg('--etiket', 'hazir')
    metin = urllib.request.urlopen(GH + f'{et}/{ad}.txt', timeout=60).read().decode('utf-8')
    baslik, acik, etiket = txt_ayir(metin)
    if not baslik: sys.exit('başlık bulunamadı')
    if len(baslik) > 100: sys.exit(f'başlık 100 karakteri aşıyor ({len(baslik)})')
    acik = bolum_duzelt(acik)
    while len(', '.join(etiket)) > 480: etiket.pop()
    yayin = arg('--yayin')
    if yayin: yayin = datetime.strptime(yayin, '%Y-%m-%d %H:%M').replace(tzinfo=TR).isoformat()
    g = {'id': f'{int(time.time())}-{ad[:20]}', 'kanal': arg('--kanal', 'ng'), 'kaynak': f'{et}/{ad}.mp4',
         'kapak': None if '--kapak-yok' in sys.argv else f'{et}/{ad}.jpg', 'baslik': baslik, 'aciklama': acik,
         'etiketler': etiket, 'kategori': arg('--kategori', '22'), 'dil': arg('--dil', 'tr'), 'yayin': yayin,
         'cocuk': '--cocuk' in sys.argv, 'eski_sil': arg('--eski'), 'durum': 'bekliyor', 'eklendi': int(time.time() * 1000)}
    s = sira(); s.append(g); ig.koy('yt:sira', s)
    print('eklendi:', g['id'], '|', baslik, '|', yayin or 'hemen', '| eski sil:', g['eski_sil'])
elif k == 'liste':
    for g in sira():
        print(g['id'], g['kanal'], g['durum'], (g.get('yayin') or '')[:16], g.get('video') or '', g['baslik'][:60],
              f"{g.get('ofset', 0) // 1048576}/{(g.get('boyut') or 0) // 1048576}MB", g.get('hata') or '')
elif k in ('sil', 'tekrar'):
    s = sira(); hedef = sys.argv[2]
    if k == 'sil': s = [g for g in s if g['id'] != hedef]
    else:
        for g in s:
            if g['id'] == hedef: g.update(durum='bekliyor', deneme=0, hata=None, yer=None, ofset=0)
    ig.koy('yt:sira', s); print('tamam')
