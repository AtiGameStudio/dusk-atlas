"""Fizik motorunda halay: eklemli dansçı + 8 vuruşluk halay figürü (referans).
Yön: dansçı +x'e bakar, sol = +y, halay sağa (−y) yürür. Boy ~1,7 m."""
import os, numpy as np, mujoco
TEKME = float(os.environ.get('TEKME', 0))   # 1: tekme yüksek ve ek ödüllü (halay eğitiminin ikinci yarısı)
VURUS = .5; TUR = 8 * VURUS; ARA = .82          # sn, sn, m
KALCA_Y, UYLUK, BALDIR, AYAK_H = .10, .40, .40, .07
BACAK = UYLUK + BALDIR
EKLEM = ['bel_x', 'bel_y'] + [f'{e}_{s}' for s in 'rl' for e in ('kalca_x', 'kalca_z', 'kalca_y', 'diz', 'ayak_y', 'ayak_x')] + [f'{e}_{s}' for s in 'rl' for e in ('omuz_x', 'omuz_y', 'dirsek')]
KP = dict(bel=260, kalca=260, diz=260, ayak=110, omuz=50, dirsek=35); NJ = len(EKLEM)
def kisi(i, y, kutle=1., gobek=1.):
    j = lambda ad, ax, r: f'<joint name="{ad}{i}" axis="{ax}" range="{r}" damping="{KP[ad.split("_")[0]]*.075:.2f}" armature=".02"/>'
    g = f'contype="{1<<(i+1)}" conaffinity="{(62^(1<<(i+1)))|1}"'
    def bacak(s):
        k = -1 if s == 'r' else 1
        return f'''<body name="uyluk_{s}{i}" pos="0 {k*KALCA_Y} -.04">{j('kalca_x_'+s,'1 0 0','-50 50')}{j('kalca_z_'+s,'0 0 1','-35 35')}{j('kalca_y_'+s,'0 1 0','-110 40')}
<geom type="capsule" fromto="0 0 0 0 0 -{UYLUK}" size=".065" mass="7" {g}/>
<body name="baldir_{s}{i}" pos="0 0 -{UYLUK}">{j('diz_'+s,'0 1 0','0 140')}<geom type="capsule" fromto="0 0 0 0 0 -{BALDIR}" size=".05" mass="3.4" {g}/>
<body name="ayak_{s}{i}" pos="0 0 -{BALDIR}">{j('ayak_y_'+s,'0 1 0','-50 50')}{j('ayak_x_'+s,'1 0 0','-25 25')}<geom type="box" pos=".045 0 -.045" size=".125 .05 .025" mass="1.2" friction="1.1" {g}/><site name="ayak_{s}{i}" pos=".03 0 -.07"/></body></body></body>'''
    def kol(s):
        k = -1 if s == 'r' else 1
        return f'''<body name="kol_{s}{i}" pos="0 {k*.20} .36">{j('omuz_x_'+s,'1 0 0','-170 40' if s=='r' else '-40 170')}{j('omuz_y_'+s,'0 1 0','-120 60')}<geom type="capsule" fromto="0 0 0 0 0 -.27" size=".042" mass="2" {g}/>
<body name="onkol_{s}{i}" pos="0 0 -.27">{j('dirsek_'+s,'0 1 0','-140 0')}<geom type="capsule" fromto="0 0 0 0 0 -.23" size=".036" mass="1.3" {g}/>
<body name="el_{s}{i}" pos="0 0 -.27"><geom type="sphere" size=".048" mass=".4" contype="0" conaffinity="0"/><site name="el_{s}{i}"/></body></body></body>'''
    return f'''<body name="kok{i}" pos="0 {y} {BACAK+AYAK_H+.04}"><freejoint name="kok{i}"/><geom type="capsule" fromto="0 -.07 0 0 .07 0" size=".10" mass="{9*kutle}" {g}/><site name="kok{i}"/>
<body name="govde{i}" pos="0 0 .10">{j('bel_x','1 0 0','-30 30')}{j('bel_y','0 1 0','-20 45')}<geom type="capsule" fromto="0 0 .06 0 0 .30" size="{.125*gobek:.3f}" mass="{24*kutle}" {g}/><geom type="sphere" pos="0 0 .58" size=".115" mass="4" {g}/>
{kol('r')}{kol('l')}</body>{bacak('r')}{bacak('l')}</body>'''
KUTLE = [1., .9, 1.7, 1., .8]; GOBEK = [1., 1., 1.35, 1., .95]   # halaybaşı, abla, dayı, damat, yeğen
def model(n=1, el=True):
    ks = [0] if n == 1 else range(n)
    x = f'''<mujoco><compiler angle="degree"/><option timestep=".005" iterations="6" ls_iterations="8" integrator="implicitfast" cone="pyramidal"/>
<default><geom solref=".012 1" friction="1"/></default><worldbody><geom name="yer" type="plane" size="0 0 1" contype="1" conaffinity="62"/>
{''.join(kisi(i, i*ARA, KUTLE[i] if n>1 else 1, GOBEK[i] if n>1 else 1) for i in ks)}</worldbody>'''
    if n > 1 and el: x += '<equality>' + ''.join(f'<connect name="el{i}" site1="el_l{i}" site2="el_r{i+1}" solref=".025 1"/>' for i in range(n-1)) + '</equality>'
    x += '<actuator>' + ''.join(f'<position name="{e}{i}" joint="{e}{i}" kp="{KP[e.split("_")[0]]*(1.25 if n>1 and KUTLE[i]>1.3 else 1)}" ctrllimited="false" forcerange="-{KP[e.split("_")[0]]*.75} {KP[e.split("_")[0]]*.75}"/>' for i in ks for e in EKLEM) + '</actuator>'
    x += '<sensor>' + ''.join(f'<velocimeter site="kok{i}"/><gyro site="kok{i}"/><framepos objtype="site" objname="ayak_r{i}"/><framepos objtype="site" objname="ayak_l{i}"/><framezaxis objtype="body" objname="govde{i}"/><force site="el_r{i}"/><force site="el_l{i}"/><framepos objtype="site" objname="el_r{i}"/><framepos objtype="site" objname="el_l{i}"/>' for i in ks) + '</sensor></mujoco>'
    return mujoco.MjModel.from_xml_string(x)
