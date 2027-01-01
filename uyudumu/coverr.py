"""Gerçek görüntü, ikinci kaynak: Coverr (coverr.co/license: ticari serbest, kişi izinleri alınmış, site indirmesinde atıf şart değil).
Yalnız isAiGenerated=false VE isPremium=false alınır; yapay zekâ klipleri ASLA listeye girmez. Kayıt klip.json içinde, no = "c" + kimlik. Sonra klip.py bak / kare aynen çalışır.
python uyudumu/coverr.py tara <arama>...   |   tablo <n>   |   al <no>..."""
import sys, os, re, json, urllib.request as U, urllib.parse as P, concurrent.futures as F
from PIL import Image, ImageDraw
sys.stdout.reconfigure(encoding='utf-8'); K = os.path.dirname(os.path.abspath(__file__)); C = K + '/cikti/klip'; D = K + '/klip.json'; os.makedirs(C, exist_ok=True); V = json.load(open(D, encoding='utf-8')); KARA = set('qzH4r5Pnrr pnZOuM2SZF EIPIkJkR6j wLRd6Z2veJ DnaK8KJGU0 zYle6hYbe4'.split())  # sitede yapay zekâ işareti yok ama öyle görünen tanıtım klipleri
al = lambda u: U.urlopen(U.Request(u, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/130'}), timeout=50).read()
yaz = lambda: json.dump(V, open(D, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); k = sys.argv[1]
def video(h):  # sayfadaki gömülü JSON'da video nesneleri
    d = json.JSONDecoder()
    for m in re.finditer(r'\{"id":"[\w-]+","createdAt"', h):
        try: o = d.raw_decode(h, m.start())[0]
        except Exception: continue
        if 'isAiGenerated' in o and 'urls' in o: yield o
if k == 'tara':
    def g(q):
        try: return q, al('https://coverr.co/s?q=' + P.quote(q)).decode('utf-8', 'replace')
        except Exception as e: print(q, e); return q, ''
    with F.ThreadPoolExecutor(3) as e:
        for q, h in e.map(g, sys.argv[2:]):
            n = y = 0
            for o in video(h):
                if o['isAiGenerated'] is not False or o.get('isPremium') is not False or o['slug'].startswith('walking-to-the-mountain') or re.sub(r'\W', '', o['id']) in KARA: y += 1; continue
                no = 'c' + re.sub(r'\W', '', o['id'])
                if no not in V: V[no] = {'yol': '/videos/' + o['slug'], 'tarif': o.get('description') or o['title'], 'lisans': 'Coverr Free Stock', 'dik': o.get('isVertical'), 'sn': float(o['duration'] or 0), 'mp4': o['urls']['mp4'], 'kucuk': o['thumbnail'], 'ara': q}; n += 1
            print(q, '+', n, 'elenen', y)
    yaz()
elif k == 'tablo':
    S = [(a, v) for a, v in V.items() if a[0] == 'c']; n = int(sys.argv[2]); S = S[n * 42:(n + 1) * 42]; T = Image.new('RGB', (7 * 270, 6 * 170)); d = ImageDraw.Draw(T)
    def g(a): 
        f = f'{C}/k_{a[0]}.jpg'
        if not os.path.exists(f): open(f, 'wb').write(al(a[1]['kucuk'].split('?')[0] + '?width=360'))
        return f
    with F.ThreadPoolExecutor(6) as e: Y = list(e.map(g, S))
    for i, ((a, v), f) in enumerate(zip(S, Y)):
        m = Image.open(f).convert('RGB'); m.thumbnail((268, 151)); x, y = i % 7 * 270, i // 7 * 170; T.paste(m, (x, y)); d.text((x + 4, y + 154), f"{a} {v['sn']:.0f}s {v['yol'][8:36]}", fill='#fff')
    T.save(f'{C}/ctablo_{n}.jpg', quality=85); print(len(S), 'toplam', sum(a[0] == 'c' for a in V))
elif k == 'al':
    def g(a):
        f = f'{C}/{a}.mp4'; v = V[a]; assert v['lisans'] == 'Coverr Free Stock'
        if not os.path.exists(f): open(f, 'wb').write(al(v['mp4'] + '?download=true'))
        v['inen'] = 1080; return a, os.path.getsize(f) // 1000, v['yol']
    with F.ThreadPoolExecutor(3) as e: [print(*q) for q in e.map(g, sys.argv[2:])]
    yaz()
