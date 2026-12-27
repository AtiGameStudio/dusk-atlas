"""referans figürü (fizik yok) çizime verir: sahne ve figür denetimi. python ref_iz.py <çıktı.json>"""
import sys, json, numpy as np, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import halay_kos as K, halay_egit as E, halay_model as H
o = {}
for n in (1, 5):
    w = E.Dunya(n, 1); T = np.arange(0, 8, E.DT); q, dq, py, pz, ay, vy = E.ref(T); S = np.zeros((len(T), 1+w.nq+w.nv))
    for i in range(n): Q = S[:, 1+27*i:28+27*i]; Q[:, 1] = py+i*H.ARA; Q[:, 2] = pz; Q[:, 3] = 1; Q[:, 7:] = q
    o[f'ref{n}'] = K.iz(w, S)
json.dump({'iz': o, 'egri': {'tek': [[1, .5], [50, 2], [100, 5], [300, 14], [600, 16]]}}, open(sys.argv[1], 'w'))
