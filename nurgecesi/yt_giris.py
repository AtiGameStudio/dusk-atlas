"""YouTube Analytics girişi (bir kez): yerel sunucu açar, tarayıcıda Google izin sayfasını açar,
kullanıcı Nur Gecesi kanalını seçip izin verir → refresh token KV 'yt:oauth'a yazılır (panel /api/ytanaliz kullanır).
python nurgecesi/yt_giris.py [--kanal ng|en|da] [--tarayici-yok]
Kanal ng → KV 'yt:oauth' (panel), diğerleri 'yt:oauth:<kanal>'. Kapsam: yükleme + yönetim + analitik.
"""
import json, os, glob, http.server, urllib.parse, urllib.request, webbrowser, sys
sys.path.insert(0, os.path.dirname(__file__))
import ig  # KV yardımcıları

IMZA = [os.path.join(os.path.dirname(os.path.abspath(__file__)), y, 'GoJump/imza/google') for y in ('../../../OYUN', '../..')]  # iki PC'de yer farklı
c = json.load(open([f for y in IMZA for f in glob.glob(os.path.join(y, 'client_secret_*.json'))][0]))['installed']
PORT = 8765
RED = f'http://localhost:{PORT}'
SC = ('https://www.googleapis.com/auth/yt-analytics.readonly https://www.googleapis.com/auth/youtube.readonly '
      'https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube https://www.googleapis.com/auth/youtube.force-ssl')
KANAL = sys.argv[sys.argv.index('--kanal') + 1] if '--kanal' in sys.argv else 'ng'
ANAHTAR = 'yt:oauth' if KANAL == 'ng' else 'yt:oauth:' + KANAL
url = 'https://accounts.google.com/o/oauth2/v2/auth?' + urllib.parse.urlencode({
    'client_id': c['client_id'], 'redirect_uri': RED, 'response_type': 'code', 'scope': SC,
    'access_type': 'offline', 'prompt': 'consent select_account'})
sonuc = {}


class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        if 'code' not in q:
            self.send_response(404); self.end_headers(); return
        veri = urllib.parse.urlencode({'code': q['code'][0], 'client_id': c['client_id'], 'client_secret': c['client_secret'],
                                       'redirect_uri': RED, 'grant_type': 'authorization_code'}).encode()
        t = json.load(urllib.request.urlopen('https://oauth2.googleapis.com/token', veri, timeout=60))
        if 'refresh_token' not in t: msg = 'Hata: refresh token gelmedi'
        else:
            ig.koy(ANAHTAR, {'client_id': c['client_id'], 'client_secret': c['client_secret'], 'refresh_token': t['refresh_token']})
            k = json.load(urllib.request.urlopen(urllib.request.Request(
                'https://www.googleapis.com/youtube/v3/channels?part=snippet,statistics&mine=true',
                headers={'Authorization': 'Bearer ' + t['access_token']}), timeout=60))
            kan = [(i['snippet']['title'], i['statistics'].get('subscriberCount')) for i in k.get('items', [])]
            msg = f'Tamam! Bağlanan kanal: {kan}. Bu sekmeyi kapatabilirsin.'
        sonuc['m'] = msg; print(msg, flush=True)
        self.send_response(200); self.send_header('Content-Type', 'text/plain; charset=utf-8'); self.end_headers()
        self.wfile.write(msg.encode())

    def log_message(self, *a): pass


print('Giriş adresi:', url, flush=True)
if '--tarayici-yok' not in sys.argv: webbrowser.open(url)
s = http.server.HTTPServer(('localhost', PORT), H)
while 'm' not in sonuc: s.handle_request()
