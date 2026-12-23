"""Kanal ayarları (API): banner, açıklama, anahtar kelimeler, ülke, dil.
python nurgecesi/yt_kanal.py --kanal en --banner nurgecesi/brand_en/banner_2560x1440.png --aciklama-dosya x.txt --kelimeler "a, b" [--ulke US] [--dil en]
(Profil resmi API ile değişmez: Studio > Özelleştirme.)"""
import json, os, sys, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
import ig


def arg(a, v=None): return sys.argv[sys.argv.index(a) + 1] if a in sys.argv else v


k = arg('--kanal', 'ng')
o = ig.al('yt:oauth' if k == 'ng' else 'yt:oauth:' + k)
tok = json.load(urllib.request.urlopen('https://oauth2.googleapis.com/token', urllib.parse.urlencode({'client_id': o['client_id'],
    'client_secret': o['client_secret'], 'refresh_token': o['refresh_token'], 'grant_type': 'refresh_token'}).encode(), timeout=60))['access_token']
H = {'Authorization': 'Bearer ' + tok}


def api(yol, veri=None, yontem=None, tip='application/json'):
    r = urllib.request.Request('https://www.googleapis.com/' + yol, veri, dict(H, **({'Content-Type': tip} if veri else {})), method=yontem)
    return json.load(urllib.request.urlopen(r, timeout=120))


ch = api('youtube/v3/channels?part=brandingSettings,snippet&mine=true')['items'][0]
b = ch['brandingSettings']; b.setdefault('channel', {}); b.setdefault('image', {})
if arg('--banner'):
    url = api('upload/youtube/v3/channelBanners/insert', open(arg('--banner'), 'rb').read(), 'POST', 'image/png')['url']
    b['image'] = {'bannerExternalUrl': url}
if arg('--aciklama-dosya'): b['channel']['description'] = open(arg('--aciklama-dosya'), encoding='utf-8').read().strip()
if arg('--kelimeler'): b['channel']['keywords'] = ' '.join(f'"{x.strip()}"' if ' ' in x.strip() else x.strip() for x in arg('--kelimeler').split(','))
if arg('--ulke'): b['channel']['country'] = arg('--ulke')
if arg('--dil'): b['channel']['defaultLanguage'] = arg('--dil')
govde = json.dumps({'id': ch['id'], 'brandingSettings': {'channel': b['channel'], **({'image': b['image']} if arg('--banner') else {})}}).encode()
r = api('youtube/v3/channels?part=brandingSettings', govde, 'PUT')
print('tamam:', ch['snippet']['title'], ch['id'])
