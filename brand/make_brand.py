"""Dusk Atlas brand assets: logo (800x800) + banner (2560x1440). Light CPU."""
import math, random
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = Path(__file__).parent
FONTS = Path("C:/Windows/Fonts")
SERIF = str(FONTS / "georgia.ttf")
SANS = str(FONTS / "segoeuil.ttf") if (FONTS / "segoeuil.ttf").exists() else str(FONTS / "arial.ttf")

TOP = np.array([6, 8, 22])        # deep night
MID = np.array([22, 24, 58])      # indigo
LOW = np.array([88, 52, 72])      # dusk mauve
GLOW = np.array([214, 140, 92])   # last light amber


def sky(w, h, horizon=0.78):
    y = np.linspace(0, 1, h)[:, None]
    a = np.clip(y / horizon, 0, 1)
    col = np.where(a[..., None] < 0.6,
                   TOP + (MID - TOP) * (a[..., None] / 0.6),
                   MID + (LOW - MID) * ((a[..., None] - 0.6) / 0.4))
    glow = np.exp(-((y - horizon) ** 2) / 0.004)[..., None]
    col = col + (GLOW - col) * glow * 0.55
    col = np.broadcast_to(col, (h, w, 3)).copy()
    noise = np.random.default_rng(7).normal(0, 1.2, (h, w, 3))  # anti-banding
    return Image.fromarray(np.clip(col + noise, 0, 255).astype(np.uint8))


def stars(img, n, max_y, seed=3):
    d = ImageDraw.Draw(img)
    r = random.Random(seed)
    w = img.width
    for _ in range(n):
        x, y = r.uniform(0, w), r.uniform(0, max_y) ** 1.0
        y = (y / max_y) ** 1.6 * max_y
        s = r.choice([0.6, 0.8, 1.0, 1.0, 1.4, 2.0])
        b = r.randint(120, 255)
        d.ellipse([x - s, y - s, x + s, y + s], fill=(b, b, min(255, b + 15)))


def moon(img, cx, cy, r):
    m = Image.new("L", img.size, 0)
    d = ImageDraw.Draw(m)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=255)
    d.ellipse([cx - r + r * 0.42, cy - r - r * 0.12, cx + r + r * 0.42, cy + r - r * 0.12], fill=0)
    halo = m.filter(ImageFilter.GaussianBlur(r * 0.6))
    img.paste((255, 214, 170), (0, 0), halo.point(lambda v: v * 0.35))
    img.paste((246, 232, 205), (0, 0), m)


def hills(img, base, amp, color, seed):
    w, h = img.size
    r = random.Random(seed)
    ph = [r.uniform(0, 6.28) for _ in range(3)]
    pts = [(x, base - amp * (0.5 * math.sin(x / w * 3.1 + ph[0]) + 0.3 * math.sin(x / w * 7.3 + ph[1])
                               + 0.2 * math.sin(x / w * 13 + ph[2]))) for x in range(0, w + 8, 8)]
    ImageDraw.Draw(img).polygon(pts + [(w, h), (0, h)], fill=color)


def text_center(d, cx, y, s, font, fill, spacing=0):
    if spacing:
        widths = [d.textlength(c, font=font) for c in s]
        total = sum(widths) + spacing * (len(s) - 1)
        x = cx - total / 2
        for c, wd in zip(s, widths):
            d.text((x, y), c, font=font, fill=fill)
            x += wd + spacing
    else:
        d.text((cx - d.textlength(s, font=font) / 2, y), s, font=font, fill=fill)


def logo():
    S = 800
    img = sky(S, S, horizon=0.80)
    stars(img, 90, S * 0.6)
    moon(img, S * 0.5, S * 0.36, S * 0.17)
    hills(img, S * 0.86, 40, (16, 14, 30), 1)
    hills(img, S * 0.93, 26, (8, 7, 16), 2)
    d = ImageDraw.Draw(img)
    text_center(d, S / 2, S * 0.585, "DUSK ATLAS", ImageFont.truetype(SERIF, 70), (240, 228, 210), spacing=6)
    # circular-safe: YouTube crops logo to a circle
    img.save(OUT / "logo_800.png")


def banner():
    W, H = 2560, 1440
    img = sky(W, H, horizon=0.66)
    stars(img, 900, H * 0.6, seed=11)
    moon(img, W * 0.735, H * 0.385, 52)
    hills(img, H * 0.70, 70, (18, 15, 32), 4)
    hills(img, H * 0.76, 50, (9, 8, 18), 5)
    d = ImageDraw.Draw(img)
    # safe area (all devices): 1546x423 centered
    text_center(d, W / 2, H / 2 - 120, "DUSK ATLAS", ImageFont.truetype(SERIF, 120), (242, 230, 212), spacing=14)
    text_center(d, W / 2, H / 2 + 30, "Sleep  ·  Meditation  ·  Deep Focus", ImageFont.truetype(SANS, 46), (205, 196, 220))
    img.save(OUT / "banner_2560x1440.png")


if __name__ == "__main__":
    logo()
    banner()
    print("ok")
