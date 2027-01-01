"""Anneyim, Soruyorum seslendirme: uyudumu/is/<ad>.json -> ses + kelime zamanı + müzik -> uyudumu/cikti/<ad>.wav, iso/sahneler/uy_<ad>.json, <ad>.srt
python uyudumu/ses.py <ad>
Metindeki {0} {1}.. = o kelimede başlayan görüntü. [ms] (ör. [900]) paragraf sonu boşluğu: "ara". Paragraf "efekt":"karin" ise ses karın içi gibi süzülür.
Kelime uyumu %88'in altındaysa durur (Gemini metni atlamış ya da bozmuş demektir)."""
import sys, os, json, re, difflib, hashlib, numpy as np
K = os.path.dirname(os.path.abspath(__file__)); I = os.path.join(K, '..', 'iso'); sys.path.insert(0, I); os.chdir(os.path.join(K, '..')); os.environ['DIL'] = 'tr'
import tilavet as tv, scipy.signal as sg
from scipy.io import wavfile
if os.environ.get('UCRETLI') == '1':  # ön ödemeli anahtar; önce aistudio.google.com/billing'e bak (otomatik yükleme kapalı mı, bakiye ne)
    Y = next(y for y in (os.path.join(K, '..', *q, 'GoJump', 'imza', 'google', 'gemini_key.txt') for q in (('..', '..', 'OYUN'), ('..',))) if os.path.exists(y)); _b = tv.anahtar_listesi(); _A = [q for q in open(Y).read().split() if q not in _b][:1]; assert _A, 'ücretli anahtar yok'; tv.anahtar_listesi = lambda: _A
