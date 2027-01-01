"""Örnek alınacak kanalların yüklemeleri, izlenmeye göre + görülen kare tablosu. python uyudumu/arge/kanal_olc.py "Bimo Çizgi|..." (adlar etiket.json içinden)  → kanal.json"""
import json, os, sys, urllib.parse as P, urllib.request as U, concurrent.futures as C
sys.stdout.reconfigure(encoding='utf-8'); K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, K + '/../../nurgecesi'); import ig
R = json.load(open(K + '/etiket.json', encoding='utf-8')); D = K + '/kanal.json'; Z = json.load(open(D, encoding='utf-8')) if os.path.exists(D) else {}
o = ig.al('yt:oauth:dv'); T = json.load(U.urlopen('https://oauth2.googleapis.com/token', P.urlencode({**{k: o[k] for k in ('client_id', 'client_secret', 'refresh_token')}, 'grant_type': 'refresh_token'}).encode(), timeout=60))['access_token']
api = lambda y: json.load(U.urlopen(U.Request('https://www.googleapis.com/youtube/v3/' + y, headers={'Authorization': 'Bearer ' + T}), timeout=60))
def g(ad):
    c = ad if ad.startswith('UC') else max((k for k, v in R['k'].items() if v['ad'].startswith(ad)), key=lambda k: R['k'][k]['ab']); I = []; s = ''
    for _ in range(4):
        r = api(f'playlistItems?part=contentDetails&maxResults=50&playlistId=UU{c[2:]}' + (f'&pageToken={s}' if s else '')); I += [x['contentDetails']['videoId'] for x in r['items']]; s = r.get('nextPageToken')
        if not s: break
    V = [x for n in range(0, len(I), 50) for x in api('videos?part=snippet,statistics,contentDetails&id=' + ','.join(I[n:n + 50]))['items']]
    return ad, c, sorted([dict(id=x['id'], b=x['snippet']['title'], tr=x['snippet']['publishedAt'][:10], iz=int(x['statistics'].get('viewCount', 0)), be=int(x['statistics'].get('likeCount', 0)), yo=int(x['statistics'].get('commentCount', 0)), sn=x['contentDetails']['duration'][2:]) for x in V], key=lambda v: -v['iz'])
with C.ThreadPoolExecutor(6) as h:
    for ad, c, V in h.map(g, sys.argv[1].split('|')):
        Z[c] = V; k = R['k'].get(c, {}); print(f"\n## {ad} {c} {k.get('ab')} abone, {len(V)} video, ortanca {V[len(V)//2]['iz']:,}, son {V and max(v['tr'] for v in V)}")
        for v in V[:12]: print(f"{v['iz']:>10,} beğ{v['be']:>7,} yor{v['yo']:>5} {v['tr']} {v['sn']:>6} {v['id']} {v['b'][:90]}")
json.dump(Z, open(D, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
