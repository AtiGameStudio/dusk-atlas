"""Iso videosu için YouTube küçük resmi (1280x720) + başlık/açıklama metni.
Kullanım: python iso/kapak.py <video.json> <kare.png> <çıktı.jpg> <çıktı.txt>
Kare 640x360 piksel görüntüdür; 2x neighbor büyütülür, üstüne yazı (engine/render.py ile aynı stil)."""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "engine"))
from render import _font, write_meta

p = json.load(open(sys.argv[1], encoding="utf-8"))
th = p.get("thumb", {})
img = Image.open(sys.argv[2]).convert("RGB").resize((1280, 720), Image.NEAREST)
img = ImageEnhance.Brightness(img).enhance(th.get("brightness", 1.2))
img = ImageEnhance.Contrast(img).enhance(1.1)
img = ImageEnhance.Color(img).enhance(1.25).convert("RGBA")
lines = th.get("lines", [])
if lines:
    band = Image.new("L", img.size, 0); d0 = ImageDraw.Draw(band)
    top = th.get("y", 60); h = sum(int(l.get("size", 60) * 1.25) for l in lines) + 40
    d0.rectangle([0, top - 30, 1280, top + h], fill=int(255 * th.get("band", 0.5)))
    band = band.filter(ImageFilter.GaussianBlur(40))
    img = Image.composite(Image.new("RGBA", img.size, (5, 8, 20, 255)), img, band)
    d = ImageDraw.Draw(img); y = top
    for l in lines:
        f = _font(l.get("bold", False), l.get("size", 60)); txt = l["text"]; sp = l.get("spacing", 0)
        ws = [d.textlength(c, font=f) for c in txt]; x = (1280 - sum(ws) - sp * (len(txt) - 1)) / 2
        col = tuple(l.get("color", [255, 248, 236]))
        for c, cw in zip(txt, ws):
            d.text((x + 3, y + 4), c, font=f, fill=(0, 0, 0, 160)); d.text((x, y), c, font=f, fill=col); x += cw + sp
        y += int(l.get("size", 60) * 1.25)
if th.get("badge"):
    d = ImageDraw.Draw(img); f = _font(True, 40); w = d.textlength(th["badge"], font=f); x1, y1 = 1280 - 36, 720 - 36
    d.rounded_rectangle([x1 - w - 36, y1 - 64, x1, y1], radius=12, fill=(10, 12, 24, 220))
    d.text((x1 - w - 18, y1 - 58), th["badge"], font=f, fill=(255, 214, 150))
img.convert("RGB").save(sys.argv[3], quality=92)
write_meta(p, sys.argv[4])
print("kapak:", sys.argv[3], sys.argv[4])