sys.stdout.reconfigure(encoding='utf-8'); ad = sys.argv[1]; J = json.load(open(f'{K}/is/{ad}.json', encoding='utf-8')); SR = 48000; C = f'{K}/cikti'; os.makedirs(C, exist_ok=True)
nr = lambda t: re.sub(r'[^a-z0-9çğıöşü]', '', t.replace('I', 'ı').replace('İ', 'i').replace('â', 'a').replace('î', 'i').lower())
def yazi(n):
    b = ['', 'bir', 'iki', 'üç', 'dört', 'beş', 'altı', 'yedi', 'sekiz', 'dokuz']; o = ['', 'on', 'yirmi', 'otuz', 'kırk', 'elli', 'altmış', 'yetmiş', 'seksen', 'doksan']; n = int(n)
    if n == 0: return 'sıfır'
    r = '';  a, n = divmod(n, 1000); r += ('' if a == 1 else yazi(a)) + 'bin' if a else ''; a, n = divmod(n, 100); r += ('' if a == 1 else b[a]) + 'yüz' if a else ''; return r + o[n // 10] + b[n % 10]
sayi = lambda q: re.sub(r'\d+', lambda m: yazi(m[0]) if int(m[0]) < 1000000 else m[0], re.sub(r'%\s*(\d+)', r'yüzde \1', re.sub(r'(?<=\d)[\s.]*\.[\s]*(?=\d{3})', '', q)))  # whisper sayıyı rakamla yazar
ANLATICI, MODEL = 'Sulafat', 'gemini-3.8-flash-tts'  # kullanıcı kararı (1 Oca 2027): bütün videolarda TEK anlatıcı; model de sabit, çünkü aynı ses başka modelde farklı çıkıyor
assert tv.TTS_MODEL == MODEL and 'ses' not in J and not any('ses' in p for p in J['paragraf']), 'tek anlatıcı kuralı: ses ya da model değiştirilemez'
M = None
def dok(x, y):
    global M; f = y + '.json'
    if os.path.exists(f): return json.load(open(f))
    if M is None:
        from faster_whisper import WhisperModel; M = WhisperModel('small', device='cpu', compute_type='int8', cpu_threads=6)
    dinle = lambda M, **k: [(q.word.strip(), q.start, q.end) for p in M.transcribe(sg.resample_poly(x, 1, 3).astype('f4'), language='tr', word_timestamps=True, **k)[0] for q in p.words]; w = dinle(M)
    # küçük whisper bazen sağlam sesin yerine ezberlediği televizyon jeneriğini yazar: aynı sesi orta modele dinlet
    if re.search(r'betimleme|altyaz|sebeder', ' '.join(k[0] for k in w), re.I):
        from faster_whisper import WhisperModel; w = dinle(WhisperModel('medium', device='cpu', compute_type='int8', cpu_threads=6), beam_size=1); print('   jenerik duyuldu, orta model dinledi:', ' '.join(k[0] for k in w))
    json.dump(w, open(f, 'w')); return w
S = []; olay = []; kel = []; t = J.get('bas', .15); parca = []; kotu = 0; P = J['paragraf']
for n, p in enumerate(P):
    ham = p['soz'].split(); W = []; cue = {}
    for k in ham:
        m = re.fullmatch(r'\{(\d+)\}', k)
        if m: cue[int(m[1])] = len(W)
        else: W.append(k)
    metin = ' '.join(W); sv = ANLATICI; h = hashlib.sha1((sv + metin + str(p.get('deneme', 0))).encode()).hexdigest()[:10]; yol = f'{C}/tts/{h}.ogg'; tv.tts(metin, sv, '', yol); x = tv.coz(yol).mean(1)
    e = np.abs(x) > .012; a, b = np.argmax(e), len(e) - np.argmax(e[::-1]); x = x[max(0, a - 2400):min(len(x), b + 7200)]; x = x / (np.sqrt(np.mean(x[np.abs(x) > .02] ** 2)) + 1e-9) * .1
    w = dok(x, yol); A = [nr(k[0]) for k in w]; H = [nr(k) for k in W]; es = {}
    for a_, b_, q in difflib.SequenceMatcher(None, A, H, autojunk=False).get_matching_blocks():
        for i in range(q): es[b_ + i] = a_ + i
    benzer = difflib.SequenceMatcher(None, nr(sayi(' '.join(k[0] for k in w))), nr(sayi(metin)), autojunk=False).ratio(); bayrak = '' if benzer > .88 else '  <<< KALDI'; kotu += bool(bayrak)
    print(f'{n}: {len(x)/SR:.1f} sn, uyum {benzer:.2f}{bayrak}', '' if benzer > .96 else '\n    duyulan: ' + ' '.join(k[0] for k in w))
    bil = sorted(es); xp = [-1] + bil + [len(H)]; fp = [0] + [w[es[i]][1] for i in bil] + [len(x) / SR]; zt = np.interp(range(len(H)), xp, fp); son = [w[es[i]][2] if i in es else (zt[i + 1] if i + 1 < len(H) else len(x) / SR) for i in range(len(H))]
    if p.get('efekt') == 'karin': x = sg.sosfiltfilt(sg.butter(4, 420, 'low', fs=SR, output='sos'), x); x *= .1 / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)) * .9
    for i, c in enumerate(p['goruntu']): olay.append({**c, 't0': round(t + (zt[cue[i]] if cue.get(i, 0) else 0) - (.12 if cue.get(i, 0) else (0 if n == 0 else .25)), 2), 'p': n})
    kel += [(W[i], round(t + zt[i], 2), round(t + son[i], 2)) for i in range(len(W))]; parca.append((int(t * SR), x)); t += len(x) / SR + p.get('ara', .55)
if kotu: sys.exit(f'{kotu} paragraf kaldı: "deneme" sayısını değiştirip yeniden oku')
SURE = round(t + J.get('son', 1.2), 2); N = int(SURE * SR); soz = np.zeros(N)
for s, x in parca: q = min(N - s, len(x)); soz[s:s + q] += x[:q]
olay.sort(key=lambda c: c['t0']); olay[0]['t0'] = 0
for a, b in zip(olay, olay[1:] + [{'t0': SURE}]): a['t1'] = b['t0']
# müzik: keçeli piyano benzeri, seyrek; her video kendi dizisi ve tohumuyla
mz = np.zeros(N); rg = np.random.default_rng(J.get('tohum', 1)); mu = J.get('muzik', {'vurus': 72, 'akor': [[45, 52, 57, 60, 64], [41, 48, 57, 60, 65], [48, 55, 60, 64, 67], [43, 50, 59, 62, 67]]}); vu = 60 / mu['vurus']
def nota(m, d=3.2, g=1.): f = 440 * 2 ** ((m - 69) / 12); z = np.arange(int(d * SR)) / SR; return g * sum(np.sin(2 * np.pi * f * k * z * (1 + .0002 * k * k)) * a * np.exp(-z * (1.1 + k * .9)) for k, a in ((1, 1), (2, .32), (3, .1), (4, .04))) * np.minimum(1, z / .012) * np.minimum(1, (d - z) / .3)
b = 0; z0 = .2
while z0 < SURE - 2:
    ak = mu['akor'][b % len(mu['akor'])]
    for i, (v, m) in enumerate([(0, ak[0]), (1, ak[2]), (2, ak[int(rg.integers(1, 5))]), (2.5, ak[4]), (3, ak[int(rg.integers(2, 5))] + 12 * int(rg.random() < .35))]):
        if i and rg.random() < .22: continue
        s = int((z0 + v * vu + rg.normal(0, .008)) * SR); q = nota(m, g=.5 if i else .8)[:max(0, N - s)]; mz[s:s + len(q)] += q
    z0 += 4 * vu; b += 1
