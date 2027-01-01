"""Wikimedia Commons'tan kamu malı/CC0 tablo: python uyudumu/commons.py "sorgu" ... (önizleme cikti/_bul.jpg); sonra gorsel_bul.py al <no>=<ad>"""
import json, sys, io, time, urllib.request as U, urllib.parse as P
from PIL import Image, ImageDraw
sys.stdout.reconfigure(encoding='utf-8'); UA = {'User-Agent': 'MuseumImageLookup/1.0 (small personal script; python-urllib)'}; C = 'uyudumu/cikti/_bul'; R = []
g = lambda u: U.urlopen(U.Request(u, headers=UA), timeout=20).read()
for q in sys.argv[1:]:
    for _ in range(3):
        try:
            d = json.loads(g('https://commons.wikimedia.org/w/api.php?' + P.urlencode(dict(action='query', format='json', generator='search', gsrsearch=q, gsrnamespace=6, gsrlimit=6, prop='imageinfo', iiprop='url|extmetadata', iiurlwidth=1920, iiextmetadatafilter='LicenseShortName|Artist'))))
            if 'error' in d: time.sleep(5); continue
            for p in d.get('query', {}).get('pages', {}).values():
                i = p['imageinfo'][0]; l = i['extmetadata'].get('LicenseShortName', {}).get('value', '')
                if l.lower() in ('public domain', 'cc0', 'pdm-owner') and i['url'].lower().endswith(('jpg', 'jpeg', 'png', 'tif', 'tiff')): R.append(dict(t=p['title'][5:], c='', l=l, u=i.get('thumburl') or i['url'], f=i['descriptionurl'], q=q))
            break
        except Exception as e: print(q, e); time.sleep(4)
    time.sleep(1.2)
T = Image.new('RGB', (12 * 156, max(190, 190 * ((len(R) + 11) // 12))), 'white'); d = ImageDraw.Draw(T)
for i, x in enumerate(R):
    try: im = Image.open(io.BytesIO(g(x['u'].replace('/1920px-', '/330px-')))).convert('RGB'); im.thumbnail((152, 172)); T.paste(im, (i % 12 * 156, i // 12 * 190))
    except Exception as e: print(i, str(e)[:60])
    d.text((i % 12 * 156 + 3, i // 12 * 190 + 174), str(i), fill='red'); print(i, x['t'][:80], x['l']); time.sleep(.15)
T.save(C + '.jpg'); json.dump(R, open(C + '.json', 'w', encoding='utf-8'), ensure_ascii=False)
