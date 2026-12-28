"""US 556,248 (10 Mart 1896, James C. Boyle): kendi kendine selam veren şapka. Mermer büst üstünde, patentteki parçalarla.
Yerel düzlem: u ileri (-y), z yukarı. Numaralar patentteki parça numaraları."""
from kit import *
SURE, FPS = 33.6, 24
POZLAMA = .5
VARLIK = [('model', 'marble_bust_01', '2k'), ('doku', 'kitchen_wood', '4k'), ('hdri', 'brown_photostudio_02', '2k')]
YC, ZM, ZS = -1.35, 52.35, 47.0  # post ekseni, mekanizma tabanı, şapka kenarı
RX, RY = 9.3, 10.5
FI = lambda x: math.radians(x)
def prizma(pts, x0, x1, m, ust, delik=None, **k):  # (u,z) çokgeni x boyunca kalınlaştırır; delik verilirse çerçeve
    n = len(pts); v = [(x, -u, z) for x in (x0, x1) for u, z in pts]; f = [(i, (i+1) % n, n + (i+1) % n, n + i) for i in range(n)]
    if delik:
        v += [(x, -u, z) for x in (x0, x1) for u, z in delik]; f += [(2*n + i, 3*n + i, 3*n + (i+1) % n, 2*n + (i+1) % n) for i in range(n)]
        for a in (0, 1): f += [(a*n + i, a*n + (i+1) % n, (2+a)*n + (i+1) % n, (2+a)*n + i) for i in range(n)]
    else: f += [tuple(range(n)), tuple(range(n, 2*n))[::-1]]
    me = bpy.data.meshes.new('prz'); me.from_pydata(v, [], f); me.validate(); me.update()
    import bmesh; b = bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free()
    o = nesne('prz', me, m, ust=ust, duz=False, **k); q = o.modifiers.new('p', 'BEVEL'); q.width = .025; q.segments = 2; q.limit_method = 'ANGLE'; return o
def disli(r, n, x0, x1, m, ust, kol=5):
    p = []; h = 2 * pi * r / n * .36
    for i in range(n):
        for d, q in ((-.27, -h * .55), (-.13, h * .55), (.13, h * .55), (.27, -h * .55)): a = 2 * pi * (i + d) / n; p.append(((r + q) * math.cos(a), (r + q) * math.sin(a)))
    ic = [(r * .72 * math.cos(math.atan2(z, u)), r * .72 * math.sin(math.atan2(z, u))) for u, z in p]
    prizma(p, x0, x1, m, ust, ic)
    for j in range(kol): a = 2 * pi * j / kol; cubuk((x0*.5 + x1*.5, 0, 0), (x0*.5 + x1*.5, -r * .76 * math.cos(a), r * .76 * math.sin(a)), r * .07, m, ust, 10)
    silindir(r * .2, x1 - x0 + .08, m, .02, ust=ust, yer=(x0 - .04, 0, 0), don=(0, pi/2, 0), n=24)
def kol_(L, w0, w1, x0, x1, m, ust, uc=None):  # u yönünde uzanan kol
    p = [(-w0 * math.sin(a), w0 * math.cos(a)) for a in np.linspace(0, pi, 12)] + [(L + w1 * math.sin(a), -w1 * math.cos(a)) for a in np.linspace(0, pi, 12)]; return prizma(p, x0, x1, m, ust)
def supur(kes, a0, a1, m, ust, n=96, kenar=0., duz=True):  # (offset,z) kapalı kesiti oval şapka çevresinde süpürür
    tam = abs(a1 - a0 - 2 * pi) < 1e-6; N = n if tam else n + 1; k = len(kes); v = []
    for i in range(N):
        a = a0 + (a1 - a0) * i / n
        for o, z in kes: s = max(1e-3, 1 + o / 9.9); v.append((RX * s * math.cos(a), RY * s * math.sin(a), z + kenar * max(0, o / 4.6) ** 1.6 * math.cos(a) ** 2))
    f = [(i*k + j, ((i+1) % N)*k + j, ((i+1) % N)*k + (j+1) % k, i*k + (j+1) % k) for i in range(n) for j in range(k)]
    if not tam: f += [tuple(range(k)), tuple(range(n*k, n*k + k))[::-1]]
    me = bpy.data.meshes.new('sp'); me.from_pydata(v, [], f); me.update(); o = nesne('sp', me, m, ust=ust, duz=duz)
    if not tam: me.materials.append(mat('kesit', (.42, .05, .035), .8)); me.polygons[-1].material_index = me.polygons[-2].material_index = 1; me.polygons[-1].use_smooth = me.polygons[-2].use_smooth = False
    return o
