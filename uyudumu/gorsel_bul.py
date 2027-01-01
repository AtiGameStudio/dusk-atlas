"""Serbest (CC0 / kamu malı) tablo ve foto bul: python uyudumu/gorsel_bul.py ara "sorgu" ... -> cikti/_bul.jpg + _bul.json ; al <no>=<ad> ...  -> iso/uy/<ad>.jpg + kaynak.json"""
import json, sys, io, time, urllib.request as U, urllib.parse as P
from PIL import Image, ImageDraw
sys.stdout.reconfigure(encoding='utf-8'); UA = {'User-Agent': 'MuseumImageLookup/1.0 (small personal script; python-urllib)'}; C = 'uyudumu/cikti/_bul'; g = lambda u: U.urlopen(U.Request(u, headers=UA), timeout=20).read()
if sys.argv[1] == 'ara':
    R = []
    for q in sys.argv[2:]:
        try: R += [dict(t=x['title'], c=x.get('creator'), l=x['license'], u=x['url'], th=x['thumbnail'], f=x.get('foreign_landing_url'), q=q) for x in json.loads(g('https://api.openverse.org/v1/images/?license=cc0,pdm&page_size=8&q=' + P.quote(q)))['results']]
        except Exception as e: print(q, e)
        time.sleep(1.5)
    T = Image.new('RGB', (12 * 156, 190 * ((len(R) + 11) // 12)), 'white'); d = ImageDraw.Draw(T)
    from concurrent.futures import ThreadPoolExecutor
    def th(x):
        for u in (x['th'], x['u']):
            try: return Image.open(io.BytesIO(g(u))).convert('RGB')
            except Exception: pass
    for i, im in enumerate(ThreadPoolExecutor(4).map(th, R)):
        if im: im.thumbnail((152, 172)); T.paste(im, (i % 12 * 156, i // 12 * 190))
        d.text((i % 12 * 156 + 3, i // 12 * 190 + 174), str(i), fill='red'); print(i, R[i]['t'][:50], '|', R[i]['c'], R[i]['l'])
    T.save(C + '.jpg'); json.dump(R, open(C + '.json', 'w', encoding='utf-8'), ensure_ascii=False)
else:
    R = json.load(open(C + '.json', encoding='utf-8')); K = json.load(open('iso/uy/kaynak.json', encoding='utf-8'))
    for a in sys.argv[2:]:
        i, ad = a.split('='); x = R[int(i)]
        try: im = Image.open(io.BytesIO(g(x['u']))).convert('RGB'); im.thumbnail((2400, 2400)); im.save(f'iso/uy/{ad}.jpg', quality=90); K[ad] = dict(ad=x['t'], kim=x['c'], lisans=x['l'], url=x['f']); print(ad, im.size)
        except Exception as e: print(ad, e)
    json.dump(K, open('iso/uy/kaynak.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
