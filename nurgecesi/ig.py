"""Nur Gecesi Instagram kuyruğu (bulut yayıncı: nurgecesi/yayinci, cron 5 dk).

python nurgecesi/ig.py ekle --tur reels --dosya x.mp4 [--kapak k.jpg] --zaman "2026-12-24 20:00" --baslik "Kısa ad" (--metin "..." | --metin-dosya f.txt)
python nurgecesi/ig.py ekle --tur kaydirmali --dosya 1.jpg 2.jpg 3.jpg --zaman ... --baslik ... --metin ...
python nurgecesi/ig.py ekle --tur gorsel|hikaye --dosya x.jpg|x.mp4 --zaman ... --baslik ...
python nurgecesi/ig.py liste | sil <id> | tasi <id> "YYYY-MM-DD HH:MM" | istat | log
Saat Türkiye saatidir. Dosyalar ≤25 MB (KV sınırı). Yayından sonra dosyalar buluttan silinir.
"""
import argparse, json, os, secrets, sys, time, urllib.request, urllib.parse
from datetime import datetime, timezone, timedelta

A = 'a5d202dfc145ffdd3a0aa67cb45135d4'
NS = '4af95b043f764e7f8fe8b7e7fb68c81c'  # para-ofisi-kayit
def _tok():
    # iş PC'si: token_ofis.txt; ev PC'si: wrangler OAuth girişi (süresi dolduysa wrangler whoami yeniler)
    for y in ('../../../OYUN/GoJump/imza/cloudflare/token_ofis.txt', '../../GoJump/imza/cloudflare/token_ofis.txt'):
        f = os.path.join(os.path.dirname(__file__), y)
        if os.path.exists(f): return open(f).read().strip()
    import re, subprocess, time
    cfg = os.path.join(os.environ.get('APPDATA', ''), 'xdg.config/.wrangler/config/default.toml')
    def oku():
        t = open(cfg, encoding='utf-8').read()
        return re.search(r'oauth_token = "([^"]+)"', t).group(1), re.search(r'expiration_time = "([^"]+)"', t).group(1)
    tok, son = oku()
    if datetime.fromisoformat(son.replace('Z', '+00:00')) < datetime.now(timezone.utc) + timedelta(minutes=5):
        subprocess.run('npx -y wrangler@4 whoami', shell=True, capture_output=True, env={k: v for k, v in os.environ.items() if k != 'CLOUDFLARE_API_TOKEN'})
        tok, son = oku()
    return tok
