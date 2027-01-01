"""Örnek videoların küçük kareleri (yalnız bakmak için): python kare_bak.py cikti.jpg id id ..."""
import sys, io, urllib.request as U, concurrent.futures as C
from PIL import Image, ImageDraw
I = sys.argv[2:]; W, H = 190, 338; T = Image.new('RGB', (W * 4 * 2, (H + 14) * ((len(I) + 1) // 2)))
def g(a):
    for u in a[1]:
        try: return a[0], Image.open(io.BytesIO(U.urlopen('https://i.ytimg.com/vi/' + u, timeout=15).read())).convert('RGB')
        except Exception: pass
    return a[0], None
L = [((n, j), [f'{i}/{x}.jpg' for x in (('oardefault', 'hqdefault') if j == 0 else (f'oar{j}', f'hq{j}'))]) for n, i in enumerate(I) for j in range(4)]; D = ImageDraw.Draw(T)
for (n, j), m in C.ThreadPoolExecutor(12).map(g, L):
    if m:
        if m.width > m.height: k = m.height * 9 // 16; m = m.crop(((m.width - k) // 2, 0, (m.width + k) // 2, m.height))
        T.paste(m.resize((W - 3, H)), ((n % 2 * 4 + j) * W, n // 2 * (H + 14)))
    D.text((n % 2 * 4 * W, n // 2 * (H + 14) + H), I[n])
T.save(sys.argv[1], quality=82)