DIS = [(4.6, .95), (4.2, .5), (3.2, .15), (1.8, 0), (.5, .02), (.1, .2), (0, .6), (.02, 2), (0, 4.2), (-.25, 6.3), (-.9, 8.3), (-2.1, 9.9), (-3.8, 10.9), (-6, 11.4), (-9.89, 11.6)]
IC = [(-9.89, 11.32), (-5.9, 11.12), (-3.95, 10.65), (-2.35, 9.72), (-1.18, 8.2), (-.53, 6.25), (-.28, 4.2), (-.26, 2), (-.28, .5), (-.1, -.12), (.4, -.26), (1.8, -.27), (3.3, -.12), (4.35, .28), (4.75, .8)]
def yumusak(P, k=5):  # profil noktalarını Catmull-Rom ile inceltir
    Q_ = [P[0]] + P + [P[-1]]; o = []
    for a, b, c, d in zip(Q_, Q_[1:], Q_[2:], Q_[3:]):
        for j in range(k): u = j / k; o.append(tuple(.5 * (2*b[i] + (c[i] - a[i]) * u + (2*a[i] - 5*b[i] + 4*c[i] - d[i]) * u*u + (3*b[i] - a[i] - 3*c[i] + d[i]) * u**3) for i in (0, 1)))
    return o + [P[-1]]
DIS, IC = [(max(-9.89, o), z) for o, z in yumusak(DIS)], [(max(-9.89, o), z) for o, z in yumusak(IC)]
def sapka(yari):
    k = bosluk('sapka'); K_ = mat('kece', (.022, .018, .017), .85, tumsek=.35, ts=14); b = K_.node_tree.nodes['Principled BSDF']; b.inputs['Sheen Weight'].default_value = .6; b.inputs['Sheen Roughness'].default_value = .4
    a = (pi/2, 3*pi/2) if yari else (0, 2*pi); supur(DIS + IC, *a, K_, k, kenar=1.5); KR = mat('kurdele', (.16, .015, .02), .35, cila=.1, tumsek=.12, ts=20)
    supur([(.03, .55), (.09, .6), (.11, 1.5), (.09, 2.75), (.03, 2.8)], *a, KR, k); supur([(4.55, .98), (4.78, .9), (4.8, .72), (4.62, .62)], *a, KR, k, kenar=1.5)
    if not yari: kutu(.5, 1.7, 1.5, KR, ust=k, yer=(RX + .15, .5, 1.65), pah=.18); kutu(.6, .6, 1.7, KR, ust=k, yer=(RX + .2, .5, 1.65), pah=.15)
    return k
