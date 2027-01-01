"""Seçimli kasabanın kapağı: temiz kare (osl_karar, t=.4) + yazı. python dortvida/kasaba/kapak2.py <kare.png>  -> kapak2.jpg, kapak2_tr.jpg"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
K = os.path.dirname(os.path.abspath(__file__)); F = lambda n: (lambda f: (f.set_variation_by_axes([700]) if hasattr(f, "get_variation_axes") and _eks(f) else None, f)[1])(ImageFont.truetype(f"{K}/../../iso/lib/yazi/Corben.ttf", n))
def _eks(f):
    try: return bool(f.get_variation_axes())
    except OSError: return False
def sig(c, s, gen, n):
    while c.textlength(s, F(n)) > gen: n -= 2
    return F(n)
for ek, ust, a, b in (("", "FOOD FOR 33", "LET IN", "SEND AWAY"), ("_tr", "33 KİŞİLİK YİYECEK", "İÇERİ AL", "GERİ GÖNDER")):
    im = Image.open(sys.argv[1]).convert("RGB").resize((1280, 720), Image.LANCZOS); c = ImageDraw.Draw(im); f = sig(c, ust, 1120, 104); c.text((640, 92), ust, "#fff5dc", f, anchor="mm", stroke_width=11, stroke_fill="#17152b")
    for x, r, s in ((60, "#b04830", a), (660, "#2e6d87", b)): c.rounded_rectangle((x + 7, 567, x + 567, 697), 14, fill="#2a1a10"); c.rounded_rectangle((x, 558, x + 560, 688), 14, fill=r); c.text((x + 280, 624), s, "#fff5dc", sig(c, max(a, b, key=len), 490, 84), anchor="mm")
    im.save(f"{K}/kapak2{ek}.jpg", quality=93)
