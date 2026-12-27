"""Asecko Studio (kanal kodu ase) yükleyici. Metinler asecko/videolar.json: {ad:{baslik,aciklama,etiketler,kategori,yayin?,baslik_en?,aciklama_en?,video?}}
  python nurgecesi/ase.py yukle <ad> <video.mp4> | liste | tasi <ad> "YYYY-MM-DD HH:MM" | kapak <ad> <jpg> | kanal
KURAL: bu kullanıcının kişisel hesabı. Abonelik, beğeni ve başkasına yorum işlemi bu dosyaya EKLENMEZ.
"""
import json, os, sys, urllib.request, urllib.parse
from datetime import datetime, timedelta, timezone
sys.stdout.reconfigure(encoding='utf-8'); K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, K)
import ig
D = os.path.join(K, '../asecko/videolar.json'); TR = timezone(timedelta(hours=3)); API = 'https://www.googleapis.com/'; KANAL = 'UCFof1wrTcXO5b4Bru7Uvc6Q'
V = json.load(open(D, encoding='utf-8')); o = ig.al('yt:oauth:ase')
T = json.load(urllib.request.urlopen('https://oauth2.googleapis.com/token', urllib.parse.urlencode({**{k: o[k] for k in ('client_id', 'client_secret', 'refresh_token')}, 'grant_type': 'refresh_token'}).encode(), timeout=60))['access_token']
def istek(yol, veri=None, yontem=None, tip='application/json; charset=UTF-8', ek=None, ham=False):
    if veri is not None and not isinstance(veri, bytes): veri = json.dumps(veri).encode()
    try: r = urllib.request.urlopen(urllib.request.Request(yol if yol.startswith('http') else API + yol, veri, {'Authorization': 'Bearer ' + T, 'Content-Type': tip, **(ek or {})}, method=yontem), timeout=900)
    except urllib.error.HTTPError as e: sys.exit(f'HTTP {e.code}: {e.read().decode()[:500]}')
    return r if ham else json.loads(r.read() or b'{}')
kan = istek('youtube/v3/channels?part=snippet,statistics,status&mine=true')['items'][0]
if kan['id'] != KANAL: sys.exit('YANLIŞ KANAL bağlı: ' + kan['snippet']['title'])
def govde(v):
    assert len(v['baslik']) <= 100, 'başlık uzun'
    st = {'privacyStatus': 'public', 'selfDeclaredMadeForKids': False, 'embeddable': True}
    if v.get('yayin'):
        z = datetime.strptime(v['yayin'], '%Y-%m-%d %H:%M').replace(tzinfo=TR)
        if z > datetime.now(TR) + timedelta(minutes=10): st.update(privacyStatus='private', publishAt=z.isoformat())
    g = {'snippet': {'title': v['baslik'], 'description': v['aciklama'], 'tags': v['etiketler'], 'categoryId': v.get('kategori', '23'), 'defaultLanguage': 'tr', 'defaultAudioLanguage': 'tr'}, 'status': st}
    if v.get('baslik_en'): g['localizations'] = {'en': {'title': v['baslik_en'], 'description': v['aciklama_en']}}
    return g
def yaz(): json.dump(V, open(D, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
k = sys.argv[1]
if k == 'yukle':
    v = V[sys.argv[2]]
    if v.get('video'): sys.exit('zaten yüklü: ' + v['video'])
    ham = open(sys.argv[3], 'rb').read(); g = govde(v)
    r = istek('upload/youtube/v3/videos?uploadType=resumable&part=' + ','.join(g), g, 'POST', ek={'X-Upload-Content-Length': str(len(ham)), 'X-Upload-Content-Type': 'video/mp4'}, ham=True)
    v['video'] = istek(r.headers['Location'], ham, 'PUT', 'video/mp4')['id']; yaz(); print('yüklendi', v['video'], v['baslik'], g['status'].get('publishAt', 'HEMEN'))
elif k == 'tasi':
    v = V[sys.argv[2]]; v['yayin'] = sys.argv[3]; g = govde(v); istek('youtube/v3/videos?part=' + ','.join(g), {'id': v['video'], **g}, 'PUT'); yaz(); print('güncellendi')
elif k == 'kapak': istek('upload/youtube/v3/thumbnails/set?videoId=' + V[sys.argv[2]]['video'], open(sys.argv[3], 'rb').read(), 'POST', 'image/jpeg'); print('kapak kondu')
elif k == 'kanal': print(kan['snippet']['title'], kan['snippet'].get('customUrl'), kan['statistics'], kan['status'])
elif k == 'liste':
    ids = [v['video'] for v in V.values() if v.get('video')]
    for x in istek('youtube/v3/videos?part=snippet,status,statistics,processingDetails&id=' + ','.join(ids))['items'] if ids else []: print(x['id'], x['status']['privacyStatus'], x['status'].get('publishAt', ''), x['processingDetails']['processingStatus'], x['statistics'].get('viewCount'), x['snippet']['title'])
