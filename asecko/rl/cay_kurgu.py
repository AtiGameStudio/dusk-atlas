"""python asecko/rl/cay_kurgu.py <anlatım klasörü> : koşu verisi + anlatım süreleri → as_cay.json (çekimler, yazılar, ses olayları)"""
import json, sys, base64, numpy as np
P = 'iso/sahneler/as_cay.json'; J = json.load(open(P, encoding='utf8')); A = json.load(open(sys.argv[1]+'/as_cay.json')); D = json.load(open('iso/sahneler/as_cay_veri.json')); L = J['anlatim']['satir']
b = []; t = .25
for a in A: b.append(round(t, 2)); t += a+.12
son = round(t+.25, 2); e = lambda i, d=0: round(b[i]+d, 2); SR, MV = 0, 1; C = []; O = []
def cek(v0, v1, kos, s0, hiz, kam, **k): C.append(dict(v=[round(v0, 2), round(v1, 2)], kos=kos, s0=round(s0, 2), hiz=hiz, kam=kam, **k))
cek(0, 2.1, [['cson', 0, SR]], .7, 1, 'on', cay=1, sonuc=[.15, 'ÇAYCILAR KUPASI', 38]); cek(2.1, e(1), [['cson', 0, SR]], 1.6, 1, 'yan', cay=1)
cek(e(1), e(1, 2.2), [['zson', 0, SR]], .0, .12, 'tepsi', cay=1, sonuc=[.1, '6 BARDAK · 10 METRE', 34], canli=0); cek(e(1, 2.2), e(2), [['y1', 0, SR]], 0, .08, 'yan', nesil='1. NESİL', alt='tepsi yok')
cek(e(2), e(2, 1.65), [['y1', 0, SR]], .2, 1, 'yan', nesil='1. NESİL', alt='tepsi yok'); cek(e(2, 1.65), e(3), [['y100', 0, SR]], .1, .95, 'yan', nesil='100. NESİL', alt='tepsi yok')
cek(e(3), e(3, 2.0), [['yson', 0, SR]], .9, 1, 'on', nesil='475. NESİL', alt='tepsi yok'); cek(e(3, 2.0), e(4)-.75, [['c0', 0, SR]], 0, .1, 'tepsi', nesil='475. NESİL', alt='artık tepsi var', cay=1)
cek(e(4)-.75, e(5), [['c0', 0, SR]], .1, .75, 'yan', nesil='475. NESİL', alt='artık tepsi var', cay=1)
m = (A[5]+.12)/2; cek(e(5), e(5, m), [['c50', 0, SR]], .5, 1, 'yan', nesil='525. NESİL', alt='tepsiyle 50 nesil', cay=1); cek(e(5, m), e(6), [['c50', 0, SR]], 5.1-m, 1, 'bitis', nesil='525. NESİL', alt='tepsiyle 50 nesil', cay=1)
N = dict(nesil='825. NESİL', alt='tepsiyle 350 nesil', cay=1); cek(e(6), e(6, 1.7), [['cson', 0, SR]], .25, 1, 'on', **N); cek(e(6, 1.7), e(6, 3.0), [['cson', 0, SR]], 1.95, 1, 'yan', **N); cek(e(6, 3.0), e(7), [['cson', 0, SR]], 3.25, 1, 'bitis', sonuc=[1.25, '4,5 SANİYE · ÖĞRENDİ', 31], **N)
N['alt'] = 'ağır çekim'; cek(e(7), e(7, 3.2), [['cson', 0, SR]], 1.35, .28, 'yan', tekrar=1, **N); cek(e(7, 3.2), e(8), [['cson', 0, SR]], 2.05, .28, 'on', tekrar=1, **N); cek(e(8), e(9), [['cson', 0, SR]], 2.8, .2, 'tepsi', tekrar=1, **N)
cek(e(9), e(9, 1.75), [['cson', 0, SR]], 1.5, .05, 'yan', cay=1, sonuc=[.1, 'ÇEVİRMEK YASAK', 40], canli=0); cek(e(9, 1.75), e(10), [['z50', 0, MV]], max(0, D['z50']['dus']-1.5), 1, 'yan', nesil='875. NESİL', alt='çevirmek yasak', cay=1)
N = dict(nesil='1225. NESİL', alt='çevirmek yasak', cay=1); cek(e(10), e(10, 2.4), [['zson', 0, MV]], .3, 1, 'yan', **N); cek(e(10, 2.4), e(11), [['zson', 0, MV]], 2.7, 1, 'on', **N)
F = [['cson', -.8, SR], ['zson', .8, MV]]; f0 = e(12)+.1-4.62; g0 = f0  # sarı, "Sarı kazandı" derken çizgiyi geçer
cek(e(11), g0, F, 0, .02, 'ikarka', cay=1, sonuc=[.1, 'BÜYÜK FİNAL', 44]); cek(g0, g0+1.7, F, 0, 1, 'ikarka', cay=1); cek(g0+1.7, g0+3.1, F, 1.7, 1, 'ikon', cay=1); cek(g0+3.1, g0+5.45, F, 3.1, 1, 'ikbit', cay=1)
cek(g0+5.45, son, F, 4.2, .16, 'ikon', cay=1, tekrar=1, sonuc=[.2, 'SARI MI, MAVİ Mİ?', 38])
J.update(sure=son, zaman=[[0, 0], [son, son]], cekim=C, bas=b, anlat=b)
Y = {0: ['Yapay zekaya çay taşımayı öğretiyoruz.'], 1: ['Altı bardak çay, on metre yol.', 'Yalnız henüz yürümeyi bilmiyor.'], 2: ['Birinci nesil yerde!', 'Yüzüncü nesil, o da yerde!'], 3: ['475. nesil koşuyor!', 'Verin eline tepsiyi!'], 4: ['Ah! Çaylar kaldırımda!'], 5: ['50 nesil sonra vardı!', 'Çayın üçte ikisi yolda kaldı.'], 6: ['825. nesil!', '4,5 saniyede bitirdi.', 'Çaylar bardakta. Öğrendi!'], 7: ['Bir dakika, tekrarı görelim.', 'Tepsiyi başının üstünden çeviriyor!', 'Bunu ona kimse öğretmedi.'], 8: ['Tepsi hızlı dönünce', 'çay bardağın dibine yapışıyor.'], 9: ['Ben de çevirmeyi yasakladım.', 'Tepsi yan yatarsa tur bitti!'], 10: ['400 nesil daha çalıştı.', 'Sakin sakin koşuyor, tek damla yok!'], 11: ['Ve büyük final!', 'Sarı hızlı, 8 koşunun birinde döküyor.', 'Mavi yavaş, ama sağlam!'], 12: ['Sarı kazandı!', 'Siz çayı hangisinden istersiniz?']}
J['yazi'] = []
for i, s in Y.items():
    w = np.cumsum([0]+[len(x)+6 for x in s]); w = w/w[-1]*(A[i]+.1); J['yazi'] += [[round(b[i]+w[j], 2), round(b[i]+w[j+1], 2), x] for j, x in enumerate(s)]
