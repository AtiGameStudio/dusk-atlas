"""python asecko/kazi/pisir.py <kart klasörü> <ag.pt> [anlatım klasörü] : videodaki kartlar, kazıma çizgileri ve ağın her andaki gerçek tahmini → as_kazi.json"""
import sys, os, json, numpy as np, torch, torch.nn.functional as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); AR = sys.argv; sys.argv = AR[:2]; import egit as E
Z = torch.load(AR[2], weights_only=False); A = Z['ad']; G = {}
def ag(n):
    if n not in G: g = E.ag(); g.load_state_dict(Z['an'][n]); G[n] = g
    return G[n]
def yol(tur, seed):  # kazıma: 0..1 alanında noktalar
    r = np.random.default_rng(seed)
    if tur == 'zikzak': n = 15; return [[(.07 if i % 2 == 0 else .93)+r.uniform(-.03, .03), .06+.88*i/(n-1)] for i in range(n)]
    if tur == 'alttan': n = 15; return [[(.07 if i % 2 == 0 else .93)+r.uniform(-.03, .03), .94-.88*i/(n-1)] for i in range(n)]
    if tur == 'yan': n = 15; return [[.06+.88*i/(n-1), (.07 if i % 2 == 0 else .93)+r.uniform(-.03, .03)] for i in range(n)]
    if tur == 'sarmal': n = 90; return [[.5+(.47-.44*i/n)*np.cos(i*.42), .5+(.47-.44*i/n)*np.sin(i*.42)] for i in range(n)]
KAL = 3.3/48  # yarı genişlik
def maske(P, u):  # yolun u oranı kazınmış
    P = np.array(P)*48; L = np.linalg.norm(np.diff(P, axis=0), axis=1); K = np.concatenate([[0], np.cumsum(L)]); s = u*K[-1]; m = np.zeros((48, 48), bool); y, x = np.mgrid[0:48, 0:48]
    for i in range(len(L)):
        if K[i] >= s: break
        a = P[i]; b = a+(P[i+1]-a)*min(1, (s-K[i])/L[i]); d = b-a; q = np.clip(((x-a[0])*d[0]+(y-a[1])*d[1])/(d@d+1e-6), 0, 1); m |= (x-a[0]-q*d[0])**2+(y-a[1]-q*d[1])**2 < (KAL*48)**2
    return m
def dene(ad, i, tur, n, seed=1, adim=60):
    k = A.index(ad); P = yol(tur, seed); M = np.stack([maske(P, u) for u in np.linspace(0, 1, adim+1)]).astype('f4'); x = E.Xt[k, i][None].repeat(adim+1, 1, 1, 1)
    with torch.no_grad(): p = F.softmax(ag(n)(E.gir(x, torch.from_numpy(M))), 1).numpy()
    return dict(ad=ad, tohum=k*100003+i*7919+17, yol=[[round(float(a), 3), round(float(b), 3)] for a, b in P], alan=[round(float(q), 3) for q in M.mean((1, 2))], tah=[[A[int(q.argmax())], int(round(float(q.max())*100))] for q in p])
if __name__ == '__main__' and len(AR) < 4:
    son = max(Z['an'])
    for ad in A[:12]+['tavuk']:
        for tur in ('zikzak', 'alttan', 'yan', 'sarmal'):
            o = dene(ad, 350, tur, son); s = []; [s.append(f"{int(o['alan'][j]*100)}:{t[0]}{t[1]}") for j, t in enumerate(o['tah']) if j and (j == 60 or t[0] != o['tah'][j-1][0])]; print(ad, tur, *s)
    for n in (0, 320, 1280): o = dene('simit', 350, 'zikzak', n); print(n, [o['tah'][j] for j in range(0, 61, 10)])
