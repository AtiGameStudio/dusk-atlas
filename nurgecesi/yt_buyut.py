"""Kanal büyütme (YouTube API, kanal başına): açıklamalara alt bilgi (abone linki, IG, oynatma listesi),
oynatma listeleri (uzun / Shorts / frekans), yayındaki uzun videolara kanaldan soru yorumu.
Tekrar çalıştırılabilir: alt bilgi işaretiyle, listeler adıyla, yorumlar nurgecesi/yt_buyut_durum.json ile tekrarlanmaz.
python nurgecesi/yt_buyut.py ng|en|da [--kuru] [--kota 7000]
Kota: güncelleme/liste/öğe/yorum 50'şer birim; yükleme kuyruğuna yer bırak."""
import json, os, re, sys, urllib.parse, urllib.request
sys.path.insert(0, os.path.dirname(__file__))
import ig

K = sys.argv[1]
KURU = '--kuru' in sys.argv
KOTA = int(sys.argv[sys.argv.index('--kota') + 1]) if '--kota' in sys.argv else 7000
DURUM = os.path.join(os.path.dirname(__file__), 'yt_buyut_durum.json')
ISARET = '\u2063'  # görünmez işaret: alt bilgi eklendi

AYAR = {
    'ng': dict(listeler={'uzun': ('Uyumadan Önce Dinle · İslami Hikâyeler ve Dualar',
                                  'Uyumadan önce dinlenecek sakin hikâyeler, dualar ve kıssalar. Her gece yeni bir video.'),
                         'kisa': ('Kısa Kıssalar · 1 Dakikada Bir Hikâye',
                                  'Peygamberimizin ve sahabenin hayatından kısa, kaynaklı hikâyeler.')},
               alt='🌙 Uyumadan önce dinlenecek tüm hikâyeler: {uzun}\n🔔 Abone ol, her gece yeni hikâye: {abone}\n📲 Instagram: https://www.instagram.com/nur_gecesi\n🤍 Nur Gecesi’ni destekle · yazdırılabilir dua kartları: https://www.shopier.com/nurgecesi',
               yorum='Bu gece hangi hikâyeyle uyuyorsun? 🌙 Bir sonraki videoda hangi kıssayı ya da duayı dinlemek istersin? Yoruma yaz, en çok istenenle devam edeceğim.'),
    'en': dict(listeler={'uzun': ('Islamic Bedtime Stories · Calm Sleep',
                                  'Calm Islamic stories, duas and Rumi tales to fall asleep to. A new one every week.'),
                         'kisa': ('Short Islamic Stories · One Minute Each',
                                  'Short, sourced stories from the life of the Prophet ﷺ and his companions.')},
               alt='🌙 All bedtime stories: {uzun}\n🔔 Subscribe for a new story every week: {abone}',
               yorum='Which story should we tell next? 🌙 Write it in the comments, the most requested one becomes the next video.'),
    'da': dict(listeler={'uzun': ('Cozy Sleep Ambience · 1 Hour Pixel Worlds',
                                  'One-hour cozy pixel scenes with rain, fire and night sounds for sleep, study and relaxation.'),
                         'frekans': ('Sleep Frequencies · Delta, Alpha & 432 Hz',
                                     'Slow brainwave-inspired soundscapes and singing bowls for deep relaxation and focus.'),
                         'kisa': ('Dusk Atlas Shorts', 'Tiny moments from our cozy night worlds.')},
               alt='🌙 More 1-hour sleep videos: {uzun}\n🎧 Sleep frequencies playlist: {frekans}\n🔔 Subscribe for a new world every week: {abone}',
               yorum='Where should the next cozy world be? 🌙 Train station, lighthouse, snowy cabin… tell us below and we will build the most requested one.'),
}[K]

o = ig.al('yt:oauth' if K == 'ng' else 'yt:oauth:' + K)
if isinstance(o, str): o = json.loads(o)
tok = json.load(urllib.request.urlopen('https://oauth2.googleapis.com/token', urllib.parse.urlencode(
    {'client_id': o['client_id'], 'client_secret': o['client_secret'], 'refresh_token': o['refresh_token'],
     'grant_type': 'refresh_token'}).encode(), timeout=60))['access_token']
harcanan = 0


def api(yol, govde=None, yontem=None, birim=1, **p):
    global harcanan
    if harcanan + birim > KOTA: raise SystemExit(f'kota sınırı ({harcanan}), kalanı yarın: aynı komutu tekrar çalıştır')
    harcanan += birim
    r = urllib.request.Request('https://www.googleapis.com/youtube/v3/' + yol + '?' + urllib.parse.urlencode(p),
                               data=json.dumps(govde).encode() if govde is not None else None, method=yontem,
                               headers={'Authorization': 'Bearer ' + tok, 'Content-Type': 'application/json'})
    try:
        return json.load(urllib.request.urlopen(r, timeout=60))
    except urllib.error.HTTPError as e:
        raise SystemExit(f'{yol}: {e.code} {e.read()[:300]}')