def kur():
    global S; S = type('S', (), {})(); isik('brown_photostudio_02', .5, 1.2); pencere((55, -45, 85), (0, 0, 45), (45, 45), 52000, (1, .94, .85)); pencere((-60, 20, 60), (0, 0, 45), (30, 60), 26000, (.75, .85, 1)); pencere((30, 60, 70), (0, 0, 50), (20, 40), 20000, (1, .85, .65))
    d = os.path.join(VAR, 'kitchen_wood/textures'); g = lambda k: next(os.path.join(d, f) for f in os.listdir(d) if k in f); kutu(240, 140, 4, dokulu('masa', g('_diff_'), g('_rough_'), g('_nor_gl'), 1/75), pah=.5, yer=(0, 0, -2))
    D = mat('duvar', (.018, .06, .062), .8, tumsek=.1, ts=.6); kutu(4, 500, 320, D, yer=(-75, 0, 120)); kutu(500, 4, 320, D, yer=(0, 95, 120))
    S.bust = bosluk('bust', None, (0, -5.4, 0)); T = os.path.join(VAR, 'marble_bust_01/textures/marble_bust_01_%s_2k.jpg'); fs = os.listdir(os.path.dirname(T)); bul = lambda *k: os.path.join(os.path.dirname(T), next(f for f in fs if any(q in f for q in k)))
    G = gltf_parca('marble_bust_01', 1, lambda a, b, p: 'b'); mm = dokulu('mermer', bul('_diff'), bul('_arm', '_rough'), bul('_nor')); nesne('bm', G['b'], mm, ust=S.bust, yer=(0, 5.4, 2.83))
    # patent kâğıdı (gerçek 1896 çizimi), arkada çerçeveli
    ft = bpy.data.materials.new('patent'); ft.use_nodes = True; n = ft.node_tree; b = n.nodes['Principled BSDF']; r = resim(n, os.path.join(K, 'doku/us556248.png')); mx = n.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = (.035, .02, .012, 1); mx.inputs[7].default_value = (.62, .5, .33, 1); n.links.new(r.outputs[0], mx.inputs[0]); n.links.new(mx.outputs[2], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .8
    c = bosluk('cer', None, (-52, 25, 62)); c.rotation_quaternion = Q((0, 0, 1), 0); en, by = 44., 44 * bpy.data.images[-1].size[1] / bpy.data.images[-1].size[0] if False else 62.
    me = bpy.data.meshes.new('kg'); me.from_pydata([(0, -en/2, -by/2), (0, en/2, -by/2), (0, en/2, by/2), (0, -en/2, by/2)], [], [(0, 1, 2, 3)]); l = me.uv_layers.new(); l.data.foreach_set('uv', [0, 0, 1, 0, 1, 1, 0, 1]); me.update(); nesne('kg', me, ft, ust=c, duz=False)
    AH = mat('cerceve', (.12, .05, .02), .35, cila=.6)
    for y, z, a_, b_ in ((0, by/2 + 1, en + 5, 2.4), (0, -by/2 - 1, en + 5, 2.4), (en/2 + 1, 0, 2.4, by), (-en/2 - 1, 0, 2.4, by)): kutu(2, a_, b_, AH, ust=c, yer=(.4, y, z), pah=.4)
    PR, CE, ÇL = mat('pirinc', (.78, .5, .16), .24, 1, tumsek=.05, ts=6), mat('celik', (.5, .52, .55), .22, 1), mat('mavi', (.08, .13, .3), .25, 1)
    KZ = mat('kvida', (.75, .012, .012), .22, .35, cila=.9)
    m = S.mek = bosluk('mek', S.bust, (0, YC + 2.2 + 5.4, ZM)); S.par = {}
    def parca(ad, uz, z): S.par[ad] = o = bosluk(ad, m); o['d'] = (uz[0], -uz[1], uz[2]); return o
    # 11 parmaklar
    p = parca('parmak', (0, 0, 9), 0); C = V((-.3, -1.3, 41.9)); A = V((9.62, 11.5, 9.85)); of = V((0, YC + 2.2, ZM))
    for az in (-90, -20, 20, 90, 160, 200):
        a = FI(az + 90 if False else az); pts = []
        for th in np.linspace(0, 1, 26): t = FI(4 + 62 * th); q = C + V((A.x * math.sin(t) * math.sin(a), -A.y * math.sin(t) * math.cos(a), A.z * math.cos(t))); q.z += .75 * (1 - ss(0, .35, th)); pts.append(q - of)
        yan = V((math.cos(a), math.sin(a), 0)); v, f = [], []
        for i, q in enumerate(pts):
            w = .42 - .12 * i / 25; no = (pts[min(25, i+1)] - pts[max(0, i-1)]).cross(yan).normalized(); no = -no if no.z < 0 else no
            v += [q - yan * w, q + yan * w, q + yan * w + no * .1, q - yan * w + no * .1]
        for i in range(25): f += [(4*i + j, 4*i + (j+1) % 4, 4*i + 4 + (j+1) % 4, 4*i + 4 + j) for j in range(4)]
        me = bpy.data.meshes.new('pr'); me.from_pydata(v, [], f); me.update(); nesne('pr', me, CE, ust=p); e = pts[-1]; no = ((e + of) - C).normalized(); s = silindir(.72, .14, CE, .05, ust=p, yer=e); s.rotation_mode = 'QUATERNION'; s.rotation_quaternion = V((0, 0, 1)).rotation_difference(no)
    silindir(1.0, .35, PR, .05, ust=p, yer=(0, 0, -.32))
    # 10 kasa (önü açık)
    def dis_(b): return [(2.75 - b, .0 + b), (2.75 - b, 3.75 - b)] + [(-1.1 + (1.88 - b) * math.cos(a), 1.875 + (1.875 - b) * math.sin(a)) for a in np.linspace(pi/2, 3*pi/2, 30)]
    p = parca('kasa', (-1, -9, 3), 0); prizma(dis_(0), -.95, -.85, PR, p); prizma(dis_(0), -.9, .28, PR, p, dis_(.1))
    for u, z in ((2.55, .2), (2.55, 3.55), (-1.1, 3.62), (-1.1, .13)): silindir(.09, .05, CE, .02, ust=p, yer=(.27, -u, z), don=(0, pi/2, 0), n=16)
    # 16 yay, 18 büyük dişli, 17 mil
    p = parca('yay', (-7, 0, 1), 0); S.yay = bosluk('yy', p, (0, 1.15, 1.9)); sp = [((.22 + 1.28 * (q / 260)) * math.cos(q / 260 * 2 * pi * 8), (.22 + 1.28 * (q / 260)) * math.sin(q / 260 * 2 * pi * 8)) for q in range(261)]; v, f = [], []
    for u, z in sp: h = math.hypot(u, z); v += [(-.78, -u, z), (-.2, -u, z), (-.2, -u * (1 + .035/h), z * (1 + .035/h)), (-.78, -u * (1 + .035/h), z * (1 + .035/h))]
    for i in range(260): f += [(4*i + j, 4*i + (j+1) % 4, 4*i + 4 + (j+1) % 4, 4*i + 4 + j) for j in range(4)]
    me = bpy.data.meshes.new('yay'); me.from_pydata(v, [], f); me.update(); nesne('yay', me, ÇL, ust=S.yay)
    S.w18 = bosluk('w18', p, (0, 1.15, 1.9)); disli(1.15, 34, -.08, .08, PR, S.w18, 5); silindir(.11, 1.5, CE, .03, ust=S.w18, yer=(-1.1, 0, 0), don=(0, pi/2, 0)); S.kur = S.w18
    # 24, 25 dişliler + 27, 28 kollar
    p = parca('disli', (8, 0, 2), 0); S.w24 = bosluk('w24', p, (0, -.3, 1.6)); disli(.75, 22, .42, .56, PR, S.w24, 4); disli(.35, 11, -.1, .1, CE, S.w24, 0); silindir(.07, 1.0, CE, .02, ust=S.w24, yer=(-.3, 0, 0), don=(0, pi/2, 0))
    S.w25 = bosluk('w25', p, (0, -.4, 3.1)); disli(.75, 22, .42, .56, PR, S.w25, 4); silindir(.07, .6, CE, .02, ust=S.w25, yer=(.25, 0, 0), don=(0, pi/2, 0))
    k = bosluk('k27', S.w25); k.rotation_quaternion = Q((1, 0, 0), -pi); kol_(2.72, .17, .08, .64, .74, KZ, k); k = bosluk('k28', S.w25); k.rotation_quaternion = Q((1, 0, 0), pi/2); kol_(1.28, .17, .08, .64, .74, KZ, k)
    # 15 kılavuz levha
    p = parca('levha', (0, 8, 0), 0); S.lev = bosluk('lev', p); prizma([(1.75, .35), (2.65, .35), (2.65, 4.75), (1.75, 4.75)], .36, .44, CE, S.lev, [(2.06, .75), (2.34, .75), (2.34, 4.5), (2.06, 4.5)]); silindir(.07, .5, CE, .02, ust=S.lev, yer=(.36, -1.6, 2.35), don=(0, pi/2, 0), n=14); prizma([(1.52, 2.22), (1.8, 2.22), (1.8, 2.48), (1.52, 2.48)], .36, .44, CE, S.lev)
    # 14 mil + 12 yay parça: şapkayla döner
    p = parca('post', (0, 0, 10), 0); S.post = bosluk('post', p, (0, -2.2, 0)); silindir(.17, 4.75, CE, .03, ust=S.post, yer=(0, 0, .5), n=24); silindir(.4, .4, PR, .06, ust=S.post, yer=(0, 0, 4.85), n=28); S.pim = cubuk((0, 0, 1.5), (.95, 0, 1.5), .075, KZ, S.post, 14)
    v, f = [], []; tz = ZS + 11.2 - ZM
    for i in range(41): a = FI(-90 + 180 * i / 40); q = V((0, (RY - .75) * math.sin(a), 5.2 + (tz - 5.2 - .02) * 0 - 9.0 * (1 - math.cos(a) ** .8 if math.cos(a) > 1e-6 else 1))); v += [(-.35, q.y, q.z), (.35, q.y, q.z), (.35, q.y, q.z + .08), (-.35, q.y, q.z + .08)]
    for i in range(40): f += [(4*i + j, 4*i + (j+1) % 4, 4*i + 4 + (j+1) % 4, 4*i + 4 + j) for j in range(4)]
    me = bpy.data.meshes.new('yy'); me.from_pydata(v, [], f); me.update(); nesne('yy', me, CE, ust=S.post)
    for q in (-1, 1): kutu(.7, .3, .9, PR, ust=S.post, yer=(0, q * (RY - .72), -3.75), pah=.08)
    # 29,30,31,32 ağırlık ve çubuklar
    p = parca('agir', (0, 9, 1), 0); X = .72; cubuk((.35, -2.75, 2.6), (.35, -3.9, 2.6), .09, PR, p); cubuk((.35, -3.9, 2.6), (.9, -3.9, 2.6), .08, CE, p)
    S.k29 = bosluk('k29', p, (X, -3.9, 2.6)); cubuk((0, 0, 1.3), (0, 0, -1.4), .075, CE, S.k29); kapsul(.5, .5, 0, .001, PR, n=36, ust=S.k29, yer=(0, 0, -1.75)); silindir(.12, .16, PR, .03, ust=S.k29, yer=(-.08, 0, 1.3), don=(0, pi/2, 0), n=16)
    S.k32 = bosluk('k32', p, (X + .12, 2.6, 2.2)); cubuk((0, 0, 1.7), (0, 0, -1.25), .08, CE, S.k32); silindir(.13, .3, PR, .03, ust=S.k32, yer=(-.2, 0, 0), don=(0, pi/2, 0), n=16); silindir(.12, .16, PR, .03, ust=S.k32, yer=(-.08, 0, 1.7), don=(0, pi/2, 0), n=16)
    for z in (.9, -1.15): cubuk((-.25, 0, z), (.05, 0, z), .07, KZ, S.k32, 12)
    S.rod = cubuk((0, 0, 0), (0, 0, 1), .06, CE, p, 12)
    # şapkalar
    S.sp = [sapka(0), sapka(1)]; S.anahtar = bosluk('an', None); 
    lv = S.lvh = bosluk('lvh', S.sp[0]); BE, YZ = mat('tabela', (.8, .7, .48), .6), mat('yazi', (.5, .02, .015), .5); kutu(.35, 13.5, 5.6, BE, ust=lv, yer=(0, 0, 4.6), pah=.12); kutu(.45, 14.1, .35, AH, ust=lv, yer=(0, 0, 7.4), pah=.1); kutu(.45, 14.1, .35, AH, ust=lv, yer=(0, 0, 1.8), pah=.1); cubuk((0, -3, -.8), (0, -3, 2), .16, AH, lv); cubuk((0, 3, -.8), (0, 3, 2), .16, AH, lv)
    fo = bpy.data.fonts.load(os.path.join(K, '../iso/lib/yazi/BreeSerif.ttf'))
    for q in (-1, 1):
        for i, (s, b_) in enumerate((('YOUR AD', 2.5), ('HERE', 2.5))): cu = bpy.data.curves.new('yz', 'FONT'); cu.body = s; cu.font = fo; cu.size = b_; cu.align_x = 'CENTER'; cu.extrude = .03; o = bpy.data.objects.new('yz', cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(YZ); o.parent = lv; o.location = (q * .2, 0, 4.95 - i * 2.35); o.rotation_euler = (pi/2, 0, q * pi/2)
    kapsul(.09, .09, -.05, .05, KZ, ust=lv, yer=(.2, 6.3, 6.8)); S.kam = Kamera(120, .16); S.kam.c.sensor_height = 72
    al = lambda o: [o] + [x for c in o.children for x in al(c)]; S.g0 = [x for x in al(S.sp[0]) if x.type != 'EMPTY' and x not in al(lv)]; S.g1 = [x for x in al(S.sp[1]) if x.type != 'EMPTY']; S.gl = [x for x in al(lv) if x.type != 'EMPTY']; S.gm = [x for x in al(m) if x.type != 'EMPTY']
    S.hareketli = [S.bust, *S.par.values(), S.w18, S.w24, S.w25, S.lev, S.post, S.k29, S.k32, S.rod, *S.sp, lv, S.yay, *S.kam.hep]
# eğil(başla,bitir) doğrul(başla,bitir) kaldır(başla,bitir) dönüş sonu, iniş sonu
DON = [(.35, .8, 1.1, 1.5, 1.4, 1.95, 2.75, 3.0), (15.6, 16.7, 19.7, 20.7, 20.5, 23.2, 25.4, 25.75), (26.95, 27.3, 27.5, 27.85, 27.75, 28.15, 28.75, 28.95), (31.0, 31.35, 31.6, 31.95, 31.85, 32.3, 33.0, 33.2)]
BET = FI(17)
def durum(t):
    b = f = sp = h = 0.
    for e0, e1, d0, d1, k0, k1, s1, i1 in DON:
        if t < e0 or t > i1 + .6: continue
        b = BET * (ss(e0, e1, t) - ss(d0, d1, t)); f = 33 * ss(e0 + (e1 - e0) * .55, e0 + (e1 - e0) * .8, t); k = yol([(k0, 0.), (k1, 1.)], t); f += 192 * k; f += 135 * ss(k1, s1, t); sp = 2 * pi * ss(k1 - .02, s1, t)
        pl = max(0, min(1.0, 3.1 + 1.2 * math.sin(FI(min(f, 160) - 90)) - 2.42)) if f > 60 else 0.
        pi_ = 3.1 + 1.8 * math.tan(FI(max(-45, min(f - 180, 45)))) - 1.5 - .0 if f > 130 else 0.; h = max(pl, min(3.3, pi_), 0)
        if t > s1: x = (t - s1) / (i1 - s1); h = 3.3 * max(0, 1 - x * x) if x < 1 else .22 * math.sin(pi * min(1, (x - 1) / .9)) * (x < 1.9); pl *= max(0, 1 - x)
        return b, f, sp, h, pl
    return b, 0., sp, h, 0.
KURULUM = {'parmak': (7.9, 9.0), 'kasa': (10.7, 11.5), 'yay': (11.2, 12.0), 'disli': (12.0, 12.8), 'levha': (12.5, 13.2), 'post': (12.9, 13.6), 'agir': (13.3, 14.1)}
KAMS = [(0, 3.55, [(0, (0, -2, 45, 62, 5, 128)), (3.55, (0, -1.5, 46, 68, 6, 118))]), (3.55, 7.45, [(3.55, (-10, 4, 47, 80, 5, 150)), (7.45, (-6, 2, 49, 84, 5, 130))]), (7.45, 10.7, [(7.45, (0, -1, 48, 72, 14, 112)), (10.7, (0, -1, 50, 78, 16, 84))]), (10.7, 15.2, [(10.7, (0, 0, 53, 68, 12, 58)), (15.2, (0, -.4, 54.2, 84, 7, 40))]),
        (15.2, 19.5, [(15.2, (0, -1.0, 54.2, 86, 5, 41)), (17.6, (0, -1.9, 53.9, 84, 4, 36)), (19.5, (0, -1.2, 54.2, 86, 4, 40))]), (19.5, 26.8, [(19.5, (0, -.8, 54.3, 86, 4, 43)), (22.0, (0, -1, 55, 82, 4, 48)), (24.2, (0, -1.4, 53, 70, 6, 78)), (26.8, (0, -1.4, 52, 66, 7, 86))]), (26.8, 29.1, [(26.8, (0, -2, 45, 32, 4, 124)), (29.1, (0, -2, 45.5, 28, 4, 116))]), (29.1, 99, [(29.1, (0, -1.5, 52, 84, 4, 132)), (33.6, (0, -1.5, 53, 76, 5, 120))])]
def kare(t):
    b, f, sp, h, pl = durum(t); S.bust.rotation_quaternion = Q((1, 0, 0), b); S.bust.location = (0, -5.4, 0)
    for ad, o in S.par.items(): a, c = KURULUM[ad]; x = 1 - ss5(a, c, t) if 3.6 < t else 0; o.location = V(o['d']) * x * (1.6 if ad != 'parmak' else 1.3)
    r = FI(f); S.w25.rotation_quaternion = Q((1, 0, 0), -r); S.w24.rotation_quaternion = Q((1, 0, 0), r + pi/22); S.w18.rotation_quaternion = S.yay.rotation_quaternion = Q((1, 0, 0), -r * .35/1.15 + (3 * pi * ss(14.0, 15.1, t)))
    S.lev.location = (0, 0, pl); S.post.location = (0, -2.2, h); S.post.rotation_quaternion = Q((0, 0, 1), -sp)
    S.k29.rotation_quaternion = Q((1, 0, 0), -b); top = V((.72, -3.9 + 1.3 * math.sin(b), 2.6 + 1.3 * math.cos(b))); g = math.asin(max(-1, min(1, (top.y + 3.9) / 1.7))); S.k32.rotation_quaternion = Q((1, 0, 0), -g); ger(S.rod, top, V((.84, 2.6 + 1.7 * math.sin(g), 2.2 + 1.7 * math.cos(g))))
    R = Matrix.Translation((0, -5.4, 0)) @ Matrix.Rotation(b, 4, 'X'); M = R @ Matrix.Translation((0, YC + 5.4, ZS + h)) @ Matrix.Rotation(-sp, 4, 'Z')
    for i, o in enumerate(S.sp):
        e = Matrix.Identity(4)
        if i == 0 and t < 10: x = ss5(7.45, 8.3, t); e = Matrix.Translation((0, 6 * x, 42 * x)) @ Matrix.Rotation(-.5 * x, 4, 'X')
        if i == 1: x = 1 - ss5(19.45, 20.45, t); e = Matrix.Translation((0, 0, 24 * x))
        l, q, _ = (e @ M).decompose(); o.location = l; o.rotation_quaternion = q
    S.lvh.scale = (1.35,) * 3; x = ss(29.7, 30.25, t); S.lvh.location = (0, 0, 11.5 + 26 * (1 - x) ** 2 + .5 * math.sin(pi * min(1, max(0, (t - 30.25) / .25)))); S.t = t
    for a, c, k in KAMS:
        if a <= t < c: tx, ty, tz, az, el, d = cr(k, t); break
    az, el = FI(az), FI(el); q = V((tx, ty, tz)); q = q.lerp(R @ (q + V((0, 5.4, 0))), .97 if 10.7 <= t < 26.8 else .6); S.kam.poz(q + V((math.cos(el) * math.sin(az), -math.cos(el) * math.cos(az), math.sin(el))) * d, q, d - 5)
def ek_anahtar(fr):
    t = S.t
    for g, a in ((S.g0, t < 8.4 or t >= 26.8), (S.g1, 19.4 <= t < 26.8), (S.gl, t >= 29.5), (S.gm, t < 3.6 or t > 7.6)):
        for o in g: o.hide_render = not a; o.keyframe_insert('hide_render', frame=fr)
