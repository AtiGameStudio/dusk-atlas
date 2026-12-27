"""python asecko/terlik/pisir.py <e1.npz> [anlatım klasörü] : atış yörüngeleri + kurgu → as_anne_veri.json, as_anne.json"""
import sys, os, json, base64, numpy as np
sys.argv, AR = ['olc', sys.argv[1]], sys.argv; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import olc, egit as E
P = 'iso/sahneler/as_anne.json'; J = json.load(open(P, encoding='utf8')); V = {}; B = {}
def al(ad, n, tur, kac=False, m=24, tohum=5, **k):
    o = olc.sinav(n, tur, kac, m=m, tohum=tohum, iz=True, **k); x = np.clip(np.round(o['iz'][0]*1000), -32767, 32767); x[..., 6:] = o['iz'][0][..., 6:]*1000; V[ad] = dict(n=m, k=E.N, hz=1/E.DT, veri=base64.b64encode(x.astype('<i2').tobytes()).decode()); B[ad] = dict(vur=np.where(o['vur'][0])[0], iska=np.where(~o['vur'][0])[0], sek=o['sek'][0], x=o['iz'][0], z=o['zaman'][0]); print(ad, 'vuran', len(B[ad]['vur']), '/', m, 'sekme', B[ad]['sek'].astype(int))
