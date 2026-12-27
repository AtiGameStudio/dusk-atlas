"""Son baklava: ev sahibi, misafir, çocuk. Üç kalabalık birlikte evrilir. python egit.py <tohum> <nesil> [çıktı.json]
Tur sırası: ev sahibi {sus, ısrar, kendi ye} · misafir {bekle, 'yok almayayım', al} · çocuk {otur, kap}
Puan: baklavayı yiyen +1 (her tur bayatlar, x0,95). Ayıp: misafir, ısrar edilmeden alırsa -1,6 (her ısrar yarıya indirir); ev sahibi, misafir reddetmeden yerse -1,6 (her ret yarıya indirir).
Ev sahibi: her ısrar +0,15 (giderek azalır), misafire yedirmek +0,6. Misafir: her ret +0,12 (giderek azalır). Çocuk: kapmaya kalkıp yakalanırsa -0,6 ve o tur geçer; iki büyük aynı anda konuşuyorsa yakalanma %25, biri konuşuyorsa %60, sessizse %95."""
import sys, json, numpy as np
K, TUR = 5, 12   # durum: ısrar 0-5 x ret 0-5
def nesil(P, r, D=24, iz=False, olc=False):
    N = len(P[0]); s = [np.zeros(N) for _ in P]; say = dict(kim=np.zeros(4), tur=[], isr=[], red=[], don=[]); kayit = []
    for _ in range(D):
        e = [r.permutation(N) for _ in P]; n = np.zeros(N, int); m = n.copy(); bit = np.zeros(N, bool); kim = np.full(N, 3); p = [np.zeros(N) for _ in P]; tu = np.full(N, TUR); O = []
        for t in range(TUR):
            a = []
            for i, q in enumerate(P):
                z = np.exp(q[e[i], n, m]); z /= z.sum(1, keepdims=True); a.append((r.random(N)[:, None] > z.cumsum(1)[:, :-1]).sum(1))
            d = .95**t; ac = ~bit
            i1 = ac & (a[0] == 1); p[0][i1] += .15*.7**n[i1]; y = ac & (a[0] == 2); p[0][y] += d-1.6*.5**m[y]; kim[y] = 0
            n2 = np.minimum(K, n+i1); ac &= ~y; r1 = ac & (a[1] == 1); p[1][r1] += .12*.7**m[r1]*(n2[r1] > 0); x = ac & (a[1] == 2); p[1][x] += d-1.6*.5**n2[x]; p[0][x] += .6; kim[x] = 1; m2 = np.minimum(K, m+(r1 & (n2 > 0))); ac &= ~x
            ko = i1.astype(int)+r1; k = ac & (a[2] == 1); yk = r.random(N) < np.array([.95, .6, .25])[ko]; p[2][k & yk] -= .6; g = k & ~yk; p[2][g] += d; kim[g] = 2; ac &= ~g
            if iz: O.append([int(a[0][0]), int(a[1][0]), int(a[2][0]), bool(yk[0]), int(kim[0]) if not ac[0] and not bit[0] else -1])
            yeni = ~bit & ~ac; tu[yeni] = t+1; bit = ~ac; n, m = n2, m2
        for i in range(3): np.add.at(s[i], e[i], p[i])
        say['kim'] += np.bincount(kim, minlength=4); say['tur'].append(tu.mean()); say['isr'].append(n.mean()); say['red'].append(m.mean())
        if iz: kayit.append([o for o in O if 1][:int(tu[0])])
    o = dict(kim=(say['kim']/say['kim'].sum()).round(4).tolist(), tur=round(float(np.mean(say['tur'])), 2), isr=round(float(np.mean(say['isr'])), 2), red=round(float(np.mean(say['red'])), 2)); o['iz'] = kayit if iz else None
    return s, o
def evrim(t, G, N=300):
    r = np.random.default_rng(t); P = [r.normal(0, .8, (N, K+1, K+1, a)) for a in (3, 3, 2)]; L = []
    for g in range(G+1):
        s, o = nesil(P, r); o['g'] = g+1; del o['iz']; L.append(o)
        if g == G: break
        for i in range(3):
            q = np.argsort(-s[i]); ust = q[:N//4]; c = P[i][ust][r.integers(0, N//4, N)]; c = np.clip(c+r.normal(0, .25, c.shape)*(r.random(c.shape) < .3), -4, 4); c[:N//10] = P[i][q[:N//10]]; P[i] = c
    return P, L
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    if sys.argv[1] == 'tara':
        for t in range(1, 13):
            P, L = evrim(t, 400); print(t, *[f"{L[g]['g']}: ev {L[g]['kim'][0]:.0%} mis {L[g]['kim'][1]:.0%} çoc {L[g]['kim'][2]:.0%} kalan {L[g]['kim'][3]:.0%} ısr {L[g]['isr']} ret {L[g]['red']} |" for g in (0, 20, 100, 200, 400)], flush=True)
