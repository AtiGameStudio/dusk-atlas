"""YouTube bulut yükleme kuyruğu (KV 'yt:sira'; worker nur-gecesi her ~10 dk bir adım işler).
  python nurgecesi/yt.py ekle --ad y08_mesnevi_papagan_v2 [--etiket hazir] [--kanal ng|en|da] --yayin "2026-12-28 21:00"
        [--eski VIDEO_ID] [--kapak-yok] [--cocuk] [--dil tr] [--kategori 22]
     Başlık/açıklama/etiket <ad>.txt'den (=== BAŞLIK/AÇIKLAMA/ETİKETLER ===), video <ad>.mp4, kapak <ad>.jpg.
     Bölüm zamanları 00:00 ile başlamıyorsa "00:00 Giriş" eklenir. --eski: yeni yüklenince eski video SİLİNİR.
     --dosya: release dosya adı farklıysa (Shorts: short_s05_yuz_yil); --kalite: <ad>_kalite.txt GEÇTİ olmadan yüklenmez.
     Metin/dosya henüz yoksa bulut 30 dk'da bir bakar, hazır olunca yükler (günlük kota dolarsa ertesi gün).
  python nurgecesi/yt.py yerel --yol <yerel.mp4> --txt <etiket/ad.txt> --yayin "YYYY-MM-DD HH:MM" [--kapak yerel.jpg] [--kanal]
     Bilgisayardaki dosyayı doğrudan yükler (büyük dosya da olur). --yayin verilmezse HEMEN herkese açık.
  python nurgecesi/yt.py liste | sil <id> | tekrar <id>
"""
import json, os, re, sys, time, urllib.request
from datetime import datetime, timedelta, timezone
try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass
sys.path.insert(0, os.path.dirname(__file__))
import ig

GH = 'https://github.com/AtiGameStudio/dusk-atlas/releases/download/'
TR = timezone(timedelta(hours=3))


def arg(ad, vars_=None):
    return sys.argv[sys.argv.index(ad) + 1] if ad in sys.argv else vars_


def txt_ayir(metin):
    bol, cur = {}, None
    for satir in metin.splitlines():
        m = re.match(r'^(?:=== ?(.+?) ?===|([A-ZÇĞİÖŞÜ ]{4,})(?: \((\w+)\))?:)$', satir.strip())
        if m:
            cur = (m.group(1) or m.group(2)).strip()
            if m.group(3) and m.group(3).upper() != 'EN': cur += ' ' + m.group(3).upper()  # "BAŞLIK (TR)" ayrı tutulur
            bol[cur] = []; continue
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
    kaynak_ad = arg('--dosya', ad)  # mp4/txt adı (Shorts: short_<ad>)
    yayin = arg('--yayin')
    if yayin: yayin = datetime.strptime(yayin, '%Y-%m-%d %H:%M').replace(tzinfo=TR).isoformat()
    g = {'id': f'{int(time.time())}-{ad[:20]}', 'kanal': arg('--kanal', 'ng'), 'kaynak': f'{et}/{kaynak_ad}.mp4',
         'kapak': None if '--kapak-yok' in sys.argv else f'{et}/{kaynak_ad}.jpg', 'baslik': None, 'txt': f'{et}/{kaynak_ad}.txt',
         'kalite': f'{et}/{ad}_kalite.txt' if '--kalite' in sys.argv else None, 'kategori': arg('--kategori', '22'), 'dil': arg('--dil', 'tr'), 'yayin': yayin,
         'cocuk': '--cocuk' in sys.argv, 'eski_sil': arg('--eski'), 'durum': 'bekliyor', 'eklendi': int(time.time() * 1000)}
    s = sira(); s.append(g); ig.koy('yt:sira', s)
    print('eklendi:', g['id'], '|', kaynak_ad, '|', yayin or 'hemen', '| eski sil:', g['eski_sil'])
elif k == 'yerel':
    import urllib.parse
    o = ig.al('yt:oauth' if arg('--kanal', 'ng') == 'ng' else 'yt:oauth:' + arg('--kanal'))
    tok = json.load(urllib.request.urlopen('https://oauth2.googleapis.com/token', urllib.parse.urlencode({'client_id': o['client_id'],
        'client_secret': o['client_secret'], 'refresh_token': o['refresh_token'], 'grant_type': 'refresh_token'}).encode(), timeout=60))['access_token']
    baslik, acik, etiket = txt_ayir(open(arg('--txt'), encoding='utf-8').read() if os.path.exists(arg('--txt')) else urllib.request.urlopen(GH + arg('--txt'), timeout=60).read().decode('utf-8'))
    if not baslik or len(baslik) > 100: sys.exit('başlık yok/uzun')
    acik = bolum_duzelt(acik)
    boy = os.path.getsize(arg('--yol'))  # dosya belleğe alınmaz, akıtılır
    st = {'privacyStatus': 'private' if arg('--yayin') else 'public', 'selfDeclaredMadeForKids': False}  # --yayin yoksa hemen herkese açık
    if arg('--yayin'): st['publishAt'] = datetime.strptime(arg('--yayin'), '%Y-%m-%d %H:%M').replace(tzinfo=TR).isoformat()
    govde = json.dumps({'snippet': {'title': baslik, 'description': acik, 'tags': etiket, 'categoryId': arg('--kategori', '22'), 'defaultLanguage': arg('--dil', 'tr'),
        'defaultAudioLanguage': arg('--dil', 'tr')}, 'status': st}).encode()
    r = urllib.request.urlopen(urllib.request.Request('https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status',
        govde, {'Authorization': 'Bearer ' + tok, 'Content-Type': 'application/json; charset=UTF-8', 'X-Upload-Content-Length': str(boy),
        'X-Upload-Content-Type': 'video/mp4'}), timeout=60)
    with open(arg('--yol'), 'rb') as ham:
        v = json.load(urllib.request.urlopen(urllib.request.Request(r.headers['Location'], ham, {'Authorization': 'Bearer ' + tok,
            'Content-Type': 'video/mp4', 'Content-Length': str(boy)}, method='PUT'), timeout=600))
    print('yüklendi:', v['id'], baslik, st.get('publishAt'))
    if arg('--kapak'):
        urllib.request.urlopen(urllib.request.Request(f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={v['id']}",
            open(arg('--kapak'), 'rb').read(), {'Authorization': 'Bearer ' + tok, 'Content-Type': 'image/jpeg'}), timeout=120); print('kapak tamam')
elif k == 'liste':
    for g in sira():
        print(g['id'], g['kanal'], g['durum'], (g.get('yayin') or '')[:16], g.get('video') or '', (g.get('baslik') or g['kaynak'])[:60],
              f"{g.get('ofset', 0) // 1048576}/{(g.get('boyut') or 0) // 1048576}MB", g.get('hata') or '')
elif k in ('sil', 'tekrar'):
    s = sira(); hedef = sys.argv[2]
    if k == 'sil': s = [g for g in s if g['id'] != hedef]
    else:
        for g in s:
            if g['id'] == hedef: g.update(durum='bekliyor', deneme=0, hata=None, yer=None, ofset=0)
    ig.koy('yt:sira', s); print('tamam')
