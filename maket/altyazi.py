"""python maket/altyazi.py <ad> <en|tr> <çıktı.ass> [anlatım klasörü]: iso/sahneler/<ad>.json'daki yazı/anlatım zamanlarından 1080x1920 altyazı"""
import sys, json, os
from scipy.io import wavfile
ad, dil, cik = sys.argv[1:4]; ses = sys.argv[4] if len(sys.argv) > 4 else ''; K = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(f'{K}/../iso/sahneler/{ad}.json', encoding='utf-8')); ek = '_tr' if dil == 'tr' else ''; L = []
if 'yazi' in C: L = [(a, b, t.replace('\n', '\\N')) for a, b, t in C['yazi' + ek]]
else:
    
    metin = json.load(open(f'{ses}/metin.json', encoding='utf-8')); B = C['anlat' + ek]
    for i, (b, t) in enumerate(zip(B, metin)):
        sr, w = wavfile.read(f'{ses}/{ad}_{i}.wav'); d = len(w) / sr; son = B[i + 1] if i + 1 < len(B) else C['sure']; d = min(d, son - b - .04)
        k = t.split(); P = []; c = []
        for q in k:  # en fazla ~22 harflik parçalar, noktalamada böl
            if c and len(' '.join(c + [q])) > 22: P.append(' '.join(c)); c = []
            c.append(q)
            if q[-1] in '.,?!' and len(' '.join(c)) > 9: P.append(' '.join(c)); c = []
        if c: P.append(' '.join(c))
        if len(P) > 1 and len(P[-1]) < 8 and len(P[-2] + P[-1]) < 30: P[-2:] = [P[-2] + ' ' + P[-1]]  # tek kelime yalnız kalmasın
        top = sum(map(len, P)); u = b
        for p in P: v = u + d * len(p) / top; L.append((u, v, p)); u = v
z = lambda t: f'{int(t // 3600)}:{int(t // 60 % 60):02d}:{t % 60:05.2f}'
open(cik, 'w', encoding='utf-8').write('[Script Info]\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV\nStyle: A,Bree Serif,100,&H00F2F8FC,&H00101418,&H80000000,0,1,6,2,8,60,150,230\n[Events]\nFormat: Layer, Start, End, Style, Text\n' + ''.join(f'Dialogue: 0,{z(a)},{z(b)},A,{{\\fad(60,60)}}{t}\n' for a, b, t in L)); print(len(L), 'satır')
