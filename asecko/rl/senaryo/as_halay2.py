# Damat halay öğreniyor (Short). Nesil = beynin her güncellemesi (24 adım x 1024 dansçı).
# Koş: halay_video.py bu.py tek.pt zincir.pt <anlatım> t2=tek2.pt t3=tek3.pt   (tek 367 nesil + t2 125 nesil + t3 ...)
AD = 'as_halay2'; DIKEY = True; N1 = 367; N2 = 492
import os; TN = int(os.environ.get('TN', 100)); NZ = int(os.environ.get('NZ', 0))   # t3'ün gösterilen nesli; t3'ün toplam nesli
G3 = N2+TN; YAK = round(G3/50)*50; assert abs(YAK-G3) <= 12, G3
AN3 = {500: 'Beş yüzüncü', 550: 'Beş yüz ellinci', 600: 'Altı yüzüncü', 650: 'Altı yüz ellinci', 700: 'Yedi yüzüncü', 750: 'Yedi yüz ellinci', 800: 'Sekiz yüzüncü'}[YAK]
SATIR = ["Damat halay bilmiyor. Düğün yarın.",
 "Davulu duyuyor. Adımı tutturdukça ödül, yere düşerse ceza.",
 "Birinci nesil, bir saniye bile duramadı.",
 "Yüzüncü nesil. Dokuz saniye! Oluyor, oluyor... olmadı.",
 "İki yüz ellinci nesil. Artık hiç düşmüyor.",
 "Ama ayağına bak. Tekme atması lazım, ayağını yerden kaldırmıyor. Çünkü ayağı yerdeyken düşmüyor.",
 "Ben de tekmeye ayrı ödül koydum.",
 f"{AN3} nesil. İşte bu!",
 "Şimdi beşi el ele. Tek başına düşmeyen beyin, iki saniyede yıkıldı.",
 "Biri sendeleyince yanındakini de çekiyor. Beşi birden baştan çalışıyor.",
 "Ve düğün gecesi."]
