"""Anneyim, Soruyorum (anne kanalı; eski One Screw Left, Google kaydı hâlâ yt:oauth:dv). Metinler uyudumu/videolar.json: {ad:{baslik,aciklama,etiketler,yayin?,video?}}
  python nurgecesi/uy.py yukle <ad> [--kapak x.jpg] | liste | metin <ad> | tasi <ad> "YYYY-MM-DD HH:MM" | gizle <ad> | altyazi <ad> <srt>
Video uyudumu/cikti/<ad>.mp4, altyazı uyudumu/cikti/<ad>.srt, kapak uyudumu/kanal/k_<ad>.jpg kendiliğinden bulunur."""
import json, os, sys, urllib.request, urllib.parse
from datetime import datetime, timedelta, timezone
sys.stdout.reconfigure(encoding='utf-8'); K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, K)
import ig
D = os.path.join(K, '../uyudumu/videolar.json'); TR = timezone(timedelta(hours=3)); API = 'https://www.googleapis.com/'
V = json.load(open(D, encoding='utf-8'))
def token():
    o = ig.al('yt:oauth:dv'); return json.load(urllib.request.urlopen('https://oauth2.googleapis.com/token', urllib.parse.urlencode({**{k: o[k] for k in ('client_id', 'client_secret', 'refresh_token')}, 'grant_type': 'refresh_token'}).encode(), timeout=60))['access_token']
T = token()
def istek(yol, veri=None, yontem=None, tip='application/json; charset=UTF-8', ek=None, ham=False):
    if veri is not None and not isinstance(veri, bytes): veri = json.dumps(veri).encode()
    try: r = urllib.request.urlopen(urllib.request.Request(yol if yol.startswith('http') else API + yol, veri, {'Authorization': 'Bearer ' + T, 'Content-Type': tip, **(ek or {})}, method=yontem), timeout=900)
    except urllib.error.HTTPError as e: sys.exit(f'HTTP {e.code}: {e.read().decode()[:500]}')
    return r if ham else json.loads(r.read() or b'{}')
def cizgi():  # {CIZGI}: kendi çizgi filmimize yönlendiren satır; adı açık depoda durmaz, gizli ozel/ klasöründen okunur
    import glob; y = glob.glob(os.path.join(K, "../ozel/*/anne_yonlendirme.txt")); return open(y[0], encoding="utf-8").read().strip() if y else ""
def govde(v):
    import re; acik = re.sub(r'\n{3,}', '\n\n', v['aciklama'].replace('{CIZGI}', cizgi()))
    assert len(v['baslik']) <= 100, 'başlık uzun'
    st = {'privacyStatus': 'public', 'selfDeclaredMadeForKids': False, 'embeddable': True}
    if v.get('yayin'):
        z = datetime.strptime(v['yayin'], '%Y-%m-%d %H:%M').replace(tzinfo=TR)
        if z > datetime.now(TR) + timedelta(minutes=15): st.update(privacyStatus='private', publishAt=z.isoformat())
    return {'snippet': {'title': v['baslik'], 'description': acik, 'tags': v['etiketler'], 'categoryId': v.get('kategori', '27'), 'defaultLanguage': 'tr', 'defaultAudioLanguage': 'tr'},
            'status': st}
def yaz(): json.dump(V, open(D, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
def srt_koy(vid, yol):
    m = json.dumps({'snippet': {'videoId': vid, 'language': 'tr', 'name': '', 'isDraft': False}}).encode(); S = b'--uysinir'
    g = S + b'\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n' + m + b'\r\n' + S + b'\r\nContent-Type: application/octet-stream\r\n\r\n' + open(yol, 'rb').read() + b'\r\n' + S + b'--'
    print('altyazı', istek('upload/youtube/v3/captions?uploadType=multipart&part=snippet', g, 'POST', 'multipart/related; boundary=uysinir')['id'])
k = sys.argv[1]
if k == 'yukle':
    ad = sys.argv[2]; yol = os.path.join(K, '../uyudumu/cikti', ad + '.mp4'); v = V[ad]
    if v.get('video'): sys.exit('zaten yüklü: ' + v['video'])
    sys.path.insert(0, os.path.join(K, '../uyudumu')); import kapi; eksik = kapi.metin(ad)
    if eksik or not kapi.onayli(ad): sys.exit('KAPI KAPALI, yüklenmedi: ' + ('; '.join(eksik) or 'kareler ve kapak görülüp onaylanmamış ya da onaydan sonra değişmiş (kapi.py onay)'))
    ham = open(yol, 'rb').read()
    if b'moov' not in ham: sys.exit('dosya yarım (render bitmemiş): ' + yol)
    r = istek('upload/youtube/v3/videos?uploadType=resumable&part=snippet,status', govde(v), 'POST', ek={'X-Upload-Content-Length': str(len(ham)), 'X-Upload-Content-Type': 'video/mp4'}, ham=True)
    v['video'] = istek(r.headers['Location'], ham, 'PUT', 'video/mp4')['id']; yaz(); print('yüklendi', v['video'], v['baslik'], v.get('yayin') or 'HEMEN')
    kp = os.path.join(K, '../uyudumu/kanal/k_' + ad + '.jpg')
    if os.path.exists(kp): istek('upload/youtube/v3/thumbnails/set?videoId=' + v['video'], open(kp, 'rb').read(), 'POST', 'image/jpeg'); print('kapak tamam')
    sr = os.path.join(K, '../uyudumu/cikti', ad + '.srt')
    if os.path.exists(sr): srt_koy(v['video'], sr)
elif k in ('metin', 'tasi'):
    v = V[sys.argv[2]]
    if k == 'tasi': v['yayin'] = sys.argv[3]
    istek('youtube/v3/videos?part=snippet,status', {'id': v['video'], **govde(v)}, 'PUT'); yaz(); print('güncellendi')
elif k == 'gizle':  # planı kaldırır, videoyu gizli bırakır (silmez), kayıttan ayırır: gizle <ad>
    v = V[sys.argv[2]]; eski = v.pop('video'); r = istek('youtube/v3/videos?part=status', {'id': eski, 'status': {'privacyStatus': 'private', 'selfDeclaredMadeForKids': False}}, 'PUT'); v.setdefault('bozuk', []).append(eski); yaz(); print('gizlendi', eski, r['status'])
elif k == 'kapak': v = V[sys.argv[2]]; istek('upload/youtube/v3/thumbnails/set?videoId=' + v['video'], open(os.path.join(K, '../uyudumu/kanal/k_' + sys.argv[2] + '.jpg'), 'rb').read(), 'POST', 'image/jpeg'); print('kapak tamam', sys.argv[2])
elif k == 'altyazi': srt_koy(V[sys.argv[2]]['video'], sys.argv[3])
elif k == 'liste':
    ids = [v['video'] for v in V.values() if v.get('video')]
    for x in istek('youtube/v3/videos?part=snippet,status,statistics,processingDetails&id=' + ','.join(ids))['items'] if ids else []: print(x['id'], x['status']['privacyStatus'], x['status'].get('publishAt', ''), x['processingDetails']['processingStatus'], x['statistics'].get('viewCount'), x['snippet']['title'])
