"""Noor at Night (EN kardes kanal) marka: logo 800x800 + banner 2560x1440. Piksel stil: dusuk cozunurlukte cizilir, neighbor ile buyutulur."""
import math, random
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).parent
BOLD = "C:/Windows/Fonts/arialbd.ttf"
REG = "C:/Windows/Fonts/arial.ttf"

TOP = np.array([3, 12, 22])
MID = np.array([10, 40, 60])
LOW = np.array([30, 78, 96])
WARM = (255, 214, 140)
WARM2 = (255, 150, 70)
SIL = (8, 10, 22)
SIL2 = (14, 18, 38)

BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 - 0.5


def sky(w, h, hor=0.85):
    y = np.linspace(0, 1, h)[:, None]
    a = np.clip(y / hor, 0, 1)[..., None]
    col = np.where(a < 0.55, TOP + (MID - TOP) * (a / 0.55), MID + (LOW - MID) * ((a - 0.55) / 0.45))
    col = np.broadcast_to(col, (h, w, 3)).astype(float)
    d = np.tile(BAYER, (h // 4 + 1, w // 4 + 1))[:h, :w, None]
    col = np.floor(col / 6 + d + 0.5) * 6  # dither + palet
    return Image.fromarray(np.clip(col, 0, 255).astype(np.uint8))


def stars(img, n, max_y, seed=3):
    px = img.load()
    r = random.Random(seed)
    for _ in range(n):
        x, y = r.randrange(img.width), int((r.random() ** 1.5) * max_y)
        b = r.choice([120, 160, 200, 255])
        px[x, y] = (b, b, min(255, b + 20))
        if b == 255 and r.random() < 0.3:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                if 0 <= x + dx < img.width and 0 <= y + dy < img.height:
                    px[x + dx, y + dy] = (110, 120, 170)


def glow(img, cx, cy, r, col, k=0.5):
    w, h = img.size
    a = np.asarray(img).astype(float)
    yy, xx = np.mgrid[0:h, 0:w]
    g = np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * r * r))[..., None] * k
    g = g + np.tile(BAYER, (h // 4 + 1, w // 4 + 1))[:h, :w, None] * 0.06
    a = a + (np.array(col) - a) * np.clip(g, 0, 1)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def crescent(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(250, 236, 200))
    o = r * 0.45
    d.ellipse([cx - r + o, cy - r - o * 0.35, cx + r + o, cy + r - o * 0.35], fill=None)


def moon(img, cx, cy, r, bg_sample):
    d = ImageDraw.Draw(img)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(250, 236, 200))
    o = r * 0.5
    # hilal: arkasi gok rengi ile oyulur
    m = Image.new("L", img.size, 0)
    ImageDraw.Draw(m).ellipse([cx - r + o, cy - r - o * 0.4, cx + r + o, cy + r - o * 0.4], fill=255)
    img.paste(bg_sample, (0, 0), m)


def mosque(d, cx, base, s, lit=True):
    """cx merkez, base zemin y, s olcek (piksel). Kubbe + iki minare + kemerli pencereler."""
    W = int(46 * s)
    H = int(16 * s)
    body = [cx - W // 2, base - H, cx + W // 2, base]
    d.rectangle(body, fill=SIL)
    # yan kucuk kubbeler
    for sx in (-1, 1):
        kx = cx + sx * int(15 * s)
        kr = int(6 * s)
        d.rectangle([kx - kr, base - H - int(3 * s), kx + kr, base - H], fill=SIL)
        d.pieslice([kx - kr, base - H - int(3 * s) - kr, kx + kr, base - H - int(3 * s) + kr], 180, 360, fill=SIL)
    # ana kubbe
    R = int(13 * s)
    dy = base - H - int(5 * s)
    d.rectangle([cx - R, dy, cx + R, base - H], fill=SIL)
    d.pieslice([cx - R, dy - R, cx + R, dy + R], 180, 360, fill=SIL)
    d.rectangle([cx, dy - R - int(5 * s), cx + max(1, int(s * 0.6)) - 1, dy - R], fill=SIL)
    # alem
    d.ellipse([cx - int(1.5 * s), dy - R - int(8 * s), cx + int(1.5 * s), dy - R - int(5 * s)], fill=(200, 170, 110))
    # minareler
    for sx in (-1, 1):
        mx = cx + sx * int(30 * s)
        mw = max(2, int(2.4 * s))
        top = base - int(52 * s)
        d.rectangle([mx - mw, top, mx + mw, base], fill=SIL)
        d.rectangle([mx - mw - max(1, int(s)), top + int(12 * s), mx + mw + max(1, int(s)), top + int(13.5 * s)], fill=SIL)
        d.rectangle([mx - mw - max(1, int(s)), top + int(26 * s), mx + mw + max(1, int(s)), top + int(27.5 * s)], fill=SIL)
        d.polygon([(mx - mw, top), (mx + mw, top), (mx, top - int(12 * s))], fill=SIL)
        if lit:
            d.rectangle([mx - mw + 1, top + int(10.5 * s), mx + mw - 1, top + int(11.5 * s)], fill=WARM2)
            d.rectangle([mx - mw + 1, top + int(24.5 * s), mx + mw - 1, top + int(25.5 * s)], fill=WARM2)
    # kemerli pencereler
    if lit:
        n = 5
        for i in range(n):
            wx = cx - W // 2 + int((i + 0.5) * W / n)
            ww = max(1, int(1.8 * s))
            wy0, wy1 = base - int(11 * s), base - int(4 * s)
            d.rectangle([wx - ww, wy0, wx + ww, wy1], fill=WARM)
            d.pieslice([wx - ww, wy0 - ww, wx + ww, wy0 + ww], 180, 360, fill=WARM)
        # kapi
        dw = int(3.5 * s)
        d.rectangle([cx - dw, base - int(9 * s), cx + dw, base], fill=WARM2)
        d.pieslice([cx - dw, base - int(9 * s) - dw, cx + dw, base - int(9 * s) + dw], 180, 360, fill=WARM2)


def hills(d, w, h, base, amp, col, seed):
    r = random.Random(seed)
    ph = [r.uniform(0, 6.28) for _ in range(3)]
    pts = [(x, base - amp * (0.6 * math.sin(x / w * 3 + ph[0]) + 0.4 * math.sin(x / w * 9 + ph[1]))) for x in range(0, w + 2, 2)]
    d.polygon(pts + [(w, h), (0, h)], fill=col)


def pix_text(img, txt, cx, cy, size, font=BOLD, col=(255, 236, 200), shadow=(6, 8, 20)):
    d = ImageDraw.Draw(img)
    d.fontmode = "1"
    f = ImageFont.truetype(font, size)
    b = d.textbbox((0, 0), txt, font=f)
    x, y = cx - (b[2] - b[0]) // 2 - b[0], cy - (b[3] - b[1]) // 2 - b[1]
    d.text((x + 1, y + 1), txt, font=f, fill=shadow)
    d.text((x, y), txt, font=f, fill=col)


def scene(w, h, base, s, moon_xy, moon_r, n_stars, seed, mx=None):
    mx = w // 2 if mx is None else mx
    img = sky(w, h)
    stars(img, n_stars, int(base * 0.8), seed)
    bg = img.copy()
    img = glow(img, *moon_xy, moon_r * 3, (120, 130, 190), 0.35)
    bg = img.copy()
    moon(img, *moon_xy, moon_r, bg)
    img = glow(img, mx, base - 8 * s, 30 * s, WARM2, 0.28)
    d = ImageDraw.Draw(img)
    hills(d, w, h, base + 2, 6 * s / 2, SIL2, seed + 1)
    mosque(d, mx, base + 1, s)
    return reflect(img, base + 2)


def reflect(img, y0):
    a = np.asarray(img).astype(float)
    h = a.shape[0]
    out = a.copy()
    for y in range(y0, h):
        k = y - y0
        src = y0 - 1 - k
        if src < 0:
            out[y] = SIL
            continue
        sh = int(round(1.2 * math.sin(k * 0.55) * (1 + k / 60)))
        row = np.roll(a[src], sh, axis=0)
        fade = 0.55 * math.exp(-k / (h - y0) * 1.5)
        out[y] = np.array(SIL) + (row - np.array(SIL)) * fade
        if k % 3 == 2:
            out[y] = out[y] * 0.8 + np.array(SIL) * 0.2
    out[y0 - 1] = SIL
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def logo():
    w = h = 200
    img = scene(w, h, base=138, s=1.7, moon_xy=(150, 40), moon_r=12, n_stars=80, seed=11)
    # kucuk resimde okunsun: alt bolumde yansima isigi
    img.resize((800, 800), Image.NEAREST).save(OUT / "logo_800.png")


def banner():
    w, h = 640, 360
    img = scene(w, h, base=232, s=1.6, moon_xy=(160, 150), moon_r=9, n_stars=260, seed=21, mx=560)
    # guvenli alan (tum cihazlar): merkez 386x106 -> x 127..513, y 127..233
    pix_text(img, "NOOR AT NIGHT", 320, 172, 30)
    pix_text(img, "Bedtime stories · Duas · Quiet nights", 320, 198, 11, font=REG, col=(200, 205, 235))
    img.resize((2560, 1440), Image.NEAREST).save(OUT / "banner_2560x1440.png")


if __name__ == "__main__":
    logo()
    banner()
    print("ok")
