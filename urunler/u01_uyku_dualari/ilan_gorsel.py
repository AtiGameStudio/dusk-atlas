"""Shopier ilan görselleri (1200x1200): kartların yelpaze düzeni + başlık; ikinci görsel açık sürüm.
python urunler/u01_uyku_dualari/ilan_gorsel.py <uret.js çıktı klasörü>"""
import sys, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

K = sys.argv[1]
FONT = 'C:/Windows/Fonts/georgia.ttf'
FONTB = 'C:/Windows/Fonts/georgiab.ttf'


def zemin(ust, alt):
    im = Image.new('RGB', (1200, 1200))
    d = ImageDraw.Draw(im)
    for y in range(1200):
        t = y / 1199
        d.line([(0, y), (1200, y)], fill=tuple(int(ust[i] * (1 - t) + alt[i] * t) for i in range(3)))
    return im


def yelpaze(ek, ad, renk, baslik_renk, alt_renk, kartlar):
    im = zemin(*renk)
    yer = [(-14, 250, 520), (0, 600, 470), (14, 950, 520)]
    for (aci, cx, cy), n in [x for i, x in enumerate(zip(yer, kartlar)) if i != 1] + [list(zip(yer, kartlar))[1]]:
        k = Image.open(os.path.join(K, f'{ek}_kart_{n}.png')).convert('RGBA')
        k = k.crop((28, 28, k.width - 28, k.height - 28))
        m = Image.new('L', k.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, k.width - 1, k.height - 1), 17, fill=255); k.putalpha(m)  # beyaz kesim payını at
        h = 640; k = k.resize((int(k.width * h / k.height), h), Image.LANCZOS)
        golge = Image.new('RGBA', (k.width + 80, k.height + 80), (0, 0, 0, 0))
        golge.paste((0, 0, 0, 150), (40, 50, 40 + k.width, 50 + k.height))
        golge = golge.filter(ImageFilter.GaussianBlur(18)).rotate(aci, expand=True, resample=Image.BICUBIC)
        r = k.rotate(aci, expand=True, resample=Image.BICUBIC)
        im.paste(golge, (cx - golge.width // 2, cy - golge.height // 2 + 10), golge)
        im.paste(r, (cx - r.width // 2, cy - r.height // 2), r)
    d = ImageDraw.Draw(im)
    f1, f2 = ImageFont.truetype(FONTB, 58), ImageFont.truetype(FONT, 34)
    for y, t, f, c in [(905, 'Yatmadan Önce 7 Sünnet Dua', f1, baslik_renk),
                       (985, ad, f2, alt_renk),
                       (1040, 'Arapça · okunuş · anlam · kaynak (Buhârî, Müslim, Ebû Dâvûd)', ImageFont.truetype(FONT, 27), alt_renk)]:
        w = d.textlength(t, font=f); d.text(((1200 - w) / 2, y), t, font=f, fill=c)
    im.save(os.path.join(K, f'ilan_{ek}.jpg'), quality=92)


yelpaze('Gece', 'Yazdırılabilir kart seti · PDF · A4 (10 kart)', ((26, 34, 72), (8, 11, 28)), (246, 234, 208), (232, 200, 121), [3, 1, 4])
yelpaze('Murekkep_Dostu', 'Mürekkep dostu açık sürüm de dahil', ((244, 236, 218), (222, 208, 178)), (28, 36, 71), (138, 100, 32), [5, 1, 9])
print('tamam')