ch = api('channels', part='snippet,contentDetails', mine='true')['items'][0]
kanal_id, adi = ch['id'], ch['snippet'].get('customUrl') or ch['id']
abone = f'https://www.youtube.com/{adi if adi.startswith("@") else "channel/" + kanal_id}?sub_confirmation=1'
print('kanal:', ch['snippet']['title'], adi)

ids, sayfa = [], None
while True:
    p = dict(part='contentDetails', playlistId=ch['contentDetails']['relatedPlaylists']['uploads'], maxResults=50)
    if sayfa: p['pageToken'] = sayfa
    r = api('playlistItems', **p); ids += [i['contentDetails']['videoId'] for i in r['items']]
    if not (sayfa := r.get('nextPageToken')): break
vid = []
for i in range(0, len(ids), 50):
    vid += api('videos', part='snippet,status,contentDetails', id=','.join(ids[i:i + 50]))['items']


def sn(d):
    m = re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', d or '')
    return sum(int(x or 0) * k for x, k in zip(m.groups(), (3600, 60, 1))) if m else 0


def tur(v):
    if sn(v['contentDetails']['duration']) <= 180: return 'kisa'
    if 'frekans' in AYAR['listeler'] and re.search(r'\b(hz|delta|alpha|theta|binaural|bowls?)\b', v['snippet']['title'], re.I):
        return 'frekans'
    return 'uzun'


# oynatma listeleri (adıyla bul, yoksa aç)
mevcut, sayfa = {}, None
while True:
    p = dict(part='snippet', mine='true', maxResults=50)
    if sayfa: p['pageToken'] = sayfa
    r = api('playlists', **p); mevcut.update({x['snippet']['title']: x['id'] for x in r['items']})
    if not (sayfa := r.get('nextPageToken')): break
liste = {}
for t, (ad, ac) in AYAR['listeler'].items():
    if not any(tur(v) == t for v in vid): continue
    if ad in mevcut: liste[t] = mevcut[ad]; continue
    print('liste aç:', ad)
    liste[t] = 'KURU' if KURU else api('playlists', {'snippet': {'title': ad, 'description': ac, 'defaultLanguage': 'en' if K != 'ng' else 'tr'},
                                                     'status': {'privacyStatus': 'public'}}, 'POST', 50, part='snippet,status')['id']
plink = {t: f'https://www.youtube.com/playlist?list={i}' for t, i in liste.items()}
plink.setdefault('frekans', plink.get('uzun', abone)); plink.setdefault('uzun', abone)

for t, pid in liste.items():
    if pid == 'KURU': continue
    ici, sayfa = set(), None
    while True:
        p = dict(part='contentDetails', playlistId=pid, maxResults=50)
        if sayfa: p['pageToken'] = sayfa
        r = api('playlistItems', **p); ici |= {x['contentDetails']['videoId'] for x in r['items']}
        if not (sayfa := r.get('nextPageToken')): break
    for v in sorted((v for v in vid if tur(v) == t and v['id'] not in ici), key=lambda v: v['status'].get('publishAt') or v['snippet']['publishedAt']):
        print(f'  listeye ({t}):', v['snippet']['title'][:60])
        if not KURU:
            api('playlistItems', {'snippet': {'playlistId': pid, 'resourceId': {'kind': 'youtube#video', 'videoId': v['id']}}}, 'POST', 50, part='snippet')

alt = AYAR['alt'].format(uzun=plink['uzun'], frekans=plink['frekans'], abone=abone)
for v in vid:
    s = v['snippet']
    acik = s.get('description', '')
    if ISARET in acik:  # alt bilgi var: aynıysa geç, eskiyse (ör. Shopier satırı yoksa) değiştir
        if alt in acik: continue
        i = acik.rfind('\n\n' + AYAR['alt'].split('{')[0])
        if i < 0: continue
        acik = acik[:i]
    yeni = (acik.rstrip() + '\n\n' + alt + ISARET)[:5000]
    print('  açıklama:', s['title'][:60])
    if not KURU:
        sn_ = {k: s[k] for k in ('title', 'categoryId', 'tags', 'defaultLanguage', 'defaultAudioLanguage') if k in s}
        api('videos', {'id': v['id'], 'snippet': dict(sn_, description=yeni)}, 'PUT', 50, part='snippet')

d = json.load(open(DURUM, encoding='utf-8')) if os.path.exists(DURUM) else {}
for v in (vid if '--yorum' in sys.argv else []):  # yorum: youtube.force-ssl kapsamı gerekir (henüz yok)
    if v['status']['privacyStatus'] != 'public' or tur(v) == 'kisa' or v['id'] in d.get('yorum', []): continue
    print('  yorum:', v['snippet']['title'][:60])
    if not KURU:
        api('commentThreads', {'snippet': {'channelId': kanal_id, 'videoId': v['id'],
                                           'topLevelComment': {'snippet': {'textOriginal': AYAR['yorum']}}}}, 'POST', 50, part='snippet')
        d.setdefault('yorum', []).append(v['id'])
        json.dump(d, open(DURUM, 'w', encoding='utf-8'), indent=1)
print(f'bitti, kota ~{harcanan} birim')