NS = 27  # kişi başına sensör
# --- figür: 8 vuruş. sağ yana, sol kapat, sağ yana, sol tekme, sol bas, sağ tekme, çök, kalk
D = .30
def yumus(u): u = np.clip(u, 0, 1); return u*u*(3-2*u)
def figur(t):
    """t (dizi) -> pelvis y,z ; ayak hedefleri (x,y,z,burun) r,l ; dünya koordinatı, tur başına -2D ilerler"""
    t = np.asarray(t, float); tur = np.floor(t/TUR); b = (t/VURUS) % 8; ileri = -2*D*tur
    n = b.shape; sx = np.zeros(n); sz = np.zeros(n); sy = np.zeros(n); lx = sx.copy(); lz = sz.copy(); ly = sy.copy(); sp = sx.copy(); lp = sx.copy()
    R0, L0 = -KALCA_Y, KALCA_Y
    def adim(b0, y0, y1, b, h=.09): u = (b-b0-.1)/.75; return y0+(y1-y0)*yumus(u), h*np.sin(np.pi*np.clip(u, 0, 1))
    y, z = adim(0, R0, R0-D, b); sy = y; sz = sz+z*(b < 1)
    y, z = adim(1, L0, L0-D, b); ly = y; lz = lz+z*((b >= 1) & (b < 2))
    y, z = adim(2, 0, -D, b); sy = sy+y; sz = sz+z*((b >= 2) & (b < 3))
    u = np.clip((b-3)/1., 0, 1); k = np.sin(np.pi*u)**1.2*(b < 4); lx = lx+(.36+TEKME*.08)*k; lz = lz+(.24+TEKME*.12)*k; lp = -.3*k
    y, z = adim(4, 0, -D, b); ly = ly+y; lz = lz+z*((b >= 4) & (b < 5))
    u = np.clip(b-5, 0, 1); k = np.sin(np.pi*u)**1.2*((b >= 5) & (b < 6)); sx = sx+(.36+TEKME*.08)*k; sz = sz+(.24+TEKME*.12)*k; sp = -.3*k
    # pelvis: ağırlık destek ayağına, her vuruşta hafif yaylanma
    B = np.array([0, .25, .9, 1.25, 1.95, 2.3, 2.9, 3.3, 3.9, 4.25, 4.95, 5.25, 5.9, 6.3, 7, 8])
    P = np.array([0, L0*.75, -D*.55, R0-D+.02, R0-D+.03, L0-D-.03, -1.5*D, R0-2*D+.03, R0-2*D+.03, R0-2*D+.04, L0-2*D-.05, L0-2*D-.03, L0-2*D-.03, -2*D, -2*D, -2*D])
    py = np.interp(b, B, P); pz = BACAK+AYAK_H-.055-.018*np.cos(2*np.pi*b); c = np.sin(np.pi*np.clip((b-6)/2, 0, 1))**2; pz = pz-.15*c
    return py+ileri, pz, (sx, sy+ileri, sz, sp), (lx, ly+ileri, lz, lp), c
