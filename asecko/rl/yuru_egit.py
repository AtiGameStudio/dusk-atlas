"""Örnek hareket yok: tek ödül ileri gitmek. Her tohum kendi yürüyüşünü icat eder. python yuru_egit.py <tohum> <dakika> <çıktı.pt> [iş parçacığı]"""
import sys, os, numpy as np, torch
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.environ['TEKME'] = '0'; import halay_egit as E, halay_model as H
class Pist(E.Dunya):
    def sifirla(s, ix, rsi=0.):
        super().sifirla(ix, 0.); 
        if len(ix): s.S[ix, 1+1] = s.y0[0]; s.S[ix, 1+7:1+27] = E.V0*.5+s.r.normal(0, .05, (len(ix), 20)); s.S[ix, 1+3] = H.BACAK+H.AYAK_H+.035-.03; s.S[ix, 1+s.nq:] = 0
    def goz(s):
        o = super().goz(); o[..., -14] = 0; o[..., -13] = np.clip(s.ac()[0][..., 1]*.5, -1, 1); o[..., -10:] = np.concatenate([o[..., -12:-10]*0+0, o[..., -10:-2]*0], -1); return o
    def adim(s, a):
        x0 = s.ac()[0][..., 0].copy(); a = np.clip(a, -3, 3); hed = E.V0*.5+a*.7; u = np.repeat(hed.reshape(s.B, 1, -1), E.ALT, 1); st, se = s.ro.rollout(s.m, s.d, s.S, u); s.S = st[:, -1].copy(); s.t = s.t+E.DT
        kotu = ~np.isfinite(s.S).all(1); s.S[kotu] = 0; s.sens = np.nan_to_num(se[:, -1]).reshape(s.B, s.n, H.NS); q, v = s.ac(); g, yaw = s.don(q); vx = np.clip((q[..., 0]-x0)/E.DT, -2, 2.6)
        od = .55*vx+.12-.12*np.abs(q[..., 1])-.15*(1-np.cos(yaw))-.0015*((a-s.son)**2).sum(-1)-.0006*(a**2).sum(-1); s.son = a; dus = (q[..., 2] < .5) | (g[..., 2] < .3) | (np.abs(q[..., 1]) > 1.2); bit = dus.any(1) | kotu
        return np.where(dus, -1., od).astype(np.float32), bit, dus, vx
def sinav(b, n, B=48, sn=15, seed=99, el=True):
    w = Pist(1, B, seed); can = np.ones(B, bool); x = np.zeros(B)
    for k in range(int(sn/E.DT)):
        with torch.no_grad(): a = b.a(b.norm(torch.from_numpy(w.goz()).reshape(-1, E.NO))).numpy().reshape(B, 1, E.NJ)
        _, bit, _, _ = w.adim(a); x[can] = w.ac()[0][can, 0, 0]; can &= ~bit
    return round(float(x.mean()), 2), round(float(np.median(x)), 2), can.mean()
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); t = int(sys.argv[1])
    if len(sys.argv) > 4: E.NT = int(sys.argv[4]); torch.set_num_threads(max(1, E.NT//2))
    E.Dunya = lambda n, B, *a: Pist(n, B, t); E.sinav = sinav; ms = torch.manual_seed; ms(t); torch.manual_seed = lambda s: ms(t*100+s); E.egit(1, float(sys.argv[2]), sys.argv[3])