TOK = _tok()
U = f'https://api.cloudflare.com/client/v4/accounts/{A}/storage/kv/namespaces/{NS}'
TR = timezone(timedelta(hours=3))
TIP = {'.mp4': 'video/mp4', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.png': 'image/png'}


def istek(yol, veri=None, yontem='GET', tip=None):
    r = urllib.request.Request(U + yol, data=veri, method=yontem, headers={'Authorization': 'Bearer ' + TOK, **({'Content-Type': tip} if tip else {})})
    with urllib.request.urlopen(r, timeout=300) as y:
        return y.read()


def al(anahtar, vars_=None):
    try: return json.loads(istek('/values/' + urllib.parse.quote(anahtar, safe='')))
    except urllib.error.HTTPError as e:
        if e.code == 404: return vars_
        raise


def koy(anahtar, deger):
    istek('/values/' + urllib.parse.quote(anahtar, safe=''), json.dumps(deger, ensure_ascii=False).encode(), 'PUT', 'application/json')


def dosya_koy(ad, yol, k):
    ham = open(yol, 'rb').read()
    if len(ham) > 25 * 1024 * 1024: sys.exit(f'{yol}: 25 MB sınırı aşıldı ({len(ham) / 1e6:.1f} MB)')
    sinir = '----ng' + secrets.token_hex(8)
    meta = json.dumps({'k': k, 'tip': TIP.get(os.path.splitext(yol)[1].lower(), 'application/octet-stream')})
    govde = (f'--{sinir}\r\nContent-Disposition: form-data; name="metadata"\r\n\r\n{meta}\r\n'
             f'--{sinir}\r\nContent-Disposition: form-data; name="value"; filename="x"\r\nContent-Type: application/octet-stream\r\n\r\n').encode() + ham + f'\r\n--{sinir}--\r\n'.encode()
    istek('/values/' + urllib.parse.quote('m:' + ad, safe=''), govde, 'PUT', 'multipart/form-data; boundary=' + sinir)
    print(f'  yüklendi {ad} ({len(ham) / 1e6:.1f} MB)')


def ekle(a):
    zaman = datetime.strptime(a.zaman, '%Y-%m-%d %H:%M').replace(tzinfo=TR)
    metin = open(a.metin_dosya, encoding='utf-8').read().strip() if a.metin_dosya else (a.metin or '')
    if len(metin) > 2200: sys.exit('Açıklama 2200 karakteri aşıyor')
    gid = zaman.strftime('%m%d%H%M') + '-' + secrets.token_hex(2)
    k = secrets.token_urlsafe(12)
    adlar = []
    for i, d in enumerate(a.dosya):
        ad = f'{gid}-{i}{os.path.splitext(d)[1].lower()}'; dosya_koy(ad, d, k); adlar.append(ad)
    kapak = None
    if a.kapak:
        kapak = f'{gid}-kapak{os.path.splitext(a.kapak)[1].lower()}'; dosya_koy(kapak, a.kapak, k)
    s = al('ng:sira', [])
    s.append({'id': gid, 'tur': a.tur, 'zaman': zaman.isoformat(), 'baslik': a.baslik, 'metin': metin, 'dosyalar': adlar, 'kapak': kapak, 'k': k, **({'kanal': a.kanal} if a.kanal else {}), **({'hesap': a.hesap} if a.hesap != 'ng' else {}), **({'fb': {'kapali': True}} if a.hesap == 'ng' and not a.kanal and not a.fb else {}), 'durum': 'bekliyor', 'eklendi': int(time.time() * 1000)})
    s.sort(key=lambda g: g['zaman'])
    koy('ng:sira', s)
    print(f'Kuyruğa eklendi: {gid} {a.tur} {a.zaman} "{a.baslik}"')


def liste(_):
    for g in al('ng:sira', []):
        print(f"{g['id']:18} {g.get('hesap', 'ng'):3} {g['zaman'][:16]} {g['tur']:10} {g['durum']:10} {g['baslik']}" + (f"  !! {g.get('hata')}" if g.get('hata') else '') + (f"  {g.get('link')}" if g.get('link') else ''))


def tasi(a):
    s = al('ng:sira', []); g = next((x for x in s if x['id'] == a.id), None)
    if not g: sys.exit('yok')
    g['zaman'] = datetime.strptime(a.zaman, '%Y-%m-%d %H:%M').replace(tzinfo=TR).isoformat()
    s.sort(key=lambda x: x['zaman']); koy('ng:sira', s); print('taşındı', a.id, a.zaman)


def sil(a):
    s = al('ng:sira', []); g = next((x for x in s if x['id'] == a.id), None)
    if not g: sys.exit('yok')
    for d in [*g['dosyalar'], g.get('kapak')]:
        if d:
            try: istek('/values/' + urllib.parse.quote('m:' + d, safe=''), yontem='DELETE')
            except Exception: pass
    koy('ng:sira', [x for x in s if x['id'] != a.id]); print('silindi', a.id)


if __name__ == '__main__':
    p = argparse.ArgumentParser(); alt = p.add_subparsers(dest='k', required=True)
    e = alt.add_parser('ekle'); e.add_argument('--tur', required=True, choices=['reels', 'gorsel', 'kaydirmali', 'hikaye'])
    e.add_argument('--dosya', nargs='+', required=True); e.add_argument('--kapak'); e.add_argument('--zaman', required=True)
    e.add_argument('--baslik', required=True); e.add_argument('--kanal', choices=['fb'], help='fb = sadece Facebook sayfası'); e.add_argument('--hesap', choices=['ng', 'ati', 'as'], default='ng', help='ati = @atigamestudio (Asecko Studio), as = @anneyim.soruyorum'); e.add_argument('--fb', action='store_true', help='Facebook sayfasına da kopyala (30 Ara 2026: varsayılan KAPALI)'); e.add_argument('--metin'); e.add_argument('--metin-dosya')
    t = alt.add_parser('tasi'); t.add_argument('id'); t.add_argument('zaman')
    alt.add_parser('liste'); s = alt.add_parser('sil'); s.add_argument('id'); alt.add_parser('istat'); alt.add_parser('log')
    a = p.parse_args()
    if a.k == 'ekle': ekle(a)
    elif a.k == 'liste': liste(a)
    elif a.k == 'sil': sil(a)
    elif a.k == 'tasi': tasi(a)
    elif a.k == 'istat': print(json.dumps(al('ng:istat'), ensure_ascii=False, indent=1)[:3000])
    elif a.k == 'log': print(json.dumps(al('ng:log', []), ensure_ascii=False, indent=1))
