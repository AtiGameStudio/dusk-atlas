import json, os, time, urllib.request, subprocess
T = ['25 Aralık', '27 Aralık', '29 Aralık', '31 Aralık', '2 Ocak', '4 Ocak', '6 Ocak', '8 Ocak', '10 Ocak', '12 Ocak', '14 Ocak', '16 Ocak']
ISTE = ['s04_cocuga_dua', 's05_yuz_yil', 's06_mirac', 's07_yunus', 's08_esma', 's09_culeybib', 's10_anne_baba', 's11_yasin', 's12_mulk']
kalan = set(ISTE)
for tur in range(48):
    try: a = {x['name'] for x in json.load(urllib.request.urlopen(urllib.request.Request('https://api.github.com/repos/AtiGameStudio/dusk-atlas/releases/tags/shorts', headers={'User-Agent': 'x'}), timeout=60))['assets']}
    except Exception as e: a = set(); print('api', e, flush=True)
    for n in sorted(kalan):
        if f'short_{n}.mp4' in a:
            no = int(n[1:3]); hed = f"D:/NurGecesi/videolar/S{no:02d} - {T[no-1]} - Short.mp4"
            urllib.request.urlretrieve(f'https://github.com/AtiGameStudio/dusk-atlas/releases/download/shorts/short_{n}.mp4', hed + '.part'); os.replace(hed + '.part', hed)
            print(time.strftime('%H:%M'), 'indi', hed, flush=True); kalan.discard(n)
    if not kalan: print('hepsi tamam'); break
    time.sleep(300)
