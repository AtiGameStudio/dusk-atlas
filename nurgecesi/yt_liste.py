"""Nur Gecesi kanalındaki tüm videoları (planlılar dahil) listeler: id, durum, yayın zamanı (TR), süre, başlık.
Kullanım: python nurgecesi/yt_liste.py   (KV 'yt:oauth' refresh token'ı ile, salt okuma)"""
import json, os, sys, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone
sys.path.insert(0, os.path.dirname(__file__))
import ig

o = ig.al('yt:oauth')
if isinstance(o, str):
    o = json.loads(o)
veri = urllib.parse.urlencode({'client_id': o['client_id'], 'client_secret': o['client_secret'],
                               'refresh_token': o['refresh_token'], 'grant_type': 'refresh_token'}).encode()
tok = json.load(urllib.request.urlopen('https://oauth2.googleapis.com/token', veri, timeout=60))['access_token']


def api(yol, **p):
    r = urllib.request.Request('https://www.googleapis.com/youtube/v3/' + yol + '?' + urllib.parse.urlencode(p),
                               headers={'Authorization': 'Bearer ' + tok})
    return json.load(urllib.request.urlopen(r, timeout=60))


ups = api('channels', part='contentDetails', mine='true')['items'][0]['contentDetails']['relatedPlaylists']['uploads']
ids, sayfa = [], None
while True:
    p = dict(part='contentDetails', playlistId=ups, maxResults=50)
    if sayfa:
        p['pageToken'] = sayfa
    r = api('playlistItems', **p)
    ids += [i['contentDetails']['videoId'] for i in r['items']]
    sayfa = r.get('nextPageToken')
    if not sayfa:
        break
TR = timezone(timedelta(hours=3))
satir = []
for k in range(0, len(ids), 50):
    for v in api('videos', part='snippet,status,contentDetails', id=','.join(ids[k:k + 50]))['items']:
        s = v['status']
        z = s.get('publishAt') or v['snippet']['publishedAt']
        z = datetime.fromisoformat(z.replace('Z', '+00:00')).astimezone(TR).strftime('%Y-%m-%d %H:%M')
        satir.append((z, v['id'], s['privacyStatus'] + ('/planli' if s.get('publishAt') else ''),
                      v['contentDetails']['duration'], v['snippet']['title']))
for x in sorted(satir):
    print(*x, sep='  ')
