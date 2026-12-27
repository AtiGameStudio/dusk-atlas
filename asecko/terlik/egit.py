"""Anne terliği: anne terlik atmayı, çocuk kaçmayı öğrenir. python egit.py <tohum> <çıktı.npz>
Koridor L biçiminde: mutfak kapısı (0,0) → köşe (x>-1.2, y 5..7.4). Terlik falso alır (dönüş hızına bağlı yan kuvvet), duvardan seker, yere düşer.
Bölüm A: çocuk düz koridorda durur. B: köşeyi dönüp saklanır. C: çocuk da öğrenir (terliği görünce kaçar)."""
import sys, numpy as np
DT, N = .025, 72; WX, Y1, Y2, X2 = 1.2, 5., 7.4, 7.; R = .13; RC = .30
def mlp(P, x, k):  # P: (pop, parametre) x: (pop, ep, giriş)
    o = 0; h = x
    for j in range(len(k)-1): a, b = k[j], k[j+1]; W = P[:, o:o+a*b].reshape(-1, a, b); o += a*b; B = P[:, o:o+b][:, None]; o += b; h = np.einsum('pea,pab->peb', h, W)+B; h = np.tanh(h) if j < len(k)-2 else h
    return h
sayi = lambda k: sum(a*b+b for a, b in zip(k, k[1:])); KA, KC = [4, 16, 4], [9, 14, 2]
def senaryo(tur, n, r):
    """çocuğun yeri (atış anı) + atıştan sonra koşacağı hedef"""
    if tur == 'A': c = np.stack([r.uniform(-.8, .8, n), r.uniform(3, 6.6, n)], 1); return c, c.copy(), np.zeros(n)
    c = np.stack([r.uniform(1.75, 5.6, n), r.uniform(5.4, 7.0, n)], 1); return c, c.copy(), np.ones(n)
def oyna(PA, tur, r, ep=48, PC=None, iz=False, sen=None, sekme=1., falso=1.):
    p = len(PA); c, h, _ = sen if sen is not None else senaryo(tur, ep, r); ep = len(c); c = np.broadcast_to(c, (p, ep, 2)).copy(); cv = np.zeros_like(c)
    a = mlp(PA, np.concatenate([c/[4, 6]-[0, 1], np.sin(c)], -1), KA); ac = np.tanh(a[..., 0]*.6)*1.25; hz = 3+11/(1+np.exp(-a[..., 1])); don = np.tanh(a[..., 2]*.7)*falso; kal = np.tanh(a[..., 3])*.5+.1
    s = np.zeros((p, ep, 2)); s[..., 0] = .25; v = np.stack([np.sin(ac), np.cos(ac)], -1)*(hz*np.cos(kal))[..., None]; z = np.full((p, ep), 1.25); vz = hz*np.sin(kal); w = don.copy(); vur = np.zeros((p, ep), bool); mes = np.full((p, ep), 9.); sek = np.zeros((p, ep)); zaman = np.full((p, ep), np.nan); K = []
    for k in range(N):
        if PC is not None:
            d = s-c; gor = ((s[..., 1] > Y1-.1) | (np.abs(c[..., 0]) < 1.2)).astype(float); g = np.concatenate([d*gor[..., None]/2, v*gor[..., None]/8, c/[4, 6]-[0, 1], cv/4, gor[..., None]], -1); u = np.tanh(mlp(PC, g, KC)) if len(PC) == p else np.tanh(mlp(np.repeat(PC, p, 0), g, KC))
            cv = cv+DT*(u*22-cv*5); c = c+DT*cv; c[..., 0] = np.clip(c[..., 0], 1.6, X2-.3); c[..., 1] = np.clip(c[..., 1], Y1+.3, Y2-.3)
        ha = ~vur; yer = z <= .05; hv = np.linalg.norm(v, axis=-1)+1e-6; yan = np.stack([v[..., 1], -v[..., 0]], -1)
        iv = yan*(w*1.55*(~yer))[..., None]-v*(.10+yer*3.6/hv)[..., None]; v = np.where(ha[..., None], v+DT*iv, 0); s0 = s; s = s+DT*v; vz = np.where(yer, 0, vz-9.81*DT); z = np.maximum(.04, z+DT*vz)
        # duvarlar: dış sol, dış üst, sağ son, iç köşe bloğu (x>1.2 ve y<5), alt
        def yan_(m, e, si): 
            nonlocal w; v[..., e] = np.where(m, si*np.abs(v[..., e])*.62*sekme, v[..., e]); v[..., 1-e] = np.where(m, v[..., 1-e]*.85, v[..., 1-e]); w = np.where(m, w*.5, w); sek[...] += m
        m = s[..., 0] < -WX+R; s[..., 0] = np.where(m, -WX+R, s[..., 0]); yan_(m, 0, 1); m = s[..., 1] > Y2-R; s[..., 1] = np.where(m, Y2-R, s[..., 1]); yan_(m, 1, -1); m = s[..., 0] > X2-R; s[..., 0] = np.where(m, X2-R, s[..., 0]); yan_(m, 0, -1); m = s[..., 1] < -.6; s[..., 1] = np.where(m, -.6, s[..., 1]); yan_(m, 1, 1)
        ic = (s[..., 0] > WX-R) & (s[..., 1] < Y1+R); alt = ic & (s0[..., 1] < Y1+R); ust = ic & ~alt; s[..., 0] = np.where(alt, WX-R, s[..., 0]); yan_(alt, 0, -1); s[..., 1] = np.where(ust, Y1+R, s[..., 1]); yan_(ust, 1, 1)
        d = np.linalg.norm(s-c, axis=-1); koz = np.array([WX, Y1]); g = np.where((s[..., 1] < Y1) & (c[..., 0] > WX), np.linalg.norm(s-koz, axis=-1)+np.linalg.norm(c-koz, axis=-1), d); mes = np.minimum(mes, g); y = (d < RC+R) & (z < 1.25) & ha & (hv > 1.); zaman = np.where(y, (k+1)*DT, zaman); vur |= y
        if iz: K.append(np.concatenate([s, z[..., None], c, w[..., None], sek[..., None], vur[..., None]], -1))
    r_ = dict(vur=vur, mes=mes, sek=sek, zaman=zaman, don=don, hz=hz, ac=ac)
    if iz: r_['iz'] = np.stack(K, 2)
    return r_
