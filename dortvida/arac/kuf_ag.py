"""dv_kuf verisi: Tero ve ark. 2010 akış-uyum modeli (dD/dt = |Q|^g/(1+|Q|^g) - D) rastgele ağ üstünde. python dortvida/arac/kuf_ag.py [I0] [g]"""
import re, json, sys, numpy as np
from scipy.spatial import Delaunay
from scipy.sparse import coo_matrix, csc_matrix
from scipy.sparse.linalg import splu
I0 = float(sys.argv[1]) if len(sys.argv) > 1 else 2.0; g = float(sys.argv[2]) if len(sys.argv) > 2 else 1.8
js = open('iso/sahneler/dv_kuf.js', encoding='utf-8').read(); ne = r'\[(-?[\d.]+), ?(-?[\d.]+)\]'
S = [(float(a), float(b)) for a, b in re.findall(ne, js.split('SEHIR = {')[1].split('};')[0])]; K = [(float(a), float(b)) for a, b in re.findall(ne, js.split('KORFEZ = [')[1].split('];')[0])]
xy = lambda e, o: ((o - 138.5) / 2.42 * 100, 100 - (e - 34.93) / 1.9 * 100)
S = np.array([xy(*s) for s in S]); K = np.array([xy(*s) for s in K]); r = np.random.default_rng(8)
def ic(p):
    c = 0
    for a, b in zip(K, np.roll(K, -1, 0)):
        if (a[1] > p[1]) != (b[1] > p[1]) and p[0] < (b[0] - a[0]) * (p[1] - a[1]) / (b[1] - a[1]) + a[0]: c ^= 1
    return c
P = list(S)
for _ in range(60000):
    p = r.random(2) * 124 - 12
    if np.hypot(*(p - 50)) > 60 or ic(p): continue
    if min(np.hypot(*(np.array(P) - p).T)) > 2.7: P.append(p)
P = np.array(P); n = len(P); E = set()
for t in Delaunay(P).simplices:
    for a, b in ((0, 1), (1, 2), (0, 2)):
        i, j = sorted((t[a], t[b])); L = np.hypot(*(P[i] - P[j]))
        if L < 7 and not any(ic(P[i] * (1 - u) + P[j] * u) for u in (.25, .5, .75)): E.add((int(i), int(j)))
E = np.array(sorted(E)); L = np.hypot(*(P[E[:, 0]] - P[E[:, 1]]).T); m = len(E); D = r.random(m) * .5 + .5; dt = .02; NS = len(S); kay = []; T = 2600
w = 1 + 6 * (np.arange(NS) == 0) # Tokyo daha büyük kaynak
for t in range(T):
    c = D / L + 1e-7; i, j = E.T; A = coo_matrix((np.r_[-c, -c, c, c], (np.r_[i, j, i, j], np.r_[j, i, i, j])), (n, n)).tocsc()[1:, 1:]; lu = splu(A); Qm = 0; B = np.zeros((n - 1, 6)); 
    for q in range(6):
        a, b = r.choice(NS, 2, False, p=w / w.sum()); 
        if a: B[a - 1, q] += I0
        if b: B[b - 1, q] -= I0
    p = np.vstack([np.zeros(6), lu.solve(B)]); Q = np.abs(c[:, None] * (p[i] - p[j])) ** g; D += dt * ((Q / (1 + Q)).mean(1) - D)
    if t % 65 == 0 or t == T - 1: kay.append(D.copy())
kay = np.array(kay); s = kay[-1]; print('düğüm', n, 'kenar', m, 'kalan', (s > .03).sum(), 'uzunluk', round(L[s > .03].sum()), 'maks', s.max().round(2))
from scipy.sparse.csgraph import connected_components
k = s > .03; print('şehirleri taşıyan parça', len(set(connected_components(coo_matrix((np.ones(k.sum()), E[k].T), (n, n)))[1][:NS])))
KR = '0123456789abcdefghijklmnopqrstuvwxyz'; q = np.round(np.sqrt(kay / 1.0).clip(0, 1) * 35).astype(int)
json.dump({'p': np.round(P, 1).tolist(), 'e': E.tolist(), 'd': [''.join(KR[v] for v in x) for x in q]}, open('iso/sahneler/dv_kuf_ag.json', 'w'), separators=(',', ':'))
