"""TTS ses taraması: Gemini'nin üslup talimatını SESLİ okuduğu yerleri bulur (y08/y12'de oldu).
python iso/ses_tara.py <cikti.txt> [video_json ...]   (boşsa iso/videolar/y*.json + t*.json)
Her videonun TTS bölümü faster-whisper ile yazıya dökülür; beklenen metinde (altyazı) olmayan
art arda 4+ kelime "FAZLA" diye raporlanır (videodaki saniyesiyle)."""
import sys, os, json, glob, subprocess, re
import numpy as np
from faster_whisper import WhisperModel

FF = os.environ.get('FFMPEG', 'ffmpeg')
cikti = sys.argv[1]
liste = sys.argv[2:] or sorted(glob.glob('iso/videolar/y*.json') + glob.glob('iso/videolar/t*.json'))
M = WhisperModel(os.environ.get('WHISPER', 'small'), device='cpu', compute_type='int8')


def norm(t):
    t = t.lower().replace('â', 'a').replace('î', 'i').replace('û', 'u').replace('ı', 'i')
    return re.findall(r'\w+', t)


def benzer(w, kume):
    if w in kume: return True
    return any(len(w) > 3 and (w[:4] == k[:4]) for k in kume)


rapor = []
for vj in liste:
    v = json.load(open(vj, encoding='utf8')).get('tilavet')
    if not v: continue
    ad = os.path.basename(vj)[:-5]; sorun = 0
    for s, a, t in v['segment']:
        if s != 'tts' or not os.path.exists(a): continue
        ham = subprocess.run([FF, '-loglevel', 'error', '-i', a, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True, check=True).stdout
        ses = np.frombuffer(ham, np.int16).astype(np.float32) / 32768
        n = len(ses) / 16000
        bek = set(w for t0, t1, _, y in v['altyazi'] if t - .5 <= t0 < t + n for w in norm(y))
        segs = list(M.transcribe(ses, language='tr', word_timestamps=True, beam_size=5)[0])
        kel = [(w.start, w.word) for sg in segs for w in (sg.words or [])]
        i = 0
        while i < len(kel):
            j = i
            while j < len(kel) and all(not benzer(x, bek) for x in norm(kel[j][1])) and norm(kel[j][1]):
                j += 1
            if j - i >= 4:
                sn = t + kel[i][0]
                rapor.append(f"{ad}  {int(sn // 60)}:{sn % 60:04.1f}  FAZLA: {''.join(w for _, w in kel[i:j]).strip()}")
                sorun += 1
            i = max(j, i + 1)
    rapor.append(f"== {ad}: {'TEMİZ' if not sorun else f'{sorun} şüpheli yer'}")
    print(rapor[-1], flush=True)
open(cikti, 'w', encoding='utf8').write('\n'.join(rapor) + '\n')
