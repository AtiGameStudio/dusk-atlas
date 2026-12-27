"""Videoda görünecek gerçek masalar ve oranlar. python kayit.py <çıktı.json>"""
import sys, json, collections, numpy as np; sys.path.insert(0, 'asecko/baklava'); import egit as B
def oran(P, seed, D=40): return B.nesil(P, np.random.default_rng(seed), D)[1]
def masa(P, seed, D=400): return B.nesil(P, np.random.default_rng(seed), D, iz=True)[1]['iz']
def evrim(t, G): return B.evrim(t, G-1)[0]
C = {}
for ad, t, G in (('g1', 1, 1), ('g21', 1, 21), ('nazsiz', 1, 110), ('nazli', 10, 110)):
    P = evrim(t, G); o = oran(P, 5); del o['iz']; M = masa(P, 6); s = collections.Counter(json.dumps([m[:3] for m in x]) for x in M); C[ad] = dict(oran=o, masa=[[ [m[:4] for m in json.loads(k)], v] for k, v in s.most_common(7)], ornek=M[:40]); print(ad, o); [print('   ', v, k) for k, v in s.most_common(5)]
json.dump(C, open(sys.argv[1], 'w'))
