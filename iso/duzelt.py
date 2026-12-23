"""Uzun video düzeltme (2026-12-23): Gemini TTS üslup talimatını sesli okumuştu.
python iso/duzelt.py <video_ad> <plan_ad>
Önce (aynı ortamda): TALIMAT_KES=1 WHISPER_HIZALA=1 python iso/tilavet.py plan --plan iso/dua/<plan>.json --cikti iso/tilavet/<plan>.json
Bu betik iso/videolar/<video>.json'daki tilavet+süreyi yeni planla değiştirir, açıklamadaki bölüm zamanlarını
(mm:ss) yeni segment başlarına taşır ve iso/videolar/<video>_v2.json olarak yazar (yeni dosya = bulutta yeniden render)."""
import json, re, sys

vad, pad = sys.argv[1:3]
v = json.load(open(f'iso/videolar/{vad}.json', encoding='utf8'))
yeni = json.load(open(f'iso/tilavet/{pad}.json', encoding='utf8'))
eski = v['tilavet']
es = sorted(z[2] for z in eski['segment']); ys = sorted(z[2] for z in yeni['segment'])
assert len(es) == len(ys), 'segment sayısı değişti'


def tasi(m):
    T = int(m.group(1)) * 60 + int(m.group(2))
    i = max((k for k, t in enumerate(es) if t <= T + 2), default=0)  # bölüm başı ≈ segment başı
    yt = ys[i] + max(0, T - es[i]) if T - es[i] > 15 else ys[i]
    return f'{int(yt // 60):02d}:{int(yt % 60):02d}'


for k in ('description', 'description_tr'):
    if k in v.get('yt', {}):
        v['yt'][k] = re.sub(r'(?m)^(\d{2}):(\d{2})(?= )', tasi, v['yt'][k])
v['tilavet'] = yeni; v['sure'] = yeni['sure']
json.dump(v, open(f'iso/videolar/{vad}_v2.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print(vad, f"{eski['sure']:.0f} -> {yeni['sure']:.0f} sn")
