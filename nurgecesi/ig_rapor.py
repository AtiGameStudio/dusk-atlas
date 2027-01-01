"""Instagram gönderi raporu. python nurgecesi/ig_rapor.py as|ati|ng [adet]  (izlenme, erişim, ort. izleme, kaydetme, yorumlar)"""
import json, sys, os, re, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding='utf-8'); K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, K); import ig
ns = re.search(r'binding\s*=\s*"SECIM"[^\[]*?id\s*=\s*"(\w+)"', open(K + '/yayinci/wrangler.toml', encoding='utf-8').read(), re.S).group(1)
r = urllib.request.Request(f'https://api.cloudflare.com/client/v4/accounts/{ig.A}/storage/kv/namespaces/{ns}/values/ng:token', headers={'Authorization': 'Bearer ' + ig.TOK}); T = urllib.request.urlopen(r, timeout=60).read().decode().strip()
try: j = json.loads(T); T = j if isinstance(j, str) else j.get('token') or j.get('access_token')
except ValueError: pass
def g(yol, **p):
    try: return json.load(urllib.request.urlopen('https://graph.facebook.com/v27.0/' + yol + '?' + urllib.parse.urlencode({**p, 'access_token': T}), timeout=60))
    except urllib.error.HTTPError as e: return {'hata': e.read().decode()[:200]}
H = {'as': '17841480865013963', 'ati': '17841477706975152', 'ng': '17841459733142856'}[sys.argv[1]]; print(g(H, fields='username,followers_count,media_count'))
def bir(m):
    s = g(m['id'] + '/insights', metric='views,reach,saved,shares,total_interactions,ig_reels_avg_watch_time' if m.get('media_product_type') == 'REELS' else 'views,reach,saved,shares'); d = {x['name']: x['values'][0]['value'] for x in s.get('data', [])}
    y = g(m['id'] + '/comments', fields='id,text,username,timestamp,replies{username,text}', limit=30).get('data', []) if m.get('comments_count') else []
    return f"{m['timestamp'][:16]} {m['id']} beğ {m.get('like_count')} yor {m.get('comments_count')} {d or s} {(m.get('caption') or '')[:55]!r}\n" + ''.join(f"     Y {c['id']} {c.get('username')}: {c['text'][:160]!r} cevap:{[q['username'] for q in c.get('replies', {}).get('data', [])]}\n" for c in y)
with ThreadPoolExecutor(6) as ex: print(''.join(ex.map(bir, g(H + '/media', fields='id,caption,timestamp,like_count,comments_count,media_product_type', limit=int(sys.argv[2]) if len(sys.argv) > 2 else 8).get('data', []))))
