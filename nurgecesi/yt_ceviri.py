"""Videonun Türkçe başlık çevirisini değiştirir (açıklama ve diğer diller aynı kalır). python nurgecesi/yt_ceviri.py <kanal> <videoId> "<yeni TR başlık>" """
import sys, json, urllib.request, urllib.parse, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import ig
k, v, b = sys.argv[1:4]; assert len(b) <= 100, len(b); o = ig.al('yt:oauth'+('' if k == 'ng' else ':'+k))
t = json.load(urllib.request.urlopen('https://oauth2.googleapis.com/token', urllib.parse.urlencode({**{a: o[a] for a in ('client_id', 'client_secret', 'refresh_token')}, 'grant_type': 'refresh_token'}).encode()))['access_token']
def i(u, d=None): return json.load(urllib.request.urlopen(urllib.request.Request('https://www.googleapis.com/youtube/v3/'+u, json.dumps(d).encode() if d else None, {'Authorization': 'Bearer '+t, 'Content-Type': 'application/json'}, method='PUT' if d else 'GET')))
x = i('videos?part=localizations,snippet&id='+v)['items'][0]; L = x['localizations']; e = L['tr']['title']; L['tr']['title'] = b
r = i('videos?part=localizations', {'id': v, 'localizations': L}); print(v, '|', e, '→', r['localizations']['tr']['title'], '| diller', list(r['localizations']))
