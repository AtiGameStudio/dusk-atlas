"""Ses denemesi (YALNIZ ücretsiz anahtarlar): aynı metni birkaç sesle okur, ölçer. → cikti/dinle/den_*.ogg"""
import sys, os, numpy as np; K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, K + '/../../iso'); os.chdir(K + '/../..'); os.environ['DIL'] = 'tr'; sys.stdout.reconfigure(encoding='utf-8')
import tilavet as tv
M = "Aynı çizgi filmi yüzüncü kez açtırıyor, değil mi? Sıkılmıyor. Çünkü her seferinde başka bir şey yakalıyor. Bir deneyde çocukların bir kısmına aynı kitabı, bir kısmına farklı kitapları okudular. Aynı kitabı dinleyenler, yeni kelimeleri daha iyi öğrendi."
os.makedirs('uyudumu/cikti/dinle', exist_ok=True)
for a, s in (('Kore', 'Kore'), ('Leda', 'Leda')):
    y = f'uyudumu/cikti/dinle/den_{a}.ogg'
    if not os.path.exists(y): tv._tts_bir(M, s, '', y)
    x = tv.coz(y).mean(1)[::3]; n = 640; F = []; E = []
    for i in range(0, len(x) - n * 2, n):
        q = x[i:i + n * 2]; r = np.sqrt((q ** 2).mean()); E.append(r)
        if r > .02:
            c = np.correlate(q, q, 'full')[len(q) - 1:]; k = 40 + np.argmax(c[40:200])
            if c[k] > .5 * c[0]: F.append(16000 / k)
    F = np.array(F); st = 12 * np.log2(F / np.median(F)); print(f'{a} süre {len(x)/16000:.1f} perde {np.median(F):.0f} Hz oynaklık {np.percentile(st,90)-np.percentile(st,10):.1f} yarım ton, sessiz pay {np.mean(np.array(E)<.008):.2f}', flush=True)
