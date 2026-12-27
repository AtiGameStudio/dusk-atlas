"""Askılı tepsiyle çay taşımak. Yürüyen beyinden başlar, sağ eline zincirli tepsi verilir. python cay_egit.py <tohum> <dakika> <çıktı.pt> <yürüyen.pt> [iş parçacığı]
Çay modeli (yarı durağan sıvı): bardak yarıçapı 2,5 cm, ağız payı 1 cm. Tepsinin duyduğu ivme yana açılınca yüzey eğilir; r·tan(açı) payı geçerse fazlası dökülür, pay büyür. Bardak 6 cm çay alır."""
import sys, os, numpy as np, torch, mujoco
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.environ['TEKME'] = '0'; import halay_egit as E, halay_model as H, yuru_egit as Y
YASAK = int(os.environ.get('YASAK', 0)); IP, BR, PAY, DOLU = .34, .025, .01, .06; YON = E.V0*.5; YON = YON.copy(); YON[14], YON[15], YON[16] = -.5, -.45, -1.45   # sağ kol: önde, dirsek bükük
SIRA = ['bel_x', 'bel_y']+[f'{e}_{k}' for k in 'rl' for e in ('omuz_x', 'omuz_y', 'dirsek')]+[f'{e}_{k}' for k in 'rl' for e in ('kalca_x', 'kalca_z', 'kalca_y', 'diz', 'ayak_y', 'ayak_x')]; QS = [H.EKLEM.index(x) for x in SIRA]   # qpos sırası gövde ağacına göre, EKLEM'den farklı
def model():
    e = H.kisi(0, 0); w = f'''<mujoco><compiler angle="degree"/><option timestep=".005" iterations="8" ls_iterations="10" integrator="implicitfast" cone="pyramidal"/>
<default><geom solref=".012 1" friction="1"/></default><worldbody><geom name="yer" type="plane" size="0 0 1" contype="1" conaffinity="62"/>{e}
<body name="tepsi" pos="0 0 2"><freejoint name="tepsi"/><site name="kanca"/><geom type="sphere" size=".012" mass=".05" contype="0" conaffinity="0"/><geom type="cylinder" pos="0 0 -{IP}" size=".16 .012" mass="1.6" contype="2" conaffinity="3"/><site name="tepsi" pos="0 0 -{IP}"/></body></worldbody>
<equality><connect name="el" site1="el_r0" site2="kanca" solref=".012 1"/></equality><actuator>'''
    w += ''.join(f'<position name="{x}0" joint="{x}0" kp="{H.KP[x.split("_")[0]]}" forcerange="-{H.KP[x.split("_")[0]]*.75} {H.KP[x.split("_")[0]]*.75}"/>' for x in H.EKLEM)+'</actuator><sensor>'
    w += '<velocimeter site="kok0"/><gyro site="kok0"/><framepos objtype="site" objname="ayak_r0"/><framepos objtype="site" objname="ayak_l0"/><framezaxis objtype="body" objname="govde0"/><force site="el_r0"/><force site="el_l0"/><framepos objtype="site" objname="el_r0"/><framepos objtype="site" objname="el_l0"/><accelerometer site="tepsi"/></sensor></mujoco>'
    return mujoco.MjModel.from_xml_string(w)
