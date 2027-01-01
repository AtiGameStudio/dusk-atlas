"""python nurgecesi/mahalle/kapak.py <kare.png> <çıktı.jpg> "SATIR1" "SATIR2" "alt yazı" """
import sys; from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
k, c, *S = sys.argv[1:]; g = ImageEnhance.Brightness(Image.open(k).convert('RGB').resize((1280, 720), Image.LANCZOS)).enhance(1.25); g = ImageEnhance.Color(g).enhance(1.12)
m = Image.new('L', (1280, 720)); d = ImageDraw.Draw(m); [d.line([(x, 0), (x, 720)], fill=int(225*max(0, 1-x/820))) for x in range(1280)]; g.paste(Image.new('RGB', g.size, (6, 9, 22)), mask=m); d = ImageDraw.Draw(g); y = 120
for s, b, r in zip(S, (132, 210, 46), ('#ffd48a', '#fff5df', '#dfe7ff')):
    f = ImageFont.truetype('iso/lib/yazi/Corben.ttf', b)
    while f.getlength(s) > 700: b -= 4; f = ImageFont.truetype('iso/lib/yazi/Corben.ttf', b)
    d.text((52, y), s, font=f, fill=r, stroke_width=max(4, b//14), stroke_fill='#070b1a'); y += int(b*1.30)+(20 if b > 60 else 0)
g.save(c, quality=93)