YAZI = ["Damat halay bilmiyor. Düğün yarın.", "Adımı tutturursa ödül, düşerse ceza.", "1 saniye bile duramadı.", "Oluyor, oluyor... olmadı.", "Artık hiç düşmüyor.", "Ama ayağını yerden kaldırmıyor!", "Tekmeye ayrı ödül.", "İşte bu!", "El ele: hepsi yıkıldı.", "Biri sendeleyince yanındakini çekiyor.", "Ve düğün gecesi."]
def KUR(c, A):
    import torch
    T = [.15]; ek = [.15, .15, .7, 1.0, .9, .5, .3, 2.6, .5, 2.6]
    for a, e in zip(A, ek): T.append(round(T[-1]+a+e, 2))
    FIN = 13.5; sure = T[10]+A[10]+FIN; C = []; M = []; so = []
    c.kos('g1', 'tek', 1, 5, sec='orta', gurultu=1); c.kos('g100', 'tek', 100, 11, gurultu=.5, seed=2); c.kos('g250', 'tek', 250, 20); c.kos('tekme', 't3', TN, 16)
    c.kos('yikil', 't3', 'son', 7, n=5, seed=3, sec=4); G = sorted(k for k in torch.load(c.y['zincir'], weights_only=False)['an'] if k); print('zincir nesilleri', G)
    Z = [(g, c.kos(f'z{g}', 'zincir', g, 9, seed=5)) for g in G if g >= 2]; dusen = [g for g, b in Z if b['dus']]; duran = [g for g, b in Z if not b['dus']]
    za = max(dusen) if dusen else Z[0][0]; zb = next((g for g in duran if g >= 20), duran[0]) if duran else Z[-1][0]; print('zincir seçimi', za, zb)
    for g, _ in Z:
        if g not in (za, zb): del c.iz[f'z{g}'], c.olay[f'z{g}']
    c.kos('final', 'zincir', 'son', 26, B=16, sec=0)
    S = lambda ad: dict(son=c.bilgi[ad]['dus']) if c.bilgi[ad]['dus'] else {}
    ayak = [[2.3, -.9, .32, 0, .05, .28, 40], [2.0, .5, .28, 0, .0, .26, 40]]
    C += [dict(v=[0, T[1]], iz='g1', kam=[[4.5, 1.0, 1.35, 0, .15, .95, 40], [3.9, .6, 1.2, 0, .1, .75, 40]]),
          dict(v=[T[1], T[2]], iz='g250', s0=.0, kam=[[5.2, -1.6, 1.6, 0, 0, 1.05, 40]], puan=[['ADIMI TUTTURDU  +1', '#1f9d55', .9], ['AYAKTA KALDI  +1', '#1f9d55', 1.7], ['DÜŞTÜ  −1', '#d23b2f', 2.6]]),
          dict(v=[T[2], T[3]], iz='g1', s0=.0, rozet='1. nesil', sayac=S('g1'), kam=[[4.6, -1.2, 1.5, 0, .1, .95, 40]]),
          dict(v=[T[3], T[4]], iz='g100', s0=max(0, (c.bilgi['g100']['dus'] or 9)-(T[4]-T[3])+.9), rozet='100. nesil', sayac=S('g100'), kam=[[4.6, -.8, .9, 0, 0, 1.0, 40]]),
          dict(v=[T[4], T[5]], iz='g250', s0=2., rozet='250. nesil', sayac={}, kam=[[5.4, 1.5, 1.8, 0, 0, 1.05, 38], [4.4, -.8, 1.2, 0, 0, .95, 38]]),
          dict(v=[T[5], T[6]], iz='g250', s0=round(2+T[5]-T[4], 2), kam=ayak),
          dict(v=[T[6], T[7]], iz='g250', s0=8.8, kam=[[5.2, -1.6, 1.6, 0, 0, 1.05, 40]], puan=[['TEKME ATTI  +1', '#1f9d55', .5]]),
          dict(v=[T[7], T[8]], iz='tekme', s0=1., rozet=f'{YAK}. nesil', sayac={}, kam=[[3.9, -1.7, .95, 0, 0, .8, 42], [4.6, 1.2, 1.25, 0, 0, .95, 42]]),
          dict(v=[T[8], round(T[8]+A[8]*.42, 2)], iz='yikil', hiz=.02, kam=[[4.6, -4.4, 1.6, 0, .1, .95, 42], [5.0, -3.8, 1.5, 0, 0, .9, 42]]),
          dict(v=[round(T[8]+A[8]*.42, 2), T[9]], iz='yikil', s0=.03, hiz=.8, sayac=S('yikil'), rozet='El ele', kam=[[5.0, -3.8, 1.5, 0, 0, .9, 42], [5.6, -2.6, 1.8, 0, 0, .8, 42]])]
    a, b = T[9], T[10]; o = round((a+b)/2, 2); N0 = N2+NZ; da = c.bilgi[f'z{za}']['dus'] or 9
    C += [dict(v=[a, o], iz=f'z{za}', s0=max(0, round(da-(o-a)+.7, 2)), rozet=f'{N0+za}. nesil', sayac=S(f'z{za}'), kam=[[5.8, 2.8, 1.6, 0, .2, .95, 42]]), dict(v=[o, b], iz=f'z{zb}', s0=1., rozet=f'{N0+zb}. nesil', sayac=S(f'z{zb}'), kam=[[6.2, -2.4, 1.5, 0, 0, .95, 42]])]
    f = b; K = [(3.2, [[7.4, -1.0, 2.0, 0, 0, 1.05, 40], [6.4, -1.6, 1.6, 0, 0, 1.0, 40]]), (2.6, [[3.2, -4.6, 1.3, 0, -.4, .95, 44], [3.6, -4.0, 1.2, 0, -.3, .95, 44]]), (2.4, [[3.0, .2, .5, 0, .1, .75, 44], [3.0, -.4, .5, 0, .0, .75, 44]]), (3.0, [[5.0, 3.6, 1.6, 0, .3, .95, 42], [5.6, 2.0, 1.8, 0, .1, .95, 42]]), (99, [[6.0, -2.4, 1.5, 0, 0, .95, 42], [8.2, -.6, 2.6, 0, 0, 1.25, 42]])]; v = f; s = 0.
    for d, k in K:
        e = min(sure, v+d); C.append(dict(v=[round(v, 2), round(e, 2)], iz='final', s0=round(s, 2), gece=1, kam=k)); s += e-v; v = e
        if v >= sure: break
    for q in C:  # davul: antrenmanda yalın, düğünde zurnayla; düşünce susar
        q['v'] = [round(x, 2) for x in q['v']]; s0 = q.get('s0', 0); son = c.bilgi[q['iz']]['dus']; hz = q.get('hiz', 1)
        if q.get('gece') or hz < .5: continue
        e = q['v'][1] if son is None else min(q['v'][1], q['v'][0]+(son-s0)/hz); M.append([q['v'][0], e, s0, 'davul', hz])
        if son is not None and e < q['v'][1]: so.append([e, 'cizik', 1, 0])
        if q.get('rozet'): so.append([q['v'][0], 'rozet', 1, 0])
    M.append([f, sure, 0, 'tam', 1]); so += [[sure-3.4, 'alkis', 1, 0], [T[1]+.9, 'iyi', .7, 0], [T[1]+1.7, 'iyi', .7, 0], [T[1]+2.6, 'kotu', 1, 0], [T[4]+.1, 'iyi', 1, 0], [T[6]+.5, 'iyi', .8, 0], [T[7]+.1, 'iyi', 1, 0]]
    Y = [[t, (T+[sure])[i+1]-.05, y] for i, (t, y) in enumerate(zip(T, YAZI))]; Y[-1][1] = f+2.6; Y.append([sure-3.4, sure, 'Sırada ne öğretelim?'])
    return dict(sure=sure, anlat=T, cekim=C, yazi=Y, muzik=M, ses=so)
