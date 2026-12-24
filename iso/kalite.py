"""Teslim öncesi kalite kapısı (Nur Gecesi). Video "hazir"a / klasöre / kuyruğa ancak GEÇTİ ise gider.

python iso/kalite.py <video.mp4> <rapor.txt> [--cfg iso/videolar/x.json] [--short]
Çıkış kodu: 0 = GEÇTİ, 3 = KALDI (rapor her durumda yazılır).

Kontroller:
 1. Süre: cfg.sure ile ±3 sn (Short: 15–60 sn).
 2. Ses seviyesi: ortalama -32..-9 dBFS; 25 sn'den uzun tam sessizlik yok.
 3. Siyah ekran: 3 sn'den uzun siyah yok (blackdetect).
 4. Sesli okunan talimat: her TTS bölümünün başı (Short'ta tamamı) whisper ile dökülür; beklenen
    altyazıda olmayan üslup-talimatı kelimelerinden ≥4'lük dizi duyulursa KALDI (Gemini talimatı okudu).
 5. Altyazı uyumu: TTS bölümlerinden en fazla 12 altyazı satırı örneklenir; satır süresinde duyulanla
    yazılan metin benzerliği < %45 olan satır 2'den fazlaysa KALDI.
 6. Tilavet bölümleri bilgi olarak listelenir (Content ID uyarısı).
"""
import argparse, difflib, glob, json, os, re, subprocess, sys
import numpy as np

FF = os.environ.get('FFMPEG', 'ffmpeg')
SR = 16000


def norm(t):
    t = str(t).lower().replace('â', 'a').replace('î', 'i').replace('û', 'u').replace('ı', 'i')
    return ''.join(c for c in t if c.isalnum() or c == ' ')


def kel(t): return [w for w in norm(t).split() if len(w) > 1]


USLUP = set()
def _topla(o):  # plan dosyalarındaki tüm 'uslup' alanları (bölüm bazlı olanlar dahil)
    if isinstance(o, dict):
        for k, v in o.items():
            if k == 'uslup' and isinstance(v, str): USLUP.update(kel(v))
            else: _topla(v)
    elif isinstance(o, list):
        for v in o: _topla(v)
for f in glob.glob('iso/dua/*.json'): _topla(json.load(open(f, encoding='utf8')))
for f in glob.glob('iso/*.py'):  # kodda sabit yazılmış talimatlar
    for sat in open(f, encoding='utf8'):
        if 'uslup' in sat:
            for m in re.findall(r'["\']([^"\']{15,})["\']', sat): USLUP.update(kel(m))


