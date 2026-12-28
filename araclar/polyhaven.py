"""Poly Haven'dan CC0 model/HDRI indirir (gerçek taranmış eşyalar, atıf zorunlu değil).
python araclar/polyhaven.py model <ad> [1k|2k]   -> iso/varlik/<ad>/<ad>.gltf
python araclar/polyhaven.py hdri <ad> [1k|2k]    -> iso/varlik/<ad>.hdr
python araclar/polyhaven.py doku <ad> [1k|2k]    -> iso/varlik/<ad>/ (gltf + dokular)"""
import sys, os, json, urllib.request
from concurrent.futures import ThreadPoolExecutor
K = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'iso', 'varlik')
al = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=60).read()
tur, ad = sys.argv[1:3]; boy = sys.argv[3] if len(sys.argv) > 3 else '1k'
d = json.loads(al('https://api.polyhaven.com/files/' + ad))
if tur == 'hdri':
    os.makedirs(K, exist_ok=True); open(os.path.join(K, ad + '.hdr'), 'wb').write(al(d['hdri'][boy]['hdr']['url']))
else:
    g = d['gltf'][boy]['gltf']; H = os.path.abspath(os.path.join(K, ad)); os.makedirs(H, exist_ok=True)
    def yaz(c):
        y, u = c; f = os.path.abspath(os.path.join(H, y)); assert f.startswith(H + os.sep) and u.startswith('https://dl.polyhaven.org/'), (y, u)
        os.makedirs(os.path.dirname(f), exist_ok=True); open(f, 'wb').write(al(u))
    with ThreadPoolExecutor(5) as ex: list(ex.map(yaz, [(ad + '.gltf', g['url'])] + [(y, v['url']) for y, v in g['include'].items()]))
print('indi', ad, boy)
