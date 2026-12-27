"""Eğitilmiş/yarım beyinleri oynatır, çizim için gövde konumlarını kaydeder."""
import sys, os, base64, numpy as np, torch, mujoco
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import halay_model as H, halay_egit as E
E.NT = 4; P = ['kok', 'govde', 'kol_r', 'onkol_r', 'el_r', 'kol_l', 'onkol_l', 'el_l', 'uyluk_r', 'baldir_r', 'ayak_r', 'uyluk_l', 'baldir_l', 'ayak_l']
def beyin(yol, nesil='son'):
    k = torch.load(yol, weights_only=False); b = E.Beyin(); b.load_state_dict(k['son'] if nesil == 'son' else k['an'][nesil]); return b
def tekme(v):
    """beynin eğitildiği figür: 0 = ilk eğitim, 1 = yüksek tekme (referans tablo ve kas orta noktası değişir)"""
    if H.TEKME != v or not hasattr(tekme, 'v'): H.TEKME = tekme.v = float(v); E.T_REF = H.tablo(); E.V0 = E.T_REF['q'].mean(0)
def kos(b, n, sn, B=1, seed=1, gurultu=0., el=True, itme=None, tempo=1., hizlan=0.):
    """itme: [(sn, kişi, (vx,vy,vz))]. Döner: dunya, durum dizisi [B,T,durum], düşme anı [B] (ilk düşen), ayak temas olayları için durumlar yeter"""
    w = E.Dunya(n, B, seed, el); w.sifirla(np.arange(B), 0.); K = [w.S.copy()]; dus = np.full(B, np.nan); kim = np.full(B, -1); torch.manual_seed(seed); T = int(sn/E.DT)
    for k in range(T):
        for ts, i, v in (itme or []):
            if int(ts/E.DT) == k: w.S[:, 1+w.nq+26*i:1+w.nq+26*i+3] += np.array(v)
        with torch.no_grad(): a = b.a(b.norm(torch.from_numpy(w.goz()).reshape(-1, E.NO))); a = a+gurultu*b.ls.exp()*torch.randn_like(a)
        _, bit, d, _ = w.adim(a.numpy().reshape(B, n, E.NJ)); w.t = w.t+E.DT*(tempo+hizlan*k*E.DT-1); K.append(w.S.copy()); q, _v = w.ac(); d = (q[..., 2] < .55) | (w.don(q)[0][..., 2] < .55); bit = d.any(1); y = bit & np.isnan(dus)   # gerçek düşme; antrenmandaki 'yerinden koptu' kuralı sayılmaz
        dus[y] = (k+1)*E.DT; kim[y] = d[y].argmax(1)
    return w, np.stack(K, 1), dus, kim
def iz(w, S):
    """[T,durum] -> {k,n,fps,veri} ; birden çok bağımsız deneme yan yana verilirse S [B,T,durum]"""
    if S.ndim == 2: S = S[None]
    n = w.n; d = mujoco.MjData(w.m); ids = [w.m.body(f'{p}{i}').id for i in range(n) for p in P]; O = np.zeros((S.shape[1], S.shape[0], len(ids), 7))
    for b in range(S.shape[0]):
        for k in range(S.shape[1]): d.qpos[:] = S[b, k, 1:1+w.nq]; mujoco.mj_kinematics(w.m, d); O[k, b, :, :3] = d.xpos[ids]; O[k, b, :, 3:] = d.xquat[ids]
    O = O.reshape(S.shape[1], -1, 7); x = np.concatenate([np.clip(np.round(O[..., :3]*2000), -32767, 32767), np.round(O[..., 3:]*32767)], -1).astype('<i2')
    return dict(k=S.shape[1], n=n*S.shape[0], fps=1/E.DT, veri=base64.b64encode(x.tobytes()).decode())
def ayaklar(w, S):
    """[(sn, kişi, 'r'|'l', hız)] yere basma anları"""
    m = w.m; d = mujoco.MjData(m); s = [[m.site(f'ayak_{q}{i}').id for q in 'rl'] for i in range(w.n)]; z = np.zeros((len(S), w.n, 2))
    for k in range(len(S)): d.qpos[:] = S[k, 1:1+w.nq]; mujoco.mj_kinematics(m, d); z[k] = d.site_xpos[np.array(s)][..., 2]
    o = []
    for i in range(w.n):
        for q in (0, 1):
            hav = 0
            for k in range(1, len(S)):
                hav = max(hav, z[k, i, q])
                if z[k, i, q] < .022 and hav > .05: o.append((round(k*E.DT, 3), i, 'rl'[q], round(float(min(1, hav/.2)), 2))); hav = 0
    return sorted(o)
