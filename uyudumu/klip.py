"""Gerçek görüntü kitaplığı (Mixkit). Yalnız 'Stock Video Free License' alınır; 'Restricted' YouTube'da YASAK, atlanır.
python uyudumu/klip.py tara <etiket>...   → katalog uyudumu/klip.json (ad, süre, lisans, adres) + küçük resim
python uyudumu/klip.py tablo <n>          → serbest kliplerin numaralı önizleme tablosu cikti/klip/tablo_<n>.jpg
python uyudumu/klip.py al <no>...         → cikti/klip/<no>.mp4"""
import sys, os, re, json, time, urllib.request
from PIL import Image, ImageDraw
sys.stdout.reconfigure(encoding='utf-8'); K = os.path.dirname(os.path.abspath(__file__)); C = K + '/cikti/klip'; os.makedirs(C, exist_ok=True); D = K + '/klip.json'
V = json.load(open(D, encoding='utf-8')) if os.path.exists(D) else {}
def al(u, ham=False):
    b = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/130'}), timeout=60).read(); return b if ham else b.decode('utf-8', 'replace')
k = sys.argv[1]; yaz = lambda: json.dump(V, open(D, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if k == 'tara':  # etiket sayfaları: site hızlı istekte 429 veriyor, 3 sn arayla
    for e in sys.argv[2:]:
        try: h = open(e, encoding='utf-8').read() if e.endswith('.html') else al(f'https://mixkit.co/free-stock-video/{e}/')
        except Exception as x: print(e, x); time.sleep(20); continue
        n = 0
        for no, q in re.findall(r'item-id-value="(\d+)"(.*?)</a>', h, re.S):
            a = re.search(r'overlay-video-description">\s*(.*?)\s*</span>', q, re.S); u = re.search(r'href="(/free-stock-video/[^"]+)"', q)
            if u and no not in V: V[no] = {'yol': u[1], 'tarif': a[1] if a else ''}; n += 1
        print(e, '+', n); yaz(); time.sleep(0 if e.endswith('.html') else 5)
elif k == 'tablo':
    S = list(V.items()); n = int(sys.argv[2]); S = S[n * 42:(n + 1) * 42]; T = Image.new('RGB', (7 * 270, 6 * 170)); d = ImageDraw.Draw(T)
    for i, (a, v) in enumerate(S):
        f = f'{C}/k_{a}.jpg'; x, y = i % 7 * 270, i // 7 * 170
        try:
            if not os.path.exists(f): open(f, 'wb').write(al(f'https://assets.mixkit.co/videos/{a}/{a}-thumb-360-0.jpg', True))
            T.paste(Image.open(f).convert('RGB').resize((268, 151)), (x, y))
        except Exception as x_: print(a, x_)
        d.text((x + 4, y + 154), f"{a} {v['yol'].split('/')[2][:34]}", fill='#fff')
    T.save(f'{C}/tablo_{n}.jpg', quality=85); print(len(S), 'toplam', len(V))
elif k == 'al':  # lisansı klip sayfasından okur, serbest değilse indirmez
    for a in sys.argv[2:]:
        v = V[a]; f = f'{C}/{a}.mp4'
        if 'lisans' not in v:
            h = al('https://mixkit.co' + v['yol']); L = re.findall(r'"copyrightNotice":"([^"]+)"', h); M = re.findall(r'https://assets\.mixkit\.co/videos/' + a + r'/' + a + r'-(\d+)\.mp4', h); v['lisans'] = L[0] if L else '?'; v['boy'] = max(map(int, M)) if M else None; yaz(); time.sleep(3)
        if 'Free' not in v['lisans'] or 'Restricted' in v['lisans']: print(a, 'YASAK', v['lisans'], v['yol']); continue
        if not os.path.exists(f) or v.get('inen') != 1080:  # sitenin kendi Full HD indirme düğmesi (üyelik istemez)
            m = re.search(r'modal-url-value="([^"]+)"', al(f'https://mixkit.co/free-stock-video/download/{a}/?context=sidebar&type=1080p')); b = al(m[1], True); open(f, 'wb').write(b); v['inen'] = 1080; yaz(); time.sleep(3)
        print(a, v['inen'], os.path.getsize(f) // 1000, 'KB', v['yol'])
elif k == 'kare':  # sahnenin okuyacağı kareler (30/sn, en çok 1080 yükseklik)
    import imageio_ffmpeg, subprocess
    for a in sys.argv[2:]:
        y = f'{K}/../iso/uy/klip/{a}'
        if os.path.exists(y + '/n.json'): continue
        os.makedirs(y, exist_ok=True); subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-v', 'error', '-y', '-i', f'{C}/{a}.mp4', '-t', '20', '-vf', 'fps=30,scale=-2:min(1080\\,ih)', '-start_number', '0', '-q:v', '2', y + '/%d.jpg'], check=True); n = len(os.listdir(y)); json.dump(n, open(y + '/n.json', 'w')); print(a, n, 'kare')
elif k == 'bak':  # 4'er kare: gözle denetim tablosu
    import imageio_ffmpeg, subprocess
    A = sys.argv[3:]; T = Image.new('RGB', (4 * 320, len(A) * 180)); d = ImageDraw.Draw(T)
    for i, a in enumerate(A):
        s = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-hide_banner', '-i', f'{C}/{a}.mp4'], capture_output=True, text=True).stderr; q = re.search(r'Duration: (\d+):(\d+):([\d.]+)', s); sn = int(q[2]) * 60 + float(q[3])
        for j in range(4): b = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), '-v', 'error', '-ss', str(sn * (.04 + .3 * j)), '-i', f'{C}/{a}.mp4', '-frames:v', '1', '-vf', 'scale=320:180', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout; T.paste(Image.frombytes('RGB', (320, 180), b), (j * 320, i * 180))
        d.text((6, i * 180 + 4), f'{a}  {sn:.1f} sn', fill='#ff0', stroke_width=2, stroke_fill='#000')
    T.save(f'{C}/bak_{sys.argv[2]}.jpg', quality=85)