zarf = np.convolve(np.abs(soz), np.ones(9600) / 9600, 'same'); mz *= .03 * (1 - .5 * np.clip(zarf / .03, 0, 1))
ef = np.zeros(N)
def ekle(s, x, g): s = int(s * SR); q = min(len(x), N - s); ef[s:s + q] += x[:q] * g
for c in olay:
    if c.get('tik'): # sayaç vuruşu
        for s in np.arange(c['t0'] + .3, c['t1'] - .2, c['tik']): ekle(s, sg.sosfilt(sg.butter(2, [900, 2600], 'band', fs=SR, output='sos'), rg.normal(size=1400)) * np.exp(-np.arange(1400) / 180), .09)
    if c.get('nabiz'):
        for s in np.arange(c['t0'], c['t1'] - .3, .46):
            for dd, g in ((0, 1), (.15, .6)): z = np.arange(7000) / SR; ekle(s + dd, np.sin(2 * np.pi * 58 * z) * np.exp(-z * 26), .16 * g)
        m = int((c['t1'] - c['t0']) * SR); ekle(c['t0'], sg.sosfilt(sg.butter(2, 260, 'low', fs=SR, output='sos'), rg.normal(size=m)) * np.minimum(1, np.minimum(np.arange(m), np.arange(m)[::-1]) / 9000), .05)
x = soz + mz + ef; x[-SR:] *= np.linspace(1, 0, SR); x = np.tanh(x * 1.6) / 1.05; x *= 10 ** (-16 / 20) / (np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)) + 1e-9); x = np.tanh(x * .95); wavfile.write(f'{C}/{ad}.wav', SR, (np.stack([x, x], 1) * 32000).astype('int16'))
# altyazı
sat = []; cur = []
for i, k in enumerate(kel):
    cur.append(k)
    if k[0][-1] in '.?!' or len(cur) >= (4 if J.get('dikey') else 9) or (k[0][-1] in ',:;' and len(cur) >= 3) or (i + 1 < len(kel) and kel[i + 1][1] - k[2] > .5): sat.append((cur[0][1], max(k[2], cur[0][1] + .3), ' '.join(q[0] for q in cur))); cur = []
if cur: sat.append((cur[0][1], cur[-1][2], ' '.join(q[0] for q in cur)))
sat = [(a, min(b + .35, sat[i + 1][0] - .02) if i + 1 < len(sat) else b + .4, s) for i, (a, b, s) in enumerate(sat)]
zz = lambda s: f'{int(s//3600):02d}:{int(s%3600//60):02d}:{int(s%60):02d},{int(s%1*1000):03d}'
open(f'{C}/{ad}.srt', 'w', encoding='utf-8').write('\n'.join(f'{i+1}\n{zz(a)} --> {zz(b)}\n{s}\n' for i, (a, b, s) in enumerate(sat)))
json.dump({'ad': 'uy_' + ad, 'sahne': 'uy', 'sure': SURE, 'fps': J.get('fps', 24), 'dikey': J.get('dikey', False), 'buyut': 'yumusak', 'tema': J.get('tema', {}), 'olay': olay, 'alt': sat}, open(f'{I}/sahneler/uy_{ad}.json', 'w', encoding='utf-8'), ensure_ascii=False); print('SÜRE', SURE, 'görüntü', len(olay))
