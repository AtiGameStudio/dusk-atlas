"""Etiket sayfası ölçümü (kullanıcı 1 Oca): youtube.com/hashtag/<etiket>/shorts + normal. Her videonun izlenme, beğeni, yorum, tarih; kanalının abone/video sayısı.
python uyudumu/arge/etiket_olc.py "hamilelik|yenianne|..."  → etiket.json (birikir)"""
import yt_dlp, json, os, sys, urllib.parse as P, urllib.request as U, concurrent.futures as C
sys.stdout.reconfigure(encoding='utf-8'); K = os.path.dirname(os.path.abspath(__file__)); D = K + '/etiket.json'; sys.path.insert(0, K + '/../../nurgecesi'); import ig
R = json.load(open(D, encoding='utf-8')) if os.path.exists(D) else {'v': {}, 'k': {}}
o = ig.al('yt:oauth:dv'); T = json.load(U.urlopen('https://oauth2.googleapis.com/token', P.urlencode({**{k: o[k] for k in ('client_id', 'client_secret', 'refresh_token')}, 'grant_type': 'refresh_token'}).encode(), timeout=60))['access_token']
api = lambda y: json.load(U.urlopen(U.Request('https://www.googleapis.com/youtube/v3/' + y, headers={'Authorization': 'Bearer ' + T}), timeout=60))
def g(a):
    e, s = a
    try: r = yt_dlp.YoutubeDL(dict(quiet=True, extract_flat=True, no_warnings=True, ignoreerrors=True, playlistend=60)).extract_info(f'https://www.youtube.com/hashtag/{P.quote(e)}{s}', download=False)
    except Exception as x: return e, s, []
    return e, s, [q['id'] for q in (r or {}).get('entries', []) if q and q.get('id') and len(q['id']) == 11]
with C.ThreadPoolExecutor(6) as h:
    for e, s, I in h.map(g, [(e, s) for e in sys.argv[1].split('|') for s in ('', '/shorts')]):
        print(e, s, len(I))
        for i in I: R['v'].setdefault(i, {'e': []})['e'].append(e)
B = [i for i, v in R['v'].items() if 'iz' not in v]
for n in range(0, len(B), 50):
    for x in api('videos?part=snippet,statistics,contentDetails&id=' + ','.join(B[n:n + 50]))['items']:
        s, t = x['snippet'], x['statistics']; R['v'][x['id']].update(b=s['title'], tr=s['publishedAt'][:10], dil=s.get('defaultAudioLanguage') or s.get('defaultLanguage'), k=s['channelId'], ka=s['channelTitle'], iz=int(t.get('viewCount', 0)), be=int(t.get('likeCount', 0)), yo=int(t.get('commentCount', 0)), sn=x['contentDetails']['duration'])
B = list({v['k'] for v in R['v'].values() if v.get('k')} - set(R['k']))
for n in range(0, len(B), 50):
    for x in api('channels?part=snippet,statistics&id=' + ','.join(B[n:n + 50]))['items']: t = x['statistics']; R['k'][x['id']] = dict(ad=x['snippet']['title'], ab=int(t.get('subscriberCount', 0)), vd=int(t.get('videoCount', 0)), iz=int(t.get('viewCount', 0)), ac=x['snippet']['publishedAt'][:10], ul=x['snippet'].get('country'))
json.dump(R, open(D, 'w', encoding='utf-8'), ensure_ascii=False, indent=0); print(len(R['v']), 'video', len(R['k']), 'kanal')