class Cayci(Y.Pist):
    def __init__(s, B, seed=0):
        s.n, s.B = 1, B; s.m = model(); s.d = [mujoco.MjData(s.m) for _ in range(E.NT)]; s.ro = E.havuz(); s.r = np.random.default_rng(seed); s.nq, s.nv = s.m.nq, s.m.nv
        s.S = np.zeros((B, 1+s.nq+s.nv)); s.t = np.zeros(B); s.sens = np.zeros((B, 1, H.NS)); s.y0 = np.zeros(1); s.son = np.zeros((B, 1, E.NJ)); s.itme = 0; s.pay = np.full(B, PAY); s.f = np.tile([0., 0, 9.81], (B, 1)); s._d = mujoco.MjData(s.m); s.sifirla(np.arange(B))
    def ac(s): return s.S[:, None, 1:28], s.S[:, None, 1+s.nq:1+s.nq+26]
    def tep(s): return s.S[:, 28:1+s.nq], s.S[:, 1+s.nq+26:]
    def sifirla(s, ix, rsi=0.):
        k = len(ix)
        if not k: return
        q = np.zeros((k, s.nq)); v = np.zeros((k, s.nv)); q[:, 2] = H.BACAK+H.AYAK_H+.005; q[:, 3] = 1; q[:, 4:7] = s.r.normal(0, .01, (k, 3)); q[:, 7:27] = YON[QS]+s.r.normal(0, .04, (k, 20))
        for j in range(k): s._d.qpos[:27] = q[j, :27]; mujoco.mj_kinematics(s.m, s._d); q[j, 27:30] = s._d.site('el_r0').xpos
        q[:, 30] = 1; s.S[ix] = np.concatenate([np.zeros((k, 1)), q, v], 1); s.t[ix] = 0; s.sens[ix] = 0; s.son[ix] = 0; s.pay[ix] = PAY; s.f[ix] = [0, 0, 9.81]
    def ekse(s):  # tepsi askısının dünya yönü
        w, x, y, z = s.tep()[0][:, 3:7].T; return np.stack([2*(x*z+w*y), 2*(y*z-w*x)], -1)
    def goz(s):
        o = super().goz(); q, v = s.ac(); tq, tv = s.tep(); e = s.ekse(); g = np.zeros((s.B, 10), np.float32); g[:, 0:2] = e*3; g[:, 2:4] = tv[:, 3:5]*.3; g[:, 4:7] = s.f*[.2, .2, .1]-[0, 0, .981]; g[:, 7] = (s.pay-PAY)*40; g[:, 8] = v[:, 0, 0]
        o[:, 0, -10:] = g; return np.clip(o, -10, 10)
    def adim(s, a):
        x0 = s.S[:, 1].copy(); a = np.clip(a, -3, 3); u = np.repeat((YON+a*.7).reshape(s.B, 1, -1), E.ALT, 1); st, se = s.ro.rollout(s.m, s.d, s.S, u); s.S = st[:, -1].copy(); s.t = s.t+E.DT; kotu = ~np.isfinite(s.S).all(1); s.S[kotu] = 0; se = np.nan_to_num(se); s.sens = se[:, -1, :H.NS].reshape(s.B, 1, H.NS).copy()
        eski = s.pay.copy()
        for k in range(E.ALT): s.f += (np.clip(se[:, k, H.NS:], -80, 80)-s.f)*.08; s.pay = np.where(s.t < .35, PAY, np.maximum(s.pay, np.minimum(BR*np.hypot(s.f[:, 0], s.f[:, 1])/np.maximum(s.f[:, 2], .5), PAY+DOLU)))
        s.egik = np.hypot(s.f[:, 0], s.f[:, 1])/np.maximum(s.f[:, 2], .5); q, v = s.ac(); g, yaw = s.don(q); q = q[:, 0]; g = g[:, 0]; vx = np.clip((q[:, 0]-x0)/E.DT, -2, 2.6); dok = (s.pay-eski)/DOLU
        od = .55*np.minimum(vx, 1.3)+.1-.15*np.abs(q[:, 1])-.15*(1-np.cos(yaw[:, 0]))-.0015*((a-s.son)**2).sum((-1, -2))-.0006*(a**2).sum((-1, -2))-.35*np.minimum(s.egik, 1)**1.5-6*dok; s.son = a
        dus = (q[:, 2] < .5) | (g[:, 2] < .3) | (np.abs(q[:, 1]) > 1.2)
        if YASAK: dik = 1-2*(s.S[:, 32]**2+s.S[:, 33]**2); od = od-.6*np.clip(.9-dik, 0, 1); dus = dus | ((dik < .35) & (s.t > .5))   # döndürme yasağı: tepsi ~70 dereceyi geçerse tur biter
        bit = dus | kotu; return np.where(dus, -1., od).astype(np.float32)[:, None], bit, dus[:, None], vx[:, None]
    def cay(s): return 1-(s.pay-PAY)/DOLU
def sinav(b, n=1, B=48, sn=12, seed=99, el=True, YOL=10.):
    w = Cayci(B, seed); can = np.ones(B, bool); x = np.zeros(B); c = np.ones(B); var = np.full(B, np.nan)
    for k in range(int(sn/E.DT)):
        with torch.no_grad(): a = b.a(b.norm(torch.from_numpy(w.goz()).reshape(-1, E.NO))).numpy().reshape(B, 1, E.NJ)
        _, bit, _, _ = w.adim(a); can &= ~bit; g = can & np.isnan(var); x[g] = w.S[g, 1]; c[g] = w.cay()[g]; var[g & (x >= YOL)] = k*E.DT
    return dict(yol=round(float(x.mean()), 1), vardi=round(float((~np.isnan(var)).mean()), 2), sure=round(float(np.nanmean(var)), 1) if (~np.isnan(var)).any() else None, cay=round(float(np.where(np.isnan(var), 0, c).mean()), 2), cay_varan=round(float(c[~np.isnan(var)].mean()), 2) if (~np.isnan(var)).any() else None)
def tasi(yol, cik):  # yürüyen beyni çaycıya hazırla: tepsi girişleri sıfır etkiyle başlar
    s = torch.load(yol, weights_only=False)['son']; i = slice(E.NO-10, E.NO); s = {k: v.clone() for k, v in s.items()}
    for k in ('a.0.weight', 'v.0.weight'): s[k][:, i] = 0
    s['m'][i] = 0; s['s'][i] = .5; s['n'].fill_(2e5); torch.save(dict(son=s), cik)
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); t = int(sys.argv[1])
    if len(sys.argv) > 5: E.NT = int(sys.argv[5]); torch.set_num_threads(max(1, E.NT//2))
    h = sys.argv[3]+'.bas'; h = sys.argv[4] if os.environ.get('SURDUR') else (tasi(sys.argv[4], h), h)[1]; E.Dunya = lambda n, B, *a: Cayci(B, t); E.sinav = sinav; ms = torch.manual_seed; ms(t); torch.manual_seed = lambda s: ms(t*100+s); E.egit(1, float(sys.argv[2]), sys.argv[3], h)