for c in C:  # sesler görüntüdeki koşunun kendisinden: ayak yere değince, düşünce, tepsi dönünce
    if c['hiz'] < .15: continue
    for ad, y0, no in c['kos']:
        r = D[ad]; x = np.frombuffer(base64.b64decode(r['veri']), '<i2').reshape(r['k'], r['n'], 7); T = lambda k: c['v'][0]+(k*.03-c['s0'])/c['hiz']; pan = y0*.5; g = .5 if c['hiz'] < .5 else 1
        for f in (10, 13):
            z = x[:, f, 2]/2000; z = z-np.percentile(z, 10); on = z < .03; [O.append([round(T(k), 3), 'a', g, pan]) for k in np.where(on[1:] & ~on[:-1])[0] if c['v'][0] < T(k) < c['v'][1]-.03]
        kz = x[:, 0, 2]/2000; d = np.where(kz < .5)[0]
        if len(d) and c['v'][0] < T(d[0]) < c['v'][1]: O += [[round(T(d[0]), 3), 'd', 1, pan], [round(T(d[0])+.12, 3), 'of', 1, 0]]+([[round(T(d[0])+.1, 3), 'kir', 1, pan]] if r['n'] > 14 else [])
        if r['n'] > 14:
            q = x[:, 14, 3:]/32767; up = 1-2*(q[:, 1]**2+q[:, 2]**2); [O.append([round(T(k)-.1, 3), 'w', g, pan]) for k in np.where((up[1:] < 0) & (up[:-1] >= 0))[0] if c['v'][0] < T(k) < c['v'][1]]; [O.append([round(u, 3), 's', .8*g, pan]) for u in np.arange(c['v'][0]+.1, c['v'][1]-.1, .21)]
O += [[.02, 'jen', 1, 0], [e(6, 3.0)+1.2, 'tez', 1, 0], [e(7)-.4, 'geri', 1, 0], [e(9)+.05, 'duduk', 1, 0], [e(10, 4.0), 'tez', .6, 0], [e(11), 'jen', .8, 0], [round(g0, 2), 'duduk', 1, 0], [e(12)-.1, 'tez', 1.2, 0], [e(5, m)+1, 'tez', .4, 0]]
J['ses_olay'] = sorted([max(0, o[0]), *o[1:]] for o in O); J['davul'] = [[e(3), e(4)-.8], [e(6), e(7)-.6], [e(10), e(11)-.2], [round(g0, 2), e(12, 1.6)]]
json.dump(J, open(P, 'w', encoding='utf8'), ensure_ascii=False); print('süre', son, 'çekim', len(C), 'olay', len(O), 'başlar', b, 'final', round(g0, 2)); print([c['v'] for c in C if c['v'][1]-c['v'][0] < .4])