def _yumusat(f, T=np.linspace(0, TUR, 240, endpoint=False)): return T
def bacak_ik(px, py, pz, ax, ay, az, burun, s):
    """pelvis merkezi → ayak bileği (taban z=0 iken bilek AYAK_H)."""
    k = -1 if s == 'r' else 1; dx = ax-px; dy = ay-(py+k*KALCA_Y); dz = az+AYAK_H-pz
    rol = np.arctan2(dy, -dz); L = np.hypot(dy, dz); r = np.clip(np.hypot(dx, L), .3, BACAK*.999)
    diz = np.pi-np.arccos(np.clip((UYLUK**2+BALDIR**2-r**2)/(2*UYLUK*BALDIR), -1, 1)); a = np.arctan2(dx, L)
    kal = -(a+np.arcsin(np.clip(BALDIR*np.sin(diz)/r, -1, 1))); return rol, 0*rol, kal, diz, -(kal+diz)+burun, -rol
NF = 240
def tablo():
    """bir turun referansı: eklem açıları [NF,NJ], pelvis (y,z), ayak konumları pelvise göre"""
    t = np.arange(NF*3)*TUR/NF; py, pz, R, L, c = figur(t)
    kr = np.exp(-.5*(np.arange(-12, 13)/4.)**2); kr /= kr.sum(); tr = -2*D*t/TUR
    pyy = np.convolve(np.pad(py-tr, 12, mode='wrap'), kr, 'valid')+tr; pzz = np.convolve(np.pad(pz, 12, mode='wrap'), kr, 'valid')
    q = np.zeros((NF*3, NJ)); q[:, 1] = .06+.22*c
    q[:, 2:8] = np.stack(bacak_ik(0, pyy, pzz, *R, 'r'), 1); q[:, 8:14] = np.stack(bacak_ik(0, pyy, pzz, *L, 'l'), 1)
    q[:, 14] = -.42; q[:, 17] = .42; q[:, 16] = q[:, 19] = -.25
    m = slice(NF, 2*NF); ay = np.stack([R[0], R[1]-pyy, R[2], L[0], L[1]-pyy, L[2]], 1)[m]; ay[:, [0, 3]] += .03
    return dict(q=q[m], py=pyy[m]+2*D, pz=pzz[m]+.04, vy=np.gradient(pyy, TUR/NF)[m], vz=np.gradient(pzz, TUR/NF)[m], ay=ay, dq=np.gradient(q, TUR/NF, axis=0)[m])
if __name__ == '__main__':
    R = tablo(); print('eklem aralığı', dict(zip(EKLEM, zip(np.degrees(R['q'].min(0)).round(), np.degrees(R['q'].max(0)).round()))))
    for n in (1, 5): m = model(n); print(n, 'nq', m.nq, 'nu', m.nu, 'nsens', m.nsensordata, 'kütle', m.body_mass.sum())
