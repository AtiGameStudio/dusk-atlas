"""Iso videosu için YouTube küçük resmi (1280x720) + başlık/açıklama metni.
Kullanım: python iso/kapak.py <video.json> <kare.png> <çıktı.jpg> <çıktı.txt>
Kare 640x360 piksel görüntüdür (kaydet.js --kapak: kapağa özel kamera, yaya/araba yok).
Yazı da 640x360'ta keskin (yumuşatmasız) çizilir, sonra her şey 2x neighbor büyütülür:
sahneyle aynı piksel dili. Hafif sıcak parıltı eklenir. Yazı sahnenin karanlık köşesinde, küçük."""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageChops
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "engine"))
from render import _font, write_meta

p = json.load(open(sys.argv[1], encoding="utf-8"))
th = p.get("thumb", {})
img = Image.open(sys.argv[2]).convert("RGB")
if th.get("hazir"):  # sahne kapağı kendisi çizdi (yazı dahil): sadece 1280x720 + metin
    img.resize((1280, 720), Image.LANCZOS).save(sys.argv[3], quality=94)
    write_meta(p, sys.argv[4]); print("kapak:", sys.argv[3]); sys.exit(0)
yazi = Image.new("RGBA", img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(yazi); d.fontmode = "1"
x0, y = th.get("x", 22), th.get("y", 18)
for l in th.get("lines", []):
    f = _font(l.get("bold", False), l.get("size", 24)); sp = l.get("spacing", 0); x = x0
    col = tuple(l.get("color", [255, 233, 196])) + (255,)
    for c in l["text"]:
        d.text((x + 1, y + 1), c, font=f, fill=(8, 10, 20, 230)); d.text((x, y), c, font=f, fill=col)
        x += d.textlength(c, font=f) + sp
    y += int(l.get("size", 24) * 1.25)
if th.get("badge"):
    f = _font(True, 14); w = d.textlength(th["badge"], font=f); W, H = img.size
    d.rectangle([W - w - 26, H - 30, W - 12, H - 10], fill=(10, 12, 24, 215))
    d.text((W - w - 19, H - 29), th["badge"], font=f, fill=(255, 214, 150, 255))
B = (1280, 720)
img = img.resize(B, Image.NEAREST); yazi = yazi.resize(B, Image.NEAREST)
# sıcak parıltı: yazının bulanık kopyası, ekleyerek
parilti = yazi.split()[3].filter(ImageFilter.GaussianBlur(14))
img = ImageChops.add(img, Image.merge("RGB", [parilti.point(lambda v: v * .35), parilti.point(lambda v: v * .22), parilti.point(lambda v: v * .1)]))
img.paste(yazi, (0, 0), yazi)
img.save(sys.argv[3], quality=94)
write_meta(p, sys.argv[4])
print("kapak:", sys.argv[3], sys.argv[4])
