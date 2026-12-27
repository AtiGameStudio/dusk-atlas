"""Çaycılar Kupası: koşular + çizim verisi. python cay_video.py olc <c.pt> | python cay_video.py yap <yuru.pt> <c1.pt> <c2.pt> <anlatım klasörü|->"""
import sys, os, json, base64, numpy as np, torch, mujoco
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import cay_egit as C, yuru_egit as Y, halay_egit as E, halay_kos as K
sys.stdout.reconfigure(encoding='utf-8'); E.NT = 4; torch.set_num_threads(3); KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')
def kos(b, w, sn, gurultu=0., yol=1e9, itme=None):
    B = w.B; torch.manual_seed(7); S = [w.S.copy()]; cay = [np.ones(B)]; dus = np.full(B, np.nan); var = np.full(B, np.nan); T = hasattr(w, 'cay'); son = np.zeros(B)
    for k in range(int(sn/E.DT)):
        if itme and int(itme[0]/E.DT) == k: w.S[:, 1+w.nq:1+w.nq+3] += np.array(itme[1])
        with torch.no_grad(): a = b.a(b.norm(torch.from_numpy(w.goz()).reshape(-1, E.NO))); a = a+gurultu*b.ls.exp()*torch.randn_like(a)
        w.adim(a.numpy().reshape(B, 1, E.NJ)); q = w.S; w.don(w.ac()[0]); d = (q[:, 3] < .5) & np.isnan(dus); dus[d] = (k+1)*E.DT; c = w.cay() if T else np.ones(B); c = np.where(np.isnan(dus) & np.isnan(var), c, son); y = (q[:, 1] >= yol) & np.isnan(var) & np.isnan(dus); son = c; var[y] = (k+1)*E.DT; S.append(q.copy()); cay.append(w.cay() if T else c)
    return np.stack(S, 1), np.stack(cay, 1), dus, var, son
def beyin(p, n): return K.beyin(p, n)
def olc(p, B=160):
    k = torch.load(p, weights_only=False); R = {}
    for n in [x for x in k['an'] if x in (0, 1, 5, 10, 20, 30, 50, 75, 100, 150, 200, 250, 300)]+['son']:
        S, cay, dus, var, son = kos(beyin(p, n), C.Cayci(B, 5), 9, yol=10.); v = ~np.isnan(var); R[n] = [round(float(v.mean()), 3), round(float(son[v].mean()), 3) if v.any() else None, round(float(np.nanmean(var)), 2) if v.any() else None, round(float(np.where(v, son, 0).mean()), 3)]; print(n, 'varan', R[n][0], 'çay(varan)', R[n][1], 'süre', R[n][2], 'teslim', R[n][3], flush=True)
    return R
def iz(w, S, cay=None):
    d = mujoco.MjData(w.m); ids = [w.m.body(f'{p}0').id for p in K.P]+([w.m.body('tepsi').id] if cay is not None else []); O = np.zeros((len(S), len(ids), 7))
    for k in range(len(S)): d.qpos[:] = S[k, 1:1+w.nq]; mujoco.mj_kinematics(w.m, d); O[k, :, :3] = d.xpos[ids]; O[k, :, 3:] = d.xquat[ids]
    x = np.concatenate([np.clip(np.round(O[..., :3]*2000), -32767, 32767), np.round(O[..., 3:]*32767)], -1).astype('<i2'); r = dict(k=len(S), n=len(ids), fps=1/E.DT, veri=base64.b64encode(x.tobytes()).decode())
    if cay is not None:
        r['cay'] = [round(float(c), 3) for c in cay]; dc = -np.diff(cay, prepend=cay[0]); r['dok'] = [[round(k*E.DT, 2), *[round(float(v), 2) for v in O[k, -1, :2]], round(float(O[k, -1, 2]-.25), 2), *[round(float(v), 2) for v in S[k, 1+w.nq:1+w.nq+2]], round(float(dc[k]), 3)] for k in range(len(S)) if dc[k] > .004]
    return r
if __name__ == '__main__' and sys.argv[1] == 'olc': json.dump(olc(sys.argv[2]), open(sys.argv[2]+'.olc.json', 'w'))
def sec(w, S, cay, dus, var, son, olcut, sn=None):
    """ölçüte en yakın koşu; sn verilirse o kadarını yaz"""
    i = int(np.nanargmin(olcut)); n = S.shape[1] if sn is None else int(sn/E.DT); return iz(w, S[i][:n], None if cay is None else cay[i][:n]), dict(i=i, dus=float(dus[i]), var=float(var[i]), son=float(son[i]))
def yap(Y0, C2, Y2, cik):
    """Videodaki koşular: her nesilden o neslin ortalamasına en yakın olan seçilir (en iyisi değil)"""
    D = {}; B = {}
    def ekle(ad, p, n, tepsi, sn=7.5):
        w = C.Cayci(48, 5) if tepsi else Y.Pist(1, 48, 5); S, c, d, v, so = kos(beyin(p, n), w, sn, yol=10.); ok = ~np.isnan(v)
        if ok.mean() > .5: hed = np.where(ok, np.abs(so-so[ok].mean())+.2*np.abs(v-np.nanmean(v)), np.nan)
        else: hed = np.where(np.isnan(d), np.nan, np.abs(d-np.nanmean(d)))
        D[ad], B[ad] = sec(w, S, c if tepsi else None, d, v, so, hed); D[ad]['dus'] = B[ad]['dus']; print(ad, n, B[ad], flush=True)
    for x in [('y1', Y0, 1, 0, 4), ('y100', Y0, 100, 0, 4), ('yson', Y0, 'son', 0), ('c0', C2, 0, 1, 4), ('c50', C2, 50, 1, 9), ('cson', C2, 'son', 1), ('z50', Y2, 50, 1, 9), ('zson', Y2, 'son', 1, 9)]: ekle(*x)
    for q in D.values(): q['dus'] = 0 if q['dus'] != q['dus'] else round(q['dus'], 2)
    json.dump(D, open(f'{KOK}/iso/sahneler/as_cay_veri.json', 'w')); json.dump(B, open(cik, 'w'))
if __name__ == '__main__' and sys.argv[1] == 'yap': yap(*sys.argv[2:6])