class Es:  # karşıt örneklemeli evrim + Adam
    def __init__(o, P, lr): o.P, o.lr, o.m, o.v, o.t = P, lr, 0*P, 0*P, 0
    def adim(o, f, sg, r, yari=48):
        e = r.standard_normal((yari, o.P.size)); F = f(np.concatenate([o.P+sg*e, o.P-sg*e])); s = np.argsort(np.argsort(F))/(2*yari-1)-.5; g = ((s[:yari]-s[yari:])[:, None]*e).mean(0)/sg; o.t += 1
        o.m = .9*o.m+.1*g; o.v = .99*o.v+.01*g*g; o.P = o.P*(1-.0015)+o.lr*(o.m/(1-.9**o.t))/(np.sqrt(o.v/(1-.99**o.t))+1e-3)
def egit(t, G=(80, 220, 150), falso=1., sekme=1.):
    r = np.random.default_rng(t); A = r.standard_normal(sayi(KA))*.35; C = r.standard_normal(sayi(KC))*.2; an = {0: (A.copy(), C.copy())}; g = 0; L = []; eA, eC = Es(A, .03), Es(C, .03)
    pA = lambda o: (o['vur']*1.+.5*np.exp(-o['mes'])).mean(1)
    for b, n in zip('ABC', G):
        for _ in range(n):
            g += 1; A0 = A.copy(); C1 = C.copy(); tur = 'A' if b == 'A' else 'B'; s = r.integers(1 << 30); eA.lr = .03 if b == 'A' else max(.006, .03*(1-_/n))
            eA.adim(lambda P: pA(oyna(P, tur, np.random.default_rng(s), 40, C1[None] if b == 'C' else None, sekme=sekme, falso=falso)), .08, r)
            if b == 'C': eC.adim(lambda P: -pA(oyna(np.repeat(A0[None], len(P), 0), 'B', np.random.default_rng(s), 40, P, sekme=sekme, falso=falso)), .10, r); C = eC.P
            A = eA.P
            if g % 10 == 0 or g < 10: an[g] = (A.copy(), C.copy()); 
            if g % 10 == 0: o = oyna(A[None], tur, np.random.default_rng(9), 300, C[None] if b == 'C' else None, sekme=sekme, falso=falso); L.append((g, b, float(o['vur'].mean()), float(np.abs(o['don']).mean()), float((o['sek'] > 0)[o['vur']].mean()) if o['vur'].any() else 0.)); print(t, *[x if isinstance(x, (int, str)) else round(x, 2) for x in L[-1]], flush=True)
    return an, L
if __name__ == '__main__':
    import json; t = int(sys.argv[1]); fa = float(sys.argv[3]) if len(sys.argv) > 3 else 1.; an, L = egit(t, falso=fa); np.savez(sys.argv[2], g=np.array(sorted(an)), A=np.stack([an[k][0] for k in sorted(an)]), C=np.stack([an[k][1] for k in sorted(an)]), L=json.dumps(L))
