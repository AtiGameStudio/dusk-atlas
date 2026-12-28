"""python araclar/kare_birlestir.py <klasör> <çıktı.jpg> [sütun]: klasördeki jpg'leri tek tabloda birleştirir"""
import sys, glob
from PIL import Image
L = [Image.open(f) for f in sorted(glob.glob(sys.argv[1] + '/*.jpg'))]; n = int(sys.argv[3]) if len(sys.argv) > 3 else 5; w, h = L[0].size; g = 8
T = Image.new('RGB', (min(n, len(L)) * (w + g), -(-len(L) // n) * (h + g)), 'white')
for i, a in enumerate(L): T.paste(a, (i % n * (w + g) + g // 2, i // n * (h + g) + g // 2))
T.save(sys.argv[2], quality=90)