al('a1', 1, 'A'); al('a20', 20, 'A'); al('b80', 80, 'B'); al('b300', 300, 'B'); al('c310', 310, 'B', True); al('c400', 400, 'B', True); al('d400', 400, 'B', False)
json.dump(V, open('iso/sahneler/as_anne_veri.json', 'w'))
if len(AR) > 2:
    A = json.load(open(AR[2]+'/as_anne.json')); b = []; t = .3
    for a in A: b.append(round(t, 2)); t += a+.14
    son = round(t+.5, 2); C = []; e = lambda i, d=0: round((b[i] if i else 0)+d, 2)
    def c(v0, v1, iz, i, **k):
        if i == 'hep': k['hiz'] = max(.5, 1.6/((v1-v0)-k.get('bek', 0)-.75))
        C.append(dict(v=[round(v0, 2), round(v1, 2)], iz=iz, i=[int(q) for q in i] if isinstance(i, (list, np.ndarray)) else i if i == 'hep' else int(i), **k))
    uz = lambda ad, tek=1: next(i for i in B[ad]['vur'] if B[ad]['sek'][i] >= tek and B[ad]['x'][i, 0, 3] > 2.2) if tek else B[ad]['vur'][0]
    s2 = lambda ad: next(i for i in B[ad]['vur'] if (B[ad]['x'][i, :, 6][:max(1, int(B[ad]['z'][i]/E.DT))].max() >= 2))
    c(0, e(1), 'b300', uz('b300'), bek=1.6, hiz=.55, elde=1, sema=[[.9, 4.2, 1.5, 3.9, 'SİLAH: TERLİK', 'm'], [2.0, 4.6, 1.5, 4.35, 'HEDEF: ÇOCUK', 'k']], sade=1)
    c(e(1), e(2), 'a20', B['a20']['vur'][1], bek=2.6, hiz=.35, elde=1, sade=1, sema=[[.3, 4.6, 1.5, 4.2, '1. NİŞAN', 'm'], [.9, 4.6, 1.5, 3.7, '2. GÜÇ', 'm'], [1.5, 4.6, 1.5, 3.2, '3. FALSO', 'm'], [2.9, 6, 1.5, 2.2, 'VURURSA + PUAN', 'y'], [3.4, 6, 1.5, 1.7, 'ISKA: PUAN YOK', 'k']])
    c(e(2), e(3), 'a1', [B['a1']['iska'][0], B['a1']['iska'][1], B['a1']['vur'][0]], hiz=1.5, kis=.62, nesil=1, oran=34)
    c(e(3), e(4), 'a20', 'hep', hiz=.45, bek=.2, nesil=20, oran=99, say=1)
    m = b[4]+A[4]*.55; c(e(4), m, 'b80', B['b80']['iska'][0], kac=m-b[4]-.1, bek=99, elde=1, nesil=80, oran=99, sade=1, sonuc=[.5, 'HEDEF\nKÖŞEYİ DÖNDÜ', 'k']); c(m, e(5), 'b80', 'hep', hiz=.8, nesil=80, oran=8, say=1)
    c(e(5), e(6), 'b80', B['b80']['iska'][1], hiz=.38, bek=.2, elde=1, nesil=90, oran=18, sema=[[1.9, 5, 1.5, 3.9, 'DUVARDAN SEKTİR', 'a']])
    m = b[6]+A[6]*.52; c(e(6), m, 'b300', uz('b300'), hiz=.62, bek=.05, elde=1, nesil=300, oran=88); c(m, e(7), 'b300', 'hep', hiz=.6, nesil=300, oran=88, say=1)
    m = b[7]+A[7]*.45; ck = max(B['c310']['iska'], key=lambda i: np.hypot(*(B['c310']['x'][i, -1, 3:5]-B['c310']['x'][i, 0, 3:5]))); c(e(7), m, 'd400', B['d400']['iska'][0], bek=99, elde=1, nesil=300, sade=1, sonuc=[.3, 'ÇOCUK DA\nÖĞRENİYOR', 'k']); c(m, e(8), 'c310', ck, hiz=.4, bek=.25, elde=1, nesil=310, oran=12)
    m = b[8]+A[8]*.33; m2 = b[8]+A[8]*.76; c(e(8), m, 'c400', 'hep', nesil=400, sema=[[.5, 3, 1.5, 3.4, 'HEP AYNI KÖŞE', 'k']]); c(m, m2, 'c400', s2('c400'), hiz=.52, bek=.1, elde=1, nesil=400, oran=100); c(m2, e(9), 'c400', 'hep', hiz=1.1, nesil=400, oran=100, say=1)
    c(e(9), e(10), 'd400', 'hep', hiz=.5, bek=1.2, nesil=400, oran=6, say=1, sema=[[.2, 2.6, 1.5, 3.9, 'ÇOCUK KAÇMASAYDI', 'a']])
    c(e(10), e(11), 'c400', s2('c400'), bek=99, sade=1, evler=[1, 1, 0, 2, 0, 0, 1, 1], ev0=.5); c(e(11), son, 'b300', uz('b300'), bek=99, elde=1, sade=1, sonuc=[.1, 'SİZİN EVDE\nKİM KAZANIR?'])
    Y = [['Anne Savunma Sistemi devrede.', 'Silah: terlik. Hedef: çocuk.'], ['Nişanı, gücü ve falsoyu kendi seçiyor.', 'Vurursa puan alıyor.'], ['1. nesil. Üç atıştan ikisi ıska.'], ['20. nesil: %99.', 'Koridorda kurtuluş yok.'], ['Dikkat! Hedef köşeyi döndü!', 'İsabet %8’e düştü.'], ['Terlik köşeyi dönemez.', 'Ama duvardan sekebilir.'], ['300. nesil. Duvardan sektirip', '%88 vuruyor!'], ['Sonra çocuğa da öğrenme hakkı verdim.', 'En dipteki köşeye kaçmayı öğrendi.'], ['Ama hep aynı köşeye kaçtı.', 'Anne ezberledi: iki duvar, bir çocuk.', 'İsabet %100!'], ['İşin komiği, hiç kaçmasaydı', 'terliklerin çoğu boşa gidecekti.'], ['Eğitimi 8 evde tekrarladım.', '4’ünde anne kazandı, 3’ünde çocuk.', 'Birinde kazanan yok.'], ['Sizin evde kim kazanırdı?']]
    yz = []
    for i, s in enumerate(Y):
        w = np.cumsum([0]+[len(x)+5 for x in s]); w = w/w[-1]*(A[i]+.1); yz += [[round(b[i]+w[j], 2), round(b[i]+w[j+1], 2), x] for j, x in enumerate(s)]
    O = []
    for q in C:
        hz = q.get('hiz', 1); bk = q.get('bek', 0); D = q['v'][1]-q['v'][0]; X = B[q['iz']]['x']; L = q['i'] if isinstance(q['i'], list) else [q['i']]
        if hz < 1e-3 or bk > 90: continue
        if q['i'] == 'hep':
            for i in range(24):
                T = q['v'][0]+bk+B[q['iz']]['z'][i]/hz if i in B[q['iz']]['vur'] else 1e9
                if i % 4 == 0: O.append([q['v'][0]+bk+i*.012, 'firlat', .5, (i % 3-1)*.4])
                if T < q['v'][1]: O.append([T, 'sap', .4, .3])
            continue
        sr = E.N*E.DT/hz*q.get('kis', 1)
        for n, i in enumerate(L):
            t0 = q['v'][0]+bk+n*sr; son_ = min(q['v'][1], t0+sr); O.append([t0, 'firlat', 1, -.3]); vz = B[q['iz']]['z'][i]
            for k in np.where(np.diff(X[i, :, 6]) > 0)[0]:
                T = t0+k*E.DT/hz
                if T < son_ and not (vz == vz and k*E.DT > vz): O.append([T, 'duvar', .8, float(np.clip(X[i, k, 0]/7, -1, 1))])
            if vz == vz and t0+vz/hz < son_: O.append([t0+vz/hz, 'sap', 1, .3])
            elif t0+sr*.95 < q['v'][1]: O.append([t0+sr*.93, 'iska', .7, 0])
    J.update(sure=son, zaman=[[0, 0], [son, son]], anlat=b, bas=b, cekim=C, yazi=yz, ses_olay=sorted([round(float(o[0]), 3), *o[1:]] for o in O), alarm=[round(b[4], 2), round(b[4]+A[4]*.5, 2)]); json.dump(J, open(P, 'w', encoding='utf8'), ensure_ascii=False); print('süre', son, b, len(O))
