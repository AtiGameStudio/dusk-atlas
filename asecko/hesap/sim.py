"""Hesap kavgası: 200 yapay zeka her akşam rastgele eşleşip yemeğe çıkar, kaç kez "ben ödeyeceğim" diyeceğini (0–20) seçer.
Çok ısrar eden hesabı öder (1.000 TL) ama itibar kazanır (300 TL değerinde). Az ısrar eden bedava yer ama aradaki her ısrar için `ayip` kadar mahcup olur. Eşitlikte garson birini seçer; ikisi de hiç ısrar etmezse hesap bölünür.
Her ısrar 10 TL'lik yorgunluk. Kimse stratejiyi söylemez: herkes yalnız kendi sonucuna bakıp denediği sayının değerini günceller."""
import numpy as np
N, M = 200, 21; HESAP, ITIBAR, YOR = 1.0, .3, .01
def oyna(a, b, ayip, r):
    ode = (a > b) | ((a == b) & r); return np.where((a == 0) & (b == 0), -HESAP/2, np.where(ode, -HESAP+ITIBAR, -ayip*(b-a).clip(0))) - YOR*np.minimum(a, b+1)
def kos(ayip, gun=1500, toh=1, Q=None, eps=.08, al=.15):
    r = np.random.default_rng(toh); Q = r.normal(0, .02, (N, M)) if Q is None else Q.copy(); H = []; ay = ayip if callable(ayip) else (lambda g: ayip)
    for g in range(gun):
        e = np.maximum(eps, np.exp(-g/40)) if not callable(ayip) else eps
        sec = Q.argmax(1); a = np.where(r.random(N) < e, r.integers(0, M, N), sec); p = r.permutation(N); x, y = p[:N//2], p[N//2:]; yazi = r.random(N//2) < .5
        ux, uy = oyna(a[x], a[y], ay(g), yazi), oyna(a[y], a[x], ay(g), ~yazi); Q[x, a[x]] += al*(ux-Q[x, a[x]]); Q[y, a[y]] += al*(uy-Q[y, a[y]]); H.append((a.mean(), sec.mean(), (sec == 0).mean(), ((a[x] == 0) & (a[y] == 0)).mean()))
    return np.array(H), Q
if __name__ == '__main__':
    for ay in (.05, .1, .2, .4, .8):
        for t in (1, 2, 3):
            H, Q = kos(ay, 3000, t); print(ay, t, [f'{H[g:g+20, 1].mean():.1f}/{H[g:g+20, 3].mean():.2f}' for g in (0, 50, 100, 200, 400, 800, 1500, 2900)])
