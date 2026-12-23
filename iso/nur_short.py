"""Nur Gecesi Shorts: uzun videodan dikey kesit.
python iso/nur_short.py <parti.json> <kaynak_klasor> <cikti_klasor>
parti.json: [{"ad","kaynak" (videolar/x.json adı),"bas","son"?,"ust":[satırlar],"title","description","tags"}]
Kaynak mp4: <kaynak_klasor>/<kaynak>.mp4. Çıktı: short_<ad>.mp4 + short_<ad>.txt
Düzen 1080x1920: bulanık arka plan + ortada 16:9 video + üstte kanca yazısı + altta büyük altyazı."""
import json, sys, os, subprocess

parti, KAY, CIK = sys.argv[1:4]
os.makedirs(CIK, exist_ok=True)
FF = os.environ.get('FFMPEG', 'ffmpeg')


def zt(s):
    s = max(0, s); h = int(s // 3600); m = int(s % 3600 // 60)
    return f"{h}:{m:02d}:{s % 60:05.2f}"


def temiz(t):
    return str(t).replace('{', '').replace('}', '').replace('\n', ' ')


for k in json.load(open(parti, encoding='utf8')):
    v = json.load(open(f"iso/videolar/{k['kaynak']}.json", encoding='utf8'))
    ALT = v['tilavet']['altyazi']
    bas = k['bas']
    # bitiş: verilmediyse bas+30..58 arasında biten son altyazı satırı
    son = k.get('son') or max([a[1] for a in ALT if bas + 30 <= a[1] <= bas + 58] or [bas + 50])
    son += .8; D = son - bas
    ass = ("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 0\nScaledBorderAndShadow: yes\n\n[V4+ Styles]\n"
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
           "Style: Ust,Noto Serif,76,&H00A8E6FF,&H000000FF,&H00100804,&H00000000,-1,0,0,0,100,100,0,0,1,5,0,8,70,70,250,1\n"
           "Style: Alt,Noto Serif,54,&H00F5F5F5,&H000000FF,&H00100804,&H64000000,-1,0,0,0,100,100,0,0,1,4,1,8,80,80,1330,1\n"
           "Style: Kanal,Noto Serif,38,&H00A8E6FF,&H000000FF,&H00100804,&H00000000,0,-1,0,0,100,100,0,0,1,3,0,2,60,60,150,1\n\n"
           "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n")
    ass += f"Dialogue: 0,{zt(0)},{zt(D)},Ust,,0,0,0,,{{\\fad(300,300)}}{'\\N'.join(temiz(x) for x in k['ust'])}\n"
    ass += f"Dialogue: 0,{zt(D - 6)},{zt(D)},Kanal,,0,0,0,,{{\\fad(400,300)}}Tamamı kanalda ▸ Nur Gecesi\n"
    for i, (t0, t1, _, yazi) in enumerate(ALT if k.get('altyazi', True) else []):
        e = min(ALT[i + 1][0] - .1, t1 + 1) if i + 1 < len(ALT) else t1 + 1
        if e < bas or t0 > son: continue
        ass += f"Dialogue: 0,{zt(t0 - bas)},{zt(min(e, son) - bas)},Alt,,0,0,0,,{{\\fad(200,200)}}{temiz(yazi)}\n"
    af = os.path.join(CIK, f"short_{k['ad']}.ass"); open(af, 'w', encoding='utf8').write(ass)
    fc = (f"[0:v]split[a][b];[a]scale=-2:1920,crop=1080:1920,gblur=sigma=40,eq=brightness=-0.22[bg];"
          f"[b]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2,subtitles={os.path.basename(af)},"
          f"fade=in:st=0:d=0.5,fade=out:st={D - .8:.2f}:d=0.8[v];[0:a]afade=in:st=0:d=0.5,afade=out:st={D - 1:.2f}:d=1[au]")
    out = f"short_{k['ad']}.mp4"
    subprocess.run([FF, '-y', '-loglevel', 'error', '-ss', str(bas), '-t', f"{D:.2f}", '-i', os.path.abspath(f"{KAY}/{k['kaynak']}.mp4"),
                    '-filter_complex', fc, '-map', '[v]', '-map', '[au]', '-c:v', 'libx264', '-crf', '20', '-preset', 'medium',
                    '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', out], check=True, cwd=CIK)
    os.remove(af)
    tags = k.get('tags', [])
    txt = (f"BAŞLIK:\n{k['title']}\n\nAÇIKLAMA:\n{k['description']}\n\nTamamı kanalda: {v['yt']['title']}\n\n#shorts\n\n"
           f"ETİKETLER:\n{', '.join(tags)}\n\nİLGİLİ VİDEO: {v['yt']['title']}\n")
    open(os.path.join(CIK, f"short_{k['ad']}.txt"), 'w', encoding='utf8').write(txt)
    print('tamam', k['ad'], round(D, 1), 'sn')
