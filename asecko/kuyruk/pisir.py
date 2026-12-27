"""python asecko/kuyruk/pisir.py <s3.json> <anlatım klasörü> → as_kuyruk.json (gerçek oyun izleri + zamanlar)"""
import json, os, sys, numpy as np; K0 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, K0); import sim
B = {k['q']: k for k in json.load(open(sys.argv[1]))}; D = json.load(open(sys.argv[2]+'/as_kuyruk.json')); Y = K0+'/../../iso/sahneler/as_kuyruk.json'; C = json.load(open(Y, encoding='utf8'))
def iz(a, b, iste, tohumlar=range(1, 400), alt=0):
    for t in tohumlar:
        k, y, _, yk, K = sim.oyna(np.array(B[a]['g'])[None], np.array(B[b]['k'])[None], np.random.default_rng(t), True)
        ys = np.argmax(K[:, 4] > 0) if y[0] else -1
        if iste(k[0], y[0], ys, K):
            n = min(len(K), ys+1) if y[0] else 170 if k[0] == 0 else int(np.argmax(K[:, 3] == K[-1, 3]))+12
            print(a, b, 'tohum', t, 'kazanç', k[0], 'yakalandı', y[0], 'süre', n/10); K = K[:n]
            return dict(ar=round(float(B[b]['k'][0]), 3), yak=bool(y[0]), kim=int(K[-1, 5]), K=[[round(float(q[0]), 2), round(float(q[1]), 2), round(float(min(1, q[2])), 2), int(q[3])] for q in K], y=[[round(float(v), 2) for v in q[6:16]] for q in K], b=[''.join(str(int(v)) for v in q[16:]) for q in K])
kalk = lambda K: (K[:, 16:] > 0).any(1).mean()
I = dict(acemi=iz(0, 0, lambda k, y, s, K: y and 25 < s < 60), acemi2=iz(0, 0, lambda k, y, s, K: y and 30 < s < 70, range(100, 400)), usta=iz(300, 300, lambda k, y, s, K: k == 9 and kalk(K) > .6), dip=iz(300, 340, lambda k, y, s, K: k == 0 and not y and kalk(K) == 0), vaz=iz(600, 600, lambda k, y, s, K: k == 0), geri=iz(300, 600, lambda k, y, s, K: k == 9))
C['oran'] = {str(q): sim.olc(np.array(B[q]['g']), np.array(B[q]['k'])) for q in (0, 300, 340, 600)}; C['oran']['geri'] = sim.olc(np.array(B[300]['g']), np.array(B[600]['k'])); C['ar'] = [[q, round(B[q]['k'][0], 2)] for q in range(300, 601, 20)]
for k, o in C['oran'].items(): print(k, o)
bek = {1: .1, 2: 1.3, 3: 1.3, 4: 3.2, 5: 1.0, 7: 1.0, 8: 1.3, 10: 1.0, 11: 1.2}; t = .1; A = []
for i, d in enumerate(D): A.append(round(t, 2)); t += d+bek.get(i, .3)
C.update(iz=I, anlat=A, sur=D, sure=round(t+1.3, 2), fps=30, dikey=True, buyut='yumusak'); C['zaman'] = [[0, 0], [C['sure']]*2]; json.dump(C, open(Y, 'w', encoding='utf8'), ensure_ascii=False); print(C['sure'], A)
