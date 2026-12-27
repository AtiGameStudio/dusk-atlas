"""PPO: dansçı düşe kalka halay öğrenir. python halay_egit.py <kişi:1|5> <dakika> <çıktı.pt> [başlangıç.pt]
Beyin 1 rad hedef açı verir, eklem kasları (PD) uygular. Ödül: figüre benzemek, ayakta kalmak; ceza: kas harcaması. Düşen turu kaybeder."""
import sys, os, time, numpy as np, torch, torch.nn as nn, mujoco
from mujoco import rollout
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import halay_model as H
def tamhiz():
    """Windows arka plan sürecini verimlilik modunda yavaşlatıyor (1 çekirdek yerine 8); yalnızca bu süreçte kapat"""
    if os.name != 'nt': return
    import ctypes; k = ctypes.windll.kernel32; k.GetCurrentProcess.restype = ctypes.c_void_p; s = (ctypes.c_ulong*3)(1, 5, 0); k.SetProcessInformation(ctypes.c_void_p(k.GetCurrentProcess()), 4, s, 12)
tamhiz(); NT = 14; torch.set_num_threads(6); DT = .03; ALT = 6; T_REF = H.tablo(); V0 = T_REF['q'].mean(0); NJ = H.NJ; NO = 66
class Beyin(nn.Module):
    def __init__(s):
        super().__init__(); k = lambda c: nn.Sequential(nn.Linear(NO, 256), nn.ELU(), nn.Linear(256, 256), nn.ELU(), nn.Linear(256, 128), nn.ELU(), nn.Linear(128, c))
        s.a, s.v = k(NJ), k(1); s.ls = nn.Parameter(torch.full((NJ,), -.9)); s.register_buffer('m', torch.zeros(NO)); s.register_buffer('s', torch.ones(NO)); s.register_buffer('n', torch.tensor(1e-4))
        with torch.no_grad(): s.a[-1].weight *= .01; s.a[-1].bias *= 0
    def norm(s, o): return ((o-s.m)/s.s.clamp(min=.05)).clamp(-6, 6)
    def guncelle(s, o):
        m, v, n = o.mean(0), o.var(0), len(o); d = m-s.m; t = s.n+n; v2 = (s.s**2*s.n+v*n+d*d*s.n*n/t)/t; s.m += d*n/t; s.s.copy_(v2.sqrt()); s.n.copy_(t.clamp(max=3e6))
def ref(t):
    f = (t/H.TUR % 1)*H.NF; i = f.astype(int) % H.NF; tur = np.floor(t/H.TUR); R = T_REF
    return R['q'][i], R['dq'][i], R['py'][i]-2*H.D*tur-(T_REF['py'][0]), R['pz'][i], R['ay'][i], R['vy'][i]
ODUL = os.environ.get('ODUL', 'halay')
_RO = []
def havuz():  # tek iş parçacığı havuzu: iki Rollout aynı anda yaşayınca sınav sonuçları bozuluyordu
    if not _RO: _RO.append(rollout.Rollout(nthread=NT))
    return _RO[0]
