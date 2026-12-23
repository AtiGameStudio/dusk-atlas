import json, os, time, urllib.request
S = os.path.dirname(os.path.abspath(__file__))
# kullanım: python nurgecesi/indir_uzun.py  (yeniden render edilen uzun videoları indirip D:\NurGecesi'deki adla değiştirir)
AD = {'t01_tesbihat': '00 - 23 Aralık - Yatmadan Önce Tesbihat', 'y06_mirac_isra': '06 - 3 Ocak - Miraç Kandili', 'y04_yuz_yil_uyuyan': '05 - 1 Ocak - 100 Yıl Uyuyan Adam',
      'y12_az_bilinen_2': '09 - 9 Ocak - Az Bilinen Hikâyeler 2', 'y05_anne_baba_dua': '10 - 11 Ocak - Anne Baba Duaları',
      'y10_yasin_meali': '11 - 13 Ocak - Yasin Meali', 'y01_mulk_kapadokya': '12 - 15 Ocak - Mülk Suresi'}
HEDEF = dict(l.split() for l in open(S + '/indir_hedef.txt') if l.strip())
R = 'https://api.github.com/repos/AtiGameStudio/dusk-atlas'
def js(u): return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'x'}), timeout=60))
kalan = set(HEDEF)
for tur in range(60):
    try: tum = js(f"{R}/actions/workflows/iso_uzun.yml/runs?per_page=40")['workflow_runs']
    except Exception as e: print('api', e, flush=True); time.sleep(300); continue
    for n in sorted(kalan):
        r = [x for x in tum if x['head_sha'] == HEDEF[n]]
        if not r or r[0]['status'] != 'completed': continue
        if r[0]['conclusion'] != 'success': print(time.strftime('%H:%M'), 'HATA', n, flush=True); kalan.discard(n); continue
        for e in ('jpg', 'txt', 'mp4'):
            hed = f"D:/NurGecesi/{ {'mp4': 'videolar', 'jpg': 'gorseller', 'txt': 'metinler'}[e] }/{AD[n]}.{e}"
            urllib.request.urlretrieve(f"https://github.com/AtiGameStudio/dusk-atlas/releases/download/hazir/{n}.{e}", hed + '.part')
            os.replace(hed + '.part', hed)
        print(time.strftime('%H:%M'), 'indi', AD[n], flush=True); kalan.discard(n)
    if not kalan: print('hepsi tamam'); break
    time.sleep(300)
