"""Üç perde: 40 nesil "bardağı boşalt" → 80 nesil "içtiğin su" → aynı beyinlere sürahi (22x11 cm), 40 nesil. python asecko/su/deney.py <tohum> <çıktı.npz>"""
import sys, os, numpy as np, numba as nb, sim
nb.set_num_threads(int(os.environ.get('IP', 1))); t = int(sys.argv[1]); SUR = (22., 11.); sk = tuple(range(1, 6)) + (10, 20, 30, 40, 41, 42, 43, 45, 50, 60, 80, 100, 120, 121, 122, 123, 125, 130, 140, 160)
E1, H1, S1, N = sim.egit(t, 40, 0., bos=True, sakla=sk); E2, H2, S2, N = sim.egit(t + 50, 80, .3, N=N, q0=40, sakla=sk)
Z = np.random.default_rng(777).normal(0, .06, (20, 2)); a = sim.halk(N, Z, .3, False); b = sim.halk(N, Z, .3, False, *SUR); en = int(np.argmax(a[:, 1]))
E3, H3, S3, M = sim.egit(t + 90, 40, .3, N=N, q0=120, kap=SUR, sakla=sk); c = sim.halk(M, Z, .3, False, *SUR); d = sim.halk(M, Z, .3, False); E = np.concatenate([E1, E2, E3])
for e in E:
    if e[0] in sk: print(f'n{int(e[0])} içti %{100*e[2]:.1f} yüz %{100*e[3]:.0f} yer %{100*e[4]:.0f} içen/1000 {1000*e[6]:.0f} | en iyi içti %{100*e[8]:.0f} yüz %{100*e[9]:.0f}')
for ad, r in (('bardak ustası, bardak', a), ('bardak ustası, SÜRAHİ', b), ('sürahi ustası, sürahi', c), ('sürahi ustası, bardak', d)): print(f'{ad}: içti %{100*r[:,1].mean():.1f} yüz %{100*r[:,2].mean():.0f} yer %{100*r[:,3].mean():.0f} vur {r[:,4].mean():.2f} yarıdan çok içen %{100*r[:,5].mean():.0f}')
print('en iyi', en, 'bardak', a[en].round(2), 'sürahi', b[en].round(2)); np.savez_compressed(sys.argv[2], E=E, en=N[en], **{f's{q}': v for S in (S1, S2, S3) for q, v in S.items()})