class Dunya:
    def __init__(s, n, B, seed=0, el=True):
        s.n, s.B = n, B; s.m = H.model(n, el); s.d = [mujoco.MjData(s.m) for _ in range(NT)]; s.ro = havuz(); s.r = np.random.default_rng(seed)
        s.nq, s.nv = s.m.nq, s.m.nv; s.S = np.zeros((B, 1+s.nq+s.nv)); s.t = np.zeros(B); s.sens = np.zeros((B, n, H.NS)); s.y0 = np.arange(n)*H.ARA; s.son = np.zeros((B, n, NJ)); s.itme = 0
        s.sifirla(np.arange(B), 1.)
    def sifirla(s, ix, rsi=.5):
        k = len(ix)
        if not k: return
        t = np.where(s.r.random(k) < rsi, s.r.random(k)*H.TUR, 0.); q, dq, py, pz, ay, vy = ref(t); Q = np.zeros((k, s.n, 27)); V = np.zeros((k, s.n, 26))
        Q[..., 1] = py[:, None]+s.y0; Q[..., 2] = pz[:, None]+.008; a = s.r.normal(0, .02, (k, s.n, 3)); Q[..., 3] = 1; Q[..., 4:7] = a/2; Q[..., 7:] = q[:, None]+s.r.normal(0, .03, (k, s.n, NJ))
        V[..., 1] = vy[:, None]*(t > 0)[:, None]; V[..., 6:] = dq[:, None]*(t > 0)[:, None, None]
        s.S[ix] = np.concatenate([np.zeros((k, 1)), Q.reshape(k, -1), V.reshape(k, -1)], 1); s.t[ix] = t; s.sens[ix] = 0; s.son[ix] = 0
    def ac(s): return s.S[:, 1:1+s.nq].reshape(s.B, s.n, 27), s.S[:, 1+s.nq:].reshape(s.B, s.n, 26)
    def don(s, q):
        w, x, y, z = np.moveaxis(q[..., 3:7], -1, 0); return np.stack([2*(x*z-w*y), 2*(y*z+w*x), 1-2*(x*x+y*y)], -1), np.arctan2(2*(w*z+x*y), 1-2*(y*y+z*z))
    def goz(s):
        q, v = s.ac(); g, yaw = s.don(q); py = ref(s.t)[2]; f = 2*np.pi*s.t/H.TUR; bos = np.ones((s.B, s.n)); c, si = np.cos(yaw), np.sin(yaw); vx = c*v[..., 0]+si*v[..., 1]; vy = -si*v[..., 0]+c*v[..., 1]
        ek = [q[..., 2]-.85, vx, vy, v[..., 2], q[..., 0], (q[..., 1]-s.y0-py[:, None]), np.sin(yaw), np.cos(yaw)]+[h(k*f)[:, None]*bos for k in (1, 2, 4) for h in (np.sin, np.cos)]
        id_ = np.broadcast_to(np.eye(5)[:s.n] if s.n > 1 else np.zeros((1, 5)), (s.B, s.n, 5))[..., :1] if False else None
        o = np.concatenate([g, v[..., 3:6]*.3, q[..., 7:]-V0, v[..., 6:]*.1, np.clip(s.sens[..., 15:21]/60, -3, 3), np.stack(ek, -1)], -1); return np.clip(o, -10, 10).astype(np.float32)
    def adim(s, a):
        a = np.clip(a, -3, 3); hed = V0+a*.7; u = np.repeat(hed.reshape(s.B, 1, -1), ALT, 1); st, se = s.ro.rollout(s.m, s.d, s.S, u); s.S = st[:, -1].copy(); s.t = s.t+DT
        kotu = ~np.isfinite(s.S).all(1); s.S[kotu] = 0; s.sens = np.nan_to_num(se[:, -1]).reshape(s.B, s.n, H.NS); q, v = s.ac(); g, yaw = s.don(q); rq, rdq, py, pz, ay, vy = ref(s.t)
        E = q[..., 7:]-rq[:, None]; ag = np.r_[1, 1, np.ones(12)*1.4, np.ones(6)*.5]; r_q = np.exp(-1.6*(ag*E**2).sum(-1)); kok = q[..., :3]
        ayr = s.sens[..., 6:9]-kok; ayl = s.sens[..., 9:12]-kok; hz = pz[:, None]; er = np.stack([ayr[..., 0], ayr[..., 1], ayr[..., 2]+hz, ayl[..., 0], ayl[..., 1], ayl[..., 2]+hz], -1)-ay[:, None]; r_a = np.exp(-14*(er**2).sum(-1))
        yer = (q[..., 1]-s.y0-py[:, None])**2+q[..., 0]**2; r_k = np.exp(-6*yer-14*(q[..., 2]-hz)**2); r_d = np.exp(-6*((1-g[..., 2])*2+(1-np.cos(yaw))*2)); r_v = np.exp(-.02*((v[..., 6:]-rdq[:, None])**2).sum(-1))
        ceza = .004*((a-s.son)**2).sum(-1)+.0006*(a**2).sum(-1); s.son = a; r_t = sum(k*np.exp(-c*(er[..., 2]**2+er[..., 5]**2)-c*.4*(er[..., 0]**2+er[..., 3]**2)) for k, c in ((.5, 22), (.5, 6)))*(1+1.5*(np.maximum(ay[:, 2], ay[:, 5]) > .12))[:, None]/1.4; s.tekme = r_t; od = .8*np.ones_like(r_q)-ceza if ODUL == 'dur' else .35*r_q+.25*r_a+.2*r_k+.15*r_d+.05*r_v-ceza; od = od if not H.TEKME else .6*od+.4*r_t
        dus = (q[..., 2] < .55) | (g[..., 2] < .55) | ((yer > .8) & (ODUL != 'dur')); bit = dus.any(1) | kotu; od = np.where(dus, -1., od); return od.astype(np.float32), bit, dus, (r_q+r_a)/2
