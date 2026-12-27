"""python olc.py <e.npz> : nesil nesil 1000 atışlık sınav; çocuk ne yapıyor"""
import sys, numpy as np, egit as E
z = np.load(sys.argv[1]); g = list(z['g']); 
def sinav(n, tur, kac=False, falso=1., sekme=1., m=1000, tohum=77, iz=False, nA=None):
    i = g.index(n); return E.oyna(z['A'][g.index(nA) if nA else i][None], tur, np.random.default_rng(tohum), m, z['C'][i][None] if kac else None, iz=iz, falso=falso, sekme=sekme)
if __name__ == '__main__':
    for n in (0, 1, 5, 10, 20, 40, 80): o = sinav(n, 'A'); print(n, 'A', round(o['vur'].mean()*100, 1), 'sekmeli', round((o['sek'] > 0)[o['vur']].mean()*100) if o['vur'].any() else '-')
    for n in (80, 90, 100, 120, 160, 200, 240, 300): o = sinav(n, 'B'); print(n, 'B', round(o['vur'].mean()*100, 1), 'sekme ort', round(o['sek'][o['vur']].mean(), 2) if o['vur'].any() else '-', 'hız', o['hz'].mean().round(1), 'falso', np.abs(o['don']).mean().round(2))
    for n in (310, 320, 330, 340, 360, 380, 400, 450):
        o = sinav(n, 'B', True, iz=True); K = o['iz'][0]; c0, c1 = K[:, 0, 3:5], K[:, -1, 3:5]; y = np.linalg.norm(np.diff(K[:, :, 3:5], axis=1), axis=-1).sum(1); d = sinav(n, 'B'); print(n, 'C', round(o['vur'].mean()*100, 1), 'kaçmasa', round(d['vur'].mean()*100, 1), 'sekme', round(o['sek'][o['vur']].mean(), 2) if o['vur'].any() else '-', 'çocuk yolu', y.mean().round(1), 'son yer', c1.mean(0).round(1), c1.std(0).round(1))
