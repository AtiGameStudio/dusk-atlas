"""Aidat: 10 kat, 10 daire, her ay öde/ödeme. Asansör en az 7 daire öderse çalışır. Her daire yalnız kendi cebine bakarak dener ve öğrenir (Q-öğrenme).
Fayda = kat x F (asansör çalışıyorsa), aidat = 1. Üç dönem: serbest → borçlu listesi asılıyor (ödemeyen AYIP kaybeder) → kartlı asansör (ödemeyen binemez).
python sim.py : 400 apartmanın ölçümü"""
import numpy as np
AID, F, ESIK = 1.0, .45, 7
def kos(B=400, don=(60, 60, 60), ayip=.9, tohum=0, lr=.15, gama=.6):
    r = np.random.default_rng(tohum); ay = sum(don); Q = r.normal(2.0, .3, (B, 10, 2, 2)); Q[..., 1] += 1.2; s = np.ones(B, int); kat = np.arange(1, 11); H = np.zeros((ay, B, 10), bool); A = np.zeros((ay, B), bool); bi = np.arange(B)[:, None]; ki = np.arange(10)[None]
    for t in range(ay):
        dn = 0 if t < don[0] else 1 if t < don[0]+don[1] else 2; u = t-(0, don[0], don[0]+don[1])[dn]; e = max(.02, .2*np.exp(-u/12)) if t else 0
        q = Q[bi, ki, s[:, None]]; a = np.where(r.random((B, 10)) < e, r.random((B, 10)) < .5, q[..., 1] > q[..., 0]).astype(int); c = a.sum(1) >= ESIK; f = c[:, None]*kat*F*(a if dn == 2 else 1)-a*AID-(1-a)*ayip*(dn == 1); n = c.astype(int)
        d = f+gama*Q[bi, ki, n[:, None]].max(-1)-Q[bi, ki, s[:, None], a]; Q[bi, ki, s[:, None], a] += lr*d; s = n; H[t] = a; A[t] = c
    return H, A
if __name__ == '__main__':
    np.set_printoptions(precision=2, suppress=True, linewidth=150); H, A = kos()
    for a, b in ((0, 1), (1, 3), (3, 6), (6, 12), (12, 24), (24, 60), (60, 66), (66, 72), (72, 84), (84, 120), (120, 126), (126, 132), (132, 144), (144, 180)): print(f'ay {a+1}-{b} asansör %{A[a:b].mean()*100:.0f} ödeyen {H[a:b].sum(2).mean():.1f} katlar', H[a:b].mean((0, 1)))
    ilk = np.array([np.argmax(~A[:, i]) for i in range(400)])+1; print('asansörün ilk durduğu ay', np.percentile(ilk, [10, 50, 90]))
    for i in range(6): print(i, ' '.join(f"{H[t,i].sum()}{'' if A[t,i] else 'x'}" for t in range(180)))