if __name__ == '__main__' and len(AR) > 3:
    P = 'iso/sahneler/as_kazi.json'; J = json.load(open(P, encoding='utf8')); D = json.load(open(AR[3]+'/as_kazi.json')); son_ = max(Z['an']); b = []; C = []; O = []; SN = 4.6; t = .25; R = lambda q: round(float(q), 2)
    ara = [.15, .25, .3, .2, SN+2.0, SN+2.0, SN+.35, .3, .3, .3, 1.0]; ara[4] = SN+2.05-D[4]+1.0; ara[5] = SN+2.05-D[5]+1.0; ara[6] = SN+.3
    for d, a in zip(D, ara): b.append(R(t)); t += d+a
    son = R(t); gor = lambda n: f'{n:,} KART GÖRDÜ'.replace(',', '.')
    def kart(v0, v1, ad, tur, n, k0, k1, i=350, **k): o = dene(ad, i, tur, n); C.append(dict(v=[R(v0), R(v1)], **o, k0=R(k0), k1=R(k1), gor=gor(n) if n else 'HİÇ KART GÖRMEDİ', **k)); O.append([R(k0), 'kazi', R(k1-k0)]); return C[-1]
    q = kart(0, b[2]-.1, 'simit', 'zikzak', 0, .7, b[1]+D[1]*.62, alt='12 EŞYADAN BİRİ ÇIKAR'); 
    q2 = kart(b[2]-.1, b[3]-.05, 'simit', 'zikzak', 1280, b[2]-.1-3, b[2], alt='12 EŞYADAN BİRİ ÇIKAR', devam=1); O.pop()
    q2['bil'] = [[R(b[2]+D[2]*.6), 'SİMİT O!', '#c8202c']]; q['bil'] = [[R(b[1]+D[1]*.95), 'SİMİT O!', '#c8202c']]
    L = [[a, A.index(a)*100003+(341+j)*7919+17] for j, a in enumerate(A[:12])]
    q = kart(b[3]-.05, b[4]-.1, 'simit', 'zikzak', son_, b[3]-4, b[3]-1, alt='12 EŞYADAN BİRİ ÇIKAR', devam=1, liste=.9, on2=L); O.pop(); [O.append([R(b[3]+.95+j*.12), 'kart']) for j in range(12)]
    for no, (ad, tur) in enumerate([('karpuz', 'zikzak'), ('balık', 'alttan')]):
        z = 4+no; k0 = b[z]+D[z]+1.0-.55; o = kart(b[z]-.1, b[z+1]-.1, ad, tur, son_, k0, k0+SN, geri=1); j = next(j for j in range(61) if all(x[0] == ad and x[1] >= 90 for x in o['tah'][j:])); tb = R(k0+SN*j/60); o['bil'] = [[tb, 'YAPAY ZEKA BİLDİ', '#1f8a4c', 1165]]; O += [[tb, 'bil'], [R(k0-1.5), 'tik'], [R(k0-1), 'tik'], [R(k0-.5), 'tik']]; print(ad, 'bildi', tb, 'kazınan', o['alan'][j])
    k0 = b[6]+D[6]*.45; o = kart(b[6]-.1, b[8]-.1, 'tavuk', 'alttan', son_, k0, b[7]+.1); o['alt'] = 'BU KARTI HİÇ GÖRMEDİ'; O.append([R(b[7]+.15), 'yanlis']); o['bil'] = [[R(b[7]+D[7]*.55), 'KEDİ DEĞİL, TAVUK', '#c8202c']]
    with torch.no_grad(): p = F.softmax(ag(son_)(E.gir(E.Xt[12], torch.ones(E.N, 48, 48))), 1).numpy(); w = p.argmax(1); print('400 tavuk', {A[k]: int((w == k).sum()) for k in range(12) if (w == k).any()}, 'son kart', o['tah'][-1])
    iz = [[12*100003+i*7919+17, A[int(w[i])]] for i in range(20)]; print([x[1] for x in iz]); C.append(dict(v=[R(b[8]-.1), R(b[9]-.1)], izgara=iz, ad_=.09, damga=[2.2, '400 TAVUK: 333 KEDİ'])); [O.append([R(b[8]-.1+j*.09), 'kart']) for j in range(20)]; O.append([R(b[8]+2.1), 'damga'])
    C.append(dict(v=[R(b[9]-.1), R(b[10]-.1)], **{k: o[k] for k in ('ad', 'tohum', 'yol', 'tah', 'gor')}, k0=0, k1=1, devam=1, liste=.3, on2=L, alt='BU KARTI HİÇ GÖRMEDİ')); C.append(dict(v=[R(b[10]-.1), son], **{k: o[k] for k in ('ad', 'tohum', 'yol', 'tah', 'gor')}, k0=0, k1=1, bil=[[b[10]+.5, 'SKORUNU YAZ', '#1c5fa8']], alt='BU KARTI HİÇ GÖRMEDİ'))
    for c in C: [O.append([x[0], 'damga']) for x in c.get('bil', [])]
    Y = [['Kim önce bilecek?', 'Sen mi, yapay zeka mı?'], ['Bu yapay zeka daha tek kart görmedi.', 'Simide “nazar boncuğu” diyor.'], ['Bin kart sonra… kaktüs.'], ['96.000 karta baktı, 12 eşya öğrendi.', 'Şimdi yarışalım!'], ['1. kart!'], ['2. kart!'], ['3. kart.', 'Ama bunu ona hiç öğretmedim.'], ['Kedi! Hem de %99 emin!'], ['400 tavuk gösterdim,', '333’üne kedi dedi.'], ['Bildiği 12 cevap var,', '“bilmiyorum” diye bir cevap yok.'], ['Sen kaç kartta ondan önce bildin?']]; yz = []
    for i, s in enumerate(Y): w = np.cumsum([0]+[len(x)+5 for x in s]); w = w/w[-1]*(D[i]+.1); yz += [[R(b[i]+w[j]), R(b[i]+w[j+1]), x] for j, x in enumerate(s)]
    for z in (4, 5): k0 = b[z]+D[z]+.45; yz.append([R(k0), R(k0+SN*.8), 'Bilince söyle!'])
    J.update(sure=son, zaman=[[0, 0], [son, son]], anlat=b, bas=b, kart=C, yazi=yz, ses_olay=sorted(O)); json.dump(J, open(P, 'w', encoding='utf8'), ensure_ascii=False); print('süre', son, b)
