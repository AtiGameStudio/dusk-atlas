"""Shopier ilan görselleri (1200x1200), urunler/<uNN>/ilan.json'a göre.
python urunler/ilan.py urunler/<uNN> <uret.js çıktı klasörü>
ilan.json: {"baslik": "..", "alt": "..", "satir": "..", "gorseller": [
  {"tip": "yelpaze"|"sayfa", "ek": "Safak", "parca": [3,1,4] (kart ya da sayfa no), "zemin": [[r,g,b],[r,g,b]], "renk": [r,g,b], "renk2": [r,g,b], "alt": ".." (isteğe bağlı)}]}"""
import sys, os, json
from PIL import Image, ImageDraw, ImageFilter, ImageFont

U, K = sys.argv[1], sys.argv[2]
C = json.load(open(os.path.join(U, 'ilan.json'), encoding='utf-8'))
FONT, FONTB = 'C:/Windows/Fonts/georgia.ttf', 'C:/Windows/Fonts/georgiab.ttf'


def zemin(ust, alt):
    im = Image.new('RGB', (1200, 1200)); d = ImageDraw.Draw(im)
    for y in range(1200):
        t = y / 1199; d.line([(0, y), (1200, y)], fill=tuple(int(ust[i] * (1 - t) + alt[i] * t) for i in range(3)))
    return im


def kes(k, pay):
    k = k.convert('RGBA')
    if pay:
        k = k.crop((pay, pay, k.width - pay, k.height - pay))
        m = Image.new('L', k.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, k.width - 1, k.height - 1), 17, fill=255); k.putalpha(m)
    return k


def koy(im, k, aci, cx, cy, h):
    k = k.resize((int(k.width * h / k.height), h), Image.LANCZOS)
    g = Image.new('RGBA', (k.width + 80, k.height + 80), (0, 0, 0, 0)); g.paste((0, 0, 0, 140), (40, 50, 40 + k.width, 50 + k.height))
    g = g.filter(ImageFilter.GaussianBlur(18)).rotate(aci, expand=True, resample=Image.BICUBIC)
    r = k.rotate(aci, expand=True, resample=Image.BICUBIC)
    im.paste(g, (cx - g.width // 2, cy - g.height // 2 + 10), g); im.paste(r, (cx - r.width // 2, cy - r.height // 2), r)


for i, G in enumerate(C['gorseller']):
    im = zemin(*G['zemin'])
    kart = G['tip'] == 'yelpaze'
    dosya = lambda n: os.path.join(K, f"{G['ek']}_{'kart' if kart else 'sayfa'}_{n}.png")
    yer = [(-13, 255, 500), (0, 600, 455), (13, 945, 500)] if len(G['parca']) == 3 else [(-6, 420, 470), (6, 780, 470)] if len(G['parca']) == 2 else [(0, 600, 455)]
    h = G.get('h', 640 if kart else 660)
    sira = list(zip(yer, G['parca']))
    if len(sira) == 3: sira = [sira[0], sira[2], sira[1]]
    for (aci, cx, cy), n in sira:
        koy(im, kes(Image.open(dosya(n)), G.get('pay', 28) if kart else 0), aci, cx, cy, h)
    d = ImageDraw.Draw(im)
    for y, t, f, c in [(888, C['baslik'], ImageFont.truetype(FONTB, G.get('bb', 56)), tuple(G['renk'])),
                       (968, G.get('alt', C['alt']), ImageFont.truetype(FONT, 33), tuple(G['renk2'])),
                       (1024, C['satir'], ImageFont.truetype(FONT, 26), tuple(G['renk2']))]:
        w = d.textlength(t, font=f); d.text(((1200 - w) / 2, y), t, font=f, fill=c)
    im.save(os.path.join(K, f'ilan_{i + 1}.jpg'), quality=92)
print('tamam', len(C['gorseller']))