def sinav(b, n, B=48, sn=16, seed=99, el=True):
    """ayakta, figürün başından; ortalama ayakta kalma süresi ve figüre benzerlik"""
    w = Dunya(n, B, seed, el); w.sifirla(np.arange(B), 0.); ay = np.full(B, float(sn)); can = np.ones(B, bool); ben = []
    for k in range(int(sn/DT)):
        with torch.no_grad(): a = b.a(b.norm(torch.from_numpy(w.goz()).reshape(-1, NO))).numpy().reshape(B, n, NJ)
        _, bit, _, be = w.adim(a); ay[can & bit] = k*DT; ben.append((be.mean(1)*can).mean()); can &= ~bit
    return ay.mean(), float(np.mean(ben)), can.mean()
def egit(n, dk, cik, bas=None):
    B = {1: 1024, 5: 224}[n]; U = 24; w = Dunya(n, B); b = Beyin(); torch.manual_seed(0); kay = {'log': [], 'an': {}}
    if bas: b.load_state_dict(torch.load(bas, weights_only=False)['son'])
    if bas: b.ls.data[:] = -1.15
    opt = torch.optim.Adam(b.parameters(), 3e-4, eps=1e-5); lr = 3e-4; t0 = time.time(); it = 0; top = 0; o = torch.from_numpy(w.goz()); sk = {'son': b.state_dict()}
    an = lambda: {k: v.clone() for k, v in b.state_dict().items()}; kay['an'][0] = an()
    while time.time()-t0 < dk*60:
        O, A, L, R, D, V = [], [], [], [], [], []; bz, ds = [], []
        with torch.no_grad():
            b.guncelle(o.reshape(-1, NO))
            for k in range(U):
                x = b.norm(o); m = b.a(x); s = b.ls.exp(); a = m+s*torch.randn_like(m); v = b.v(x)[..., 0]; od, bit, dus, be = w.adim(a.numpy()); bz.append(be.mean()); ds.append(bit.mean())
                O.append(o); A.append(a); L.append((-.5*((a-m)/s)**2-b.ls).sum(-1)); R.append(torch.from_numpy(od)); D.append(torch.from_numpy(bit)); V.append(v); sinir = (~bit) & (w.r.random(B) < 1/330); o2 = torch.from_numpy(w.goz())
                if sinir.any(): R[-1][sinir] += .97*b.v(b.norm(o2[sinir]))[..., 0]; D[-1] = torch.from_numpy(bit | sinir)
                w.sifirla(np.where(bit | sinir)[0], .5); o = torch.from_numpy(w.goz())
            V.append(b.v(b.norm(o))[..., 0]); g = 0; G = [None]*U
            for k in reversed(range(U)): c = (~D[k]).float()[:, None]; de = R[k]+.97*V[k+1]*c-V[k]; g = de+.97*.95*c*g; G[k] = g
        O, A, L, G, V = [torch.stack(q).reshape(-1, *q[0].shape[2:]) for q in (O, A, L, G, V[:U])]; RT = G+V; G = (G-G.mean())/(G.std()+1e-6); X = b.norm(O); N = len(O); kl = 0
        for ep in range(3):
            for ix in torch.randperm(N).split(N//4):
                m = b.a(X[ix]); s = b.ls.exp(); lp = (-.5*((A[ix]-m)/s)**2-b.ls).sum(-1); q = (lp-L[ix]).exp(); kay_ = -torch.min(q*G[ix], q.clamp(.8, 1.2)*G[ix]).mean()+.5*((b.v(X[ix])[..., 0]-RT[ix])**2).mean()-.001*b.ls.sum()
                opt.zero_grad(); kay_.backward(); nn.utils.clip_grad_norm_(b.parameters(), 1.); opt.step(); b.ls.data.clamp_(-2.6, -.5); kl = float((L[ix]-lp).mean())
        lr = max(5e-5, lr/1.3) if kl > .03 else min(1e-3, lr*1.15) if kl < .014 else lr
        for p in opt.param_groups: p['lr'] = lr
        it += 1; top += N; st = float(np.mean(ds))
        kay['log'].append((it, top, float(torch.stack(R).mean()), float(np.mean(bz)), st))
        if it in (1, 2, 5, 10, 20, 30, 50, 75) or it % 50 == 0: kay['an'][it] = an()
        if it % 25 == 0 or it == 1:
            sv = sinav(b, n) if it % 100 == 0 else ''
            print(f"{it} {top/1e6:.1f}M {time.time()-t0:.0f}sn ödül {kay['log'][-1][2]:.3f} benzer {np.mean(bz):.3f} düşme/adım {st:.4f} std {b.ls.exp().mean():.2f} lr {lr:.1e} {sv}", flush=True); kay['son'] = an(); torch.save(kay, cik)
    kay['son'] = kay['an'][it] = an(); torch.save(kay, cik); print('SINAV', sinav(b, n))
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); egit(int(sys.argv[1]), float(sys.argv[2]), sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)
