"""Küçük resim: python uyudumu/kapak.py <ad> <tablo> <cx> <cy> <zoom> "YAZI" [renk] [sol|sag]   -> uyudumu/kanal/k_<ad>.jpg (1280x720)
python uyudumu/kapak.py kanal -> profil ve kanal kapağı"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
G = 'iso/uy/'; C = 'uyudumu/kanal/'; F = lambda b, f='constanb.ttf': ImageFont.truetype('C:/Windows/Fonts/' + f, b)
def kirp(ad, w, h, cx, cy, z):
    im = Image.open(f'{G}{ad}.jpg').convert('RGB'); s = max(w / im.width, h / im.height) * z; a, b = w / s, h / s; x = min(max(cx * im.width - a / 2, 0), im.width - a); y = min(max(cy * im.height - b / 2, 0), im.height - b); return im.crop((int(x), int(y), int(x + a), int(y + b))).resize((w, h), Image.LANCZOS)
if sys.argv[1] == 'kanal':
    kirp('berceuse', 800, 800, .475, .235, 2.0).save(C + 'profil.png')
    B = Image.new('RGB', (2560, 1440), '#0d3b2c'); im = Image.open(G + 'berceuse.jpg').convert('RGB'); d = ImageDraw.Draw(B)
    k = im.crop((int(im.width * .03), int(im.height * .03), int(im.width * .97), int(im.height * .52))); s = 1440 / k.height; 
    t = im.crop((int(im.width * .03), int(im.height * .03), int(im.width * .35), int(im.height * .36))); s = 1440 / t.height; t = t.resize((int(t.width * s), 1440), Image.LANCZOS)
    for x in range(0, 2560, t.width): B.paste(t if (x // t.width) % 2 == 0 else t.transpose(Image.FLIP_LEFT_RIGHT), (x, 0))
    B = ImageEnhance.Brightness(B.filter(ImageFilter.GaussianBlur(2))).enhance(.34); f = kirp('berceuse', 420, 420, .475, .22, 1.9); m = Image.new('L', (420, 420), 0); ImageDraw.Draw(m).ellipse((0, 0, 419, 419), fill=255); B.paste(f, (560, 510), m); d = ImageDraw.Draw(B)
    d.text((1030, 545), 'Uyudu mu?', font=F(190), fill='#fff4df'); d.text((1038, 775), 'Hamilelikten okul öncesine, kaynağıyla.', font=F(50, 'bahnschrift.ttf'), fill='#f2a03d'); d.text((1038, 845), 'Her hafta yeni uzun video', font=F(42, 'bahnschrift.ttf'), fill='#fff4df'); B.save(C + 'kapak.jpg', quality=92)
else:
    ad, g, cx, cy, z, yazi = sys.argv[1:7]; renk = sys.argv[7] if len(sys.argv) > 7 else '#ffd23f'; yon = sys.argv[8] if len(sys.argv) > 8 else 'sol'
    B = ImageEnhance.Color(ImageEnhance.Contrast(kirp(g, 1280, 720, float(cx), float(cy), float(z))).enhance(1.1)).enhance(1.15); q = Image.new('L', (1280, 1)); [q.putpixel((x, 0), int(225 * max(0, 1 - (x if yon == 'sol' else 1279 - x) / 800) ** .8)) for x in range(1280)]; B.paste(Image.new('RGB', B.size, '#07130f'), (0, 0), q.resize((1280, 720))); d = ImageDraw.Draw(B); L = yazi.split('|'); b = 170
    while max(d.textlength(l, font=F(b)) for l in L) > 700 or b * 1.08 * len(L) > 600: b -= 4
    y = (720 - b * 1.08 * len(L)) / 2 - b * .08
    for i, l in enumerate(L): x = 56 if yon == 'sol' else 1224 - d.textlength(l, font=F(b)); d.text((x, y + i * b * 1.08), l, font=F(b), fill=renk if i == len(L) - 1 else '#fff8ea', stroke_width=5, stroke_fill='#07130f')
    B.save(f'{C}k_{ad}.jpg', quality=92)
