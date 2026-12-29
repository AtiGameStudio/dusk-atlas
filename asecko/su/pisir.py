"""python asecko/su/pisir.py <deney npz> : video çekimleri → iso/sahneler/as_su_veri.json. Tek çekimler en iyi beynin, kalabalık çekimler nesilden, ortalaması bütün kalabalığınkine en yakın 40 beynin kaydı."""
import sys, os, json, numpy as np; K = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, K); import sim
D = np.load(sys.argv[1]); BAR, SUR = (11., 6.6), (22., 11.); r = np.random.default_rng(5); Z = np.random.default_rng(777).normal(0, .06, (20, 2)); C = {}
def kare(g, z, kap):
    ic, yu, ye, ca, yk, t, Kk, Dd = sim.dene(g, z, True, *kap); F = []
    for i in range(0, sim.T, 2): d = Dd[i][Dd[i][:, 2] > 0]; F.append([*[round(float(v), 3) for v in Kk[i, :9]], [int(round(float(v) * m)) for q in d for v, m in zip(q, (10, 10, 100))]])
    return dict(ic=round(100 * ic), yuz=round(100 * yu), yer=round(100 * ye), f=F)
def tek(ad, g, kap, hedef=None):   # aynı beynin 20 denemesinden ortalamasına en yakın olanı: abartılı deneme seçilmez
    R = np.array([sim.dene(g, z, False, *kap)[:3] for z in Z]); o = R.mean(0); i = int(np.argmin(((R - o) ** 2).sum(1))); C[ad] = dict(kap=kap, L=[kare(g, Z[i], kap)], ort=[round(100 * float(v)) for v in o]); print(ad, 'ortalama', C[ad]['ort'], 'gösterilen', C[ad]['L'][0]['ic'], C[ad]['L'][0]['yuz'], C[ad]['L'][0]['yer'])
def halk(ad, q, kap):
    N = D[f's{q}']; R = sim.halk(N, Z[:5], 0., False, *kap); T0 = sim.halk(N, Z[:1], 0., False, *kap)[:, 1:4]; o = R[:, 1:4].mean(0); ix = min((r.choice(len(N), 40, replace=False) for _ in range(400)), key=lambda q: abs(T0[q].mean(0) - o).max()); C[ad] = dict(kap=kap, nesil=q, L=[kare(N[i], Z[0], kap) for i in ix], ort=[round(100 * float(v)) for v in R[:, 1:4].mean(0)]); print(ad, q, C[ad]['ort'], '40 kişilik örnek', [round(np.mean([l[k] for l in C[ad]['L']])) for k in ('ic', 'yuz', 'yer')])
en = D['en']; halk('n1', 1, BAR); halk('n40', 40, BAR); halk('n41', 41, BAR); halk('n60', 60, BAR); tek('usta', en, BAR); tek('surahi', en, SUR); halk('n160', 160, SUR); halk('unut', 160, BAR)
M = D['s160']; b = sim.halk(M, Z, 0., False, *SUR); g2 = M[int(np.argmax(b[:, 1]))]; tek('surahi_usta', g2, SUR); tek('unut_tek', g2, BAR)
y = f'{K}/../../iso/sahneler/as_su_veri.json'; json.dump(C, open(y, 'w'), separators=(',', ':')); print(round(os.path.getsize(y) / 1e6, 1), 'MB')
