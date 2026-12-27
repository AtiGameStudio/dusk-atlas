"""python pisir.py <anlatım klasörü> <kayit.json> → iso/sahneler/as_baklava.json"""
import json, sys
p = 'iso/sahneler/as_baklava.json'; J = json.load(open(p, encoding='utf8')); A = json.load(open(sys.argv[1]+'/as_baklava.json')); K = json.load(open(sys.argv[2]))
ara = [.35, .3, .3, .5, .4, 2.3, 3.0, .35, 1.9, .5, 1.5, 3.2]; t = .5; bas = []
for a, b in zip(A, ara): bas.append(round(t, 2)); t += a+b
sure = round(t, 2); son = lambda i: bas[i+1]-.12 if i+1 < len(bas) else sure
def oyna(m, t0, ad=1.45):
    O = []
    for i, (h, g, c, y, *_) in enumerate(m):
        T = t0+i*ad; 
        if h == 2: O.append([T, 'h', 'ye', 'bana!']); break
        if h == 1: O.append([T, 'h', 'isr', 'buyur!' if i == 0 else 'vallahi al!'])
        if g == 2: O.append([T+.5, 'g', 'al', 'eh, madem']); break
        if g == 1: O.append([T+.42, 'g', 'ret', 'yok, almayayım'])
        if c == 1:
            if y: O.append([T+.85, 'c', 'yak', 'hop!'])
            else: O.append([T+.85, 'c', 'kap']); break
    return [[round(o[0], 2), *o[1:]] for o in O]
bul = lambda ad, f: next(m for m in K[ad]['ornek'] if f(m)); or_ = lambda ad: K[ad]['oran']['kim'][:3]
g1 = bul('g1', lambda m: m[0][0] == 2); g21 = bul('g21', lambda m: len(m) == 2 and m[0][0] == 1 and m[0][1] == 0 and m[0][2] == 1 and m[1][0] == 1 and m[1][1] == 2)
kap = [m for m in K['nazli']['ornek'] if len(m) == 1 and m[0][:3] == [1, 1, 1] and not m[0][3]][:3]
S = [dict(v=[0, son(0)], olay=[[1.6, 'h', 'uzan'], [2.4, 'c', 'uzan']]),
 dict(v=[son(0), son(1)], olay=[[bas[1]+.1, 'h', 'isr', 'buyur!'], [bas[1]+2.2, 'h', 'isr', 'vallahi al!']], tur=['h', 'Ev sahibi', 'Hospes insistens']),
 dict(v=[son(1), son(2)], olay=[[bas[2]+.4, 'g', 'uzan'], [bas[2]+2.3, 'g', 'uzan']], tur=['g', 'Misafir', 'Conviva recusans']),
 dict(v=[son(2), son(3)], olay=[[bas[3]+.5, 'c', 'uzan'], [bas[3]+2.1, 'c', 'yak', 'hop!']], tur=['c', 'Çocuk', 'Puer furtivus']),
 dict(v=[son(3), son(4)], olay=[[bas[4]+.8, 'h', 'uzan'], [bas[4]+1.9, 'g', 'uzan'], [bas[4]+3.0, 'c', 'uzan']]),
 dict(v=[son(4), son(5)], olay=oyna(g1, bas[5]+1.7), nesil='1. nesil', oran=or_('g1'), og=4.0),
 dict(v=[son(5), son(6)], olay=oyna(g21, bas[6]+1.3, 1.9), nesil='21. nesil', oran=or_('g21'), og=5.2),
 dict(v=[son(6), son(8)], izgara=1, ac=bas[8]+.2, olay=[]),
 dict(v=[son(8), son(9)+.0], olay=[[bas[9]-.25, 'h', 'isr', 'buyur!'], [bas[9]+.0, 'g', 'ret', 'yok, almayayım']]),
 dict(v=[son(9), son(10)], olay=oyna(kap[0], bas[10]+.1), oran=or_('nazli'), og=2.0),
 dict(v=[son(10), sure], olay=oyna(kap[1], bas[11]+.2))]
S[-1]['olay'] += [[round(bas[11]+3.3, 2), 'h', 'isr', 'buyur!'], [round(bas[11]+4.0, 2), 'g', 'ret', 'yok, almayayım']]
O10 = [.2513, .7267]; S[9]['oran'] = [.0055, .2650, .7295]
CO = {2, 5, 6, 10, 11, 13, 14, 16, 18, 20}; J['evler'] = ['c' if i+1 in CO else 'g' for i in range(24)]
Y = {0: ['Son dilim baklava.', 'Üç yapay zeka.'], 1: ['Israr ettikçe itibar kazanır.', 'Kendi yerse rezil olur.'], 2: ['İstiyor.', 'Ama ısrarsız uzanan ayıplanır.'], 3: ['Ayıpla işi yok.', 'Tek derdi yakalanmamak.'], 4: ['Ne yapacaklarını söylemedim.', 'İyi puan alan çoğalır: bir nesil.'], 5: ['Ev sahibi kendi yiyor.'], 6: ['Israr etmeyi öğrendi.', 'Misafir ikinciyi bekliyor.'], 7: ['24 ev, aynı eğitim baştan.'], 10: ['Bu 10 evde çocuk: %73'], 11: ['İki büyük konuşurken', 'kimse tabağa bakmıyor.']}
yz = []
for i, L in Y.items():
    a, b = bas[i], bas[i]+A[i]+.1; ek = {'y': 1410} if i in (1, 2, 3) else {'y': 1330} if i not in (7,) else {'y': 236}; n = len(L)
    for j, s in enumerate(L): yz.append([round(a+(b-a)*j/n, 2), round(a+(b-a)*(j+1)/n, 2), s, ek])
J.update(sure=sure, anlat=bas, sur=A, sahneler=S, yazi=yz, zaman=[[0, 0], [sure, sure]]); json.dump(J, open(p, 'w', encoding='utf8'), ensure_ascii=False, indent=1); print('süre', sure, bas)
