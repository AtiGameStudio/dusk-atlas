"""python asecko/hesap/pisir.py <anlatım klasörü> → as_hesap.json: iki sofranın gerçek ısrar eğrileri + anlatım zamanları"""
import json, os, sys, numpy as np; K0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, K0); import sim
Y = K0+'/../../iso/sahneler/as_hesap.json'; C = json.load(open(Y, encoding='utf8')); D = json.load(open(sys.argv[1]+'/as_hesap.json')); A = [sim.kos(.05, 1520, t)[0] for t in (1, 2, 3)]; B = [sim.kos(.8, 1520, t)[0] for t in (1, 2, 3)]
for ad, L, G in (('arkadaş', A, (0, 200, 400, 1500)), ('dünür', B, (0, 70, 200, 1500))): print(ad, {g: [round(float(h[g-1 if g else 0:g+10, 1].mean()), 2) for h in L] for g in G}, 'bölünen', [round(float(h[1450:, 3].mean()), 2) for h in L])
duz = lambda h: [round(float(h[max(0, g-3):g+4, 1].mean()), 2) for g in range(0, 1501, 10)]; C['ark'], C['dun'] = duz(A[0]), duz(B[0])
bek = {0: .5, 1: .4, 2: 2.6, 3: 1.9, 4: 1.7, 5: 1.4, 6: 1.0, 7: .5, 8: 2.0, 9: 1.5, 10: 1.6}; t = .1; T = []
for i, d in enumerate(D): T.append(round(t, 2)); t += d+bek.get(i, .3)
C.update(anlat=T, sur=D, sure=round(t+1.9, 2), fps=30, dikey=True)
# ısrar anları: [saniye, kim 0/1]; sayı o akşamın ortalaması
V = []; seri = lambda t0, t1, n: V.extend([[round(t0+(t1-t0)*(j+.5)/n, 2), j % 2] for j in range(n)])
C['mac'] = [[T[0]+2.6, T[1]-.1, 4], [T[2]+D[2]-1.6, T[3]-.2, 10], [T[3]+D[3]-.7, T[4]-.15, 6], [T[4]+D[4]-.1, T[5]-.2, 3], [T[8]+.5, T[9]-.1, 17], [T[9]+1.0, T[10]-.1, 20]]
for a, b, n in C['mac']: seri(a, b, n)
C['vur'] = V; C['zaman'] = [[0, 0], [C['sure']]*2]; C.pop('buyut', None); json.dump(C, open(Y, 'w', encoding='utf8'), ensure_ascii=False); print(C['sure'], T)