def ses(mp4):
    r = subprocess.run([FF, '-v', 'error', '-i', mp4, '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True)
    return np.frombuffer(r.stdout, np.int16).astype(np.float32) / 32768


_m = []
def dok(x, kelime=False):
    from faster_whisper import WhisperModel
    if not _m: _m.append(WhisperModel(os.environ.get('WHISPER', 'base'), compute_type='int8'))
    seg, _ = _m[0].transcribe(x, language=os.environ.get('DIL', 'tr'), beam_size=1, word_timestamps=kelime, vad_filter=False)
    seg = list(seg)
    return [(w.start, w.end, w.word) for s in seg for w in s.words] if kelime else ' '.join(s.text for s in seg)


def anlasilmaz(x):
    """Konuşma parçalarının ne kadarı whisper için anlaşılmaz (bozuk/kalın/cızırtılı TTS, t01 dersi).
    Döner: (oran, toplam parça)."""
    from faster_whisper import WhisperModel
    if not _m: _m.append(WhisperModel(os.environ.get('WHISPER', 'base'), compute_type='int8'))
    seg = [s for s in _m[0].transcribe(x, language=os.environ.get('DIL', 'tr'), beam_size=1)[0] if s.no_speech_prob < .5 and s.end - s.start > .5]
    kotu = [s for s in seg if s.avg_logprob < -1.0 or s.compression_ratio > 2.6]
    return (len(kotu) / len(seg) if seg else 0.0), len(seg)


def talimat_dizisi(duyulan, beklenen):
    """duyulan kelimelerde, beklenen metinde olmayan üslup kelimelerinden ≥4'lük dizi (1 kaçağa izin)."""
    bek = set(beklenen)
    us = lambda w: w not in bek and (w in USLUP or any(len(w) > 4 and u[:5] == w[:5] for u in USLUP))
    en, i = [], 0
    while i < len(duyulan):
        if not us(duyulan[i]): i += 1; continue
        j, son, b, say = i, i, 0, 0
        while j < len(duyulan) and b <= 1:
            if us(duyulan[j]): son, b, say = j, 0, say + 1
            else: b += 1
            j += 1
        if say >= 4 and say > len(en): en = duyulan[i:son + 1]
        i = son + 1
    return en


def main():
    p = argparse.ArgumentParser(); p.add_argument('mp4'); p.add_argument('rapor'); p.add_argument('--cfg'); p.add_argument('--short', action='store_true'); p.add_argument('--bek', help='Short: ekrandaki altyazı metni (bu kelimeler talimat sayılmaz)')
    a = p.parse_args()
    sorun, bilgi = [], []
    cfg = json.load(open(a.cfg, encoding='utf8')) if a.cfg else {}
    os.environ.setdefault('DIL', cfg.get('dil') or (cfg.get('yt') or {}).get('dil') or 'tr')
    T = cfg.get('tilavet') if isinstance(cfg.get('tilavet'), dict) else None
    # 1. süre
    x = ses(a.mp4)
    sure = len(x) / SR
    bilgi.append(f'süre {sure:.1f} sn')
    if a.short and not (15 <= sure <= 60.5): sorun.append(f'Short süresi {sure:.1f} sn (15–60 olmalı)')
    if cfg.get('sure') and abs(sure - cfg['sure']) > 3: sorun.append(f"süre {sure:.1f} sn, plan {cfg['sure']} sn")
    # 2. ses seviyesi + sessizlik
    if len(x) == 0: sorun.append('ses yok')
    else:
        db = 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9); bilgi.append(f'ortalama ses {db:.1f} dBFS')
        if not -32 <= db <= -9: sorun.append(f'ses seviyesi {db:.1f} dBFS (-32..-9 olmalı)')
        w = SR // 2; r = np.sqrt(np.mean(x[: len(x) // w * w].reshape(-1, w) ** 2, axis=1)); sess = r < 10 ** (-60 / 20)
        en, c = 0, 0
        for s in sess: c = c + 1 if s else 0; en = max(en, c)
        if en / 2 > 25: sorun.append(f'{en / 2:.0f} sn tam sessizlik')
    # 3. siyah ekran
    bd = subprocess.run([FF, '-v', 'info', '-i', a.mp4, '-vf', 'fps=2,blackdetect=d=3:pix_th=0.06', '-an', '-f', 'null', '-'], capture_output=True, text=True).stderr
    siyah = re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', bd)
    if siyah and not cfg.get('siyah'): sorun.append('siyah ekran: ' + ', '.join(f'{float(s):.0f}-{float(e):.0f} sn' for s, e in siyah[:5]))
    # 4-5. talimat + altyazı
    try:
        alt = (T or {}).get('altyazi') or []
        if a.short:
            d = dok(x, True); duy = [w for _, _, t in d for w in kel(t)]
            bek = kel(open(a.bek, encoding='utf-8').read()) if a.bek and os.path.exists(a.bek) else []
            tal = talimat_dizisi(duy, bek)
            if tal: sorun.append('sesli okunan talimat: "' + ' '.join(tal) + '"')
            bilgi.append('duyulan: ' + ' '.join(t for _, _, t in d)[:600])
            F = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR); F[(fr < 300) | (fr > 3400)] = 0
            sb = np.fft.irfft(F, len(x)); w = SR // 10  # konuşma bandı (scipy'siz: bulut Short makinesinde yok)
            r = 20 * np.log10(np.sqrt(np.mean(sb[: len(sb) // w * w].reshape(-1, w) ** 2, axis=1)) + 1e-9)
            aktif = float((r > np.max(r) - 25).sum()) / 10; kelime = len(duy)
            bilgi.append(f'konuşma bandında aktif {aktif:.0f} sn, tanınan {kelime} kelime')
            if aktif > 8 and kelime / aktif < .6:  # Arapça tilavet olabilir: Arapça dökümle tekrar dene
                from faster_whisper import WhisperModel
                if not _m: _m.append(WhisperModel(os.environ.get('WHISPER', 'base'), compute_type='int8'))
                ar = sum(len(sg.text.split()) for sg in _m[0].transcribe(x, language='ar', beam_size=1)[0] if sg.avg_logprob > -1.0)
                bilgi.append(f'Arapça tanınan {ar} kelime')
                if ar / aktif >= .6: kelime = ar
            if aktif > 8 and kelime / aktif < .6: sorun.append(f'ses var ama konuşma anlaşılmıyor ({aktif:.0f} sn seste {kelime} kelime): bozuk/kalın TTS olabilir')
            o, n = anlasilmaz(x); bilgi.append(f'anlaşılmaz konuşma %{o * 100:.0f} ({n} parça)')
            if n >= 2 and o > .3: sorun.append(f'ses bozuk/anlaşılmaz: konuşmanın %{o * 100:.0f}\'i whisper ile çözülemedi')
        elif T:
            tts = [(s[2], (T['segment'][i + 1][2] if i + 1 < len(T['segment']) else sure)) for i, s in enumerate(T['segment']) if s[0] == 'tts']
            for i, s in enumerate(T['segment']):
                if not isinstance(s[0], str): bilgi.append(f'tilavet {s[0]}:{s[1]} @ {s[2]:.0f} sn (Content ID olabilir)')
            for b, e in tts:
                pen = x[int(b * SR): int(min(e, b + 25) * SR)]
                duy = kel(dok(pen))
                bek = [w for l in alt if l[0] < b + 30 and l[1] > b - 5 for w in kel(l[3])]
                tal = talimat_dizisi(duy, bek)
                if tal: sorun.append(f'{b:.0f}. sn: sesli okunan talimat "' + ' '.join(tal) + '"')
            ornek = [l for l in alt if any(b <= l[0] < e for b, e in tts) and len(kel(l[3])) >= 4]
            ornek = ornek[:: max(1, len(ornek) // 12)][:12]; kotu = []
            for l in ornek:
                duy = norm(dok(x[int(max(0, l[0] - .3) * SR): int((l[1] + .3) * SR)])).replace(' ', '')
                o = difflib.SequenceMatcher(None, norm(l[3]).replace(' ', ''), duy).ratio()
                if o < .45: kotu.append(f'{l[0]:.0f} sn (%{o * 100:.0f}): {l[3][:50]}')
            bilgi.append(f'altyazı örneği {len(ornek)} satır, uyumsuz {len(kotu)}')
            if len(kotu) > 2: sorun.append('altyazı sesle uyuşmuyor: ' + ' | '.join(kotu[:5]))
            # kısa satırlar (zikir gibi 1-3 kelime): tek tek dökülüp metinle karşılaştırılır
            from collections import Counter
            say_ = Counter(norm(l[3]) for l in alt)  # sadece tekrar eden kısa satırlar (zikir); anlatımdaki kısa cümleler değil
            kisa = [l for l in alt if any(b <= l[0] < e for b, e in tts) and 1 <= len(kel(l[3])) < 4 and say_[norm(l[3])] >= 3]
            kisa = kisa[:: max(1, len(kisa) // 15)][:15]; kk = []
            for l in kisa:
                duy = norm(dok(x[int(max(0, l[0] - .3) * SR): int((l[1] + .5) * SR)])).replace(' ', '')
                o = difflib.SequenceMatcher(None, norm(l[3]).replace(' ', ''), duy).ratio()
                if o < .5: kk.append(f'{l[0]:.0f} sn (%{o * 100:.0f}): {l[3][:30]} -> "{duy[:30]}"')
            if kisa: bilgi.append(f'kısa satır örneği {len(kisa)}, uyumsuz {len(kk)}')
            if len(kk) > max(2, len(kisa) // 4): sorun.append('kısa kayıtlar (zikir) bozuk/anlaşılmaz: ' + ' | '.join(kk[:5]))
            # genel anlaşılmazlık: 3 örnek pencere
            for b, e in tts[:: max(1, len(tts) // 3)][:3]:
                o, n = anlasilmaz(x[int(b * SR): int(min(e, b + 40) * SR)])
                if n >= 2 and o > .4: sorun.append(f'{b:.0f}. sn: ses bozuk/anlaşılmaz (%{o * 100:.0f})')
    except ImportError:
        bilgi.append('faster-whisper yok: talimat/altyazı kontrolü yapılamadı'); sorun.append('whisper kontrolü yapılamadı')
    sonuc = 'KALDI' if sorun else 'GEÇTİ'
    with open(a.rapor, 'w', encoding='utf8') as f:
        f.write(f'KALİTE: {sonuc}\n' + ''.join(f'!! {s}\n' for s in sorun) + ''.join(f'- {b}\n' for b in bilgi))
    print(open(a.rapor, encoding='utf8').read())
    sys.exit(3 if sorun else 0)


if __name__ == '__main__':
    main()
