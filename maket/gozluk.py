"""One screw left: minik ekip gözlüğün sapını takar. Tek çekim. kur() sahneyi kurar, kare(t) her şeyi t anına koyar."""
from kit import *
SURE, FPS = 38., 24
POZLAMA = .5
VARLIK = [('model', 'round_spectacles', '2k'), ('model', 'book_encyclopedia_set_01', '1k'), ('doku', 'kitchen_wood', '8k'), ('hdri', 'comfy_cafe', '4k')]
GZ = 2.31; MEN = V((5.6, .43, GZ + .72))  # menteşenin üstü
PL = 2.35  # iskele platformu
ALIS = V((9.6, -2.6, 0))
def kur():
    global S; S = type('S', (), {})()
    isik('comfy_cafe', .55, 2.2); pencere((-26, 18, 34), (4, 0, 0), (26, 34), 26000, (1, .95, .87)); pencere((34, -22, 26), (6, 0, 2), (20, 20), 4200, (.8, .88, 1))
    g = lambda k: next(os.path.join(VAR, 'kitchen_wood/textures', f) for f in os.listdir(os.path.join(VAR, 'kitchen_wood/textures')) if k in f)
    m = dokulu('masa', g('_diff_'), g('_rough_'), g('_nor_gl'), 1 / 60)
    kutu(130, 80, 3, m, pah=.4, yer=(-6, 14, -1.5))
    T = os.path.join(VAR, 'round_spectacles/textures/round_spectacles_%s_2k.jpg'); mg = dokulu('gozluk', T % 'diff', T % 'arm', T % 'nor_gl')
    def sec(a, b, p):
        if p == 1: return 'cam' if b[0] - a[0] > 2 else 'burun'
        if a[0] > 5.6 and b[1] > 10: return 'sap'
        if a[0] > 5.5 and b[2] < .65: return None  # modelin kendi küçük vidası
        return 'on'
    G = gltf_parca('round_spectacles', 1, sec)
    nesne('on', G['on'], mg, yer=(0, 0, GZ)); nesne('burun', G['burun'], mat('silikon', (.9, .88, .82), .3, gecir=.8), yer=(0, 0, GZ))
    c = bpy.data.materials.new('mercek'); c.use_nodes = True; n = c.node_tree; o = n.nodes['Material Output']; gl = n.nodes['Principled BSDF']; gl.inputs['Transmission Weight'].default_value = 1; gl.inputs['Roughness'].default_value = 0; gl.inputs['IOR'].default_value = 1.12
    tr = n.nodes.new('ShaderNodeBsdfTransparent'); lp = n.nodes.new('ShaderNodeLightPath'); mx = n.nodes.new('ShaderNodeMixShader'); n.links.new(lp.outputs['Is Shadow Ray'], mx.inputs[0]); n.links.new(gl.outputs[0], mx.inputs[1]); n.links.new(tr.outputs[0], mx.inputs[2]); n.links.new(mx.outputs[0], o.inputs[0])
    nesne('cam', G['cam'], c, yer=(0, 0, GZ))
    vs = np.array([v.co for v in G['sap'].vertices]); S.cog = V((*vs[(vs[:, 1] > 6) & (vs[:, 1] < 8)].mean(0)[:2], 0)) + V((0, 0, vs[(vs[:, 1] > 6) & (vs[:, 1] < 8)].mean(0)[2] + GZ))
    S.bagn = [V(vs[abs(vs[:, 1] - y) < .9].mean(0)) + V((0, 0, GZ)) for y in (4.2, 9.8)]; S.uc = V(vs[vs[:, 1] > 13.6].mean(0)) + V((0, 0, GZ)); S.onuc = V(vs[vs[:, 1] < 1.2].mean(0)) + V((0, 0, GZ))
    S.sap = bosluk('sap'); nesne('sapm', G['sap'], mg, ust=S.sap, yer=(0, 0, GZ))
    S.ip = [ip(.03, (.75, .1, .03)) for _ in range(2)]; S.halka = []
    # iskele
    DM, TA = mat('boru', (.55, .57, .6), .28, .9), mat('tahta', (.55, .36, .18), .6, tumsek=.3, ts=6)
    x0, x1, y0, y1 = 4.75, 8.75, -2.55, -.35
    for x in (x0, x1):
        for y in (y0, y1): cubuk((x, y, .0), (x, y, PL + (.95 if x == x1 or y == y0 else 0)), .05, DM); silindir(.14, .05, DM, .015, yer=(x, y, 0))
    for z in (.5, PL - .12):
        for a, b in (((x0, y0), (x1, y0)), ((x0, y1), (x1, y1)), ((x0, y0), (x0, y1)), ((x1, y0), (x1, y1))): cubuk((*a, z), (*b, z), .035, DM)
    cubuk((x0, y0, .5), (x1, y0, PL - .12), .03, DM); cubuk((x1, y0, .5), (x1, y1, PL - .12), .03, DM); cubuk((x0, y1, .5), (x1, y1, PL - .12), .03, DM)
    for z in (PL + .5, PL + .92): cubuk((x1, y0, z), (x1, y1, z), .03, DM)
    cubuk((x0, y0, PL + .5), (x1, y0, PL + .5), .03, DM)
    for j in range(5): kutu(x1 - x0 + .1, .42, .07, TA, pah=.015, yer=((x0 + x1) / 2, y0 + .21 + j * .447, PL - .035))
    for j in range(3): kutu(2.35, .42, .07, TA, pah=.015, yer=(7.62, y1 + .23 + j * .447, PL - .035))  # arka çıkma: cırcır dönerken işçi buraya basar
    for x in (6.6, x1): cubuk((x, y1, PL - .1), (x, y1 + 1.35, PL - .1), .035, DM); cubuk((x, y1, PL - .95), (x, y1 + 1.25, PL - .12), .03, DM)
    for q in (-.17, .17): cubuk((x1 + .75, -1.5 + q, 0), (x1 + .08, -1.5 + q, PL + .6), .03, mat('merd', (.8, .1, .04), .35, cila=.5))
    for j in range(9): k = (j + .7) / 10; cubuk((x1 + .75 - .67 * k, -1.67, (PL + .6) * k), (x1 + .75 - .67 * k, -1.33, (PL + .6) * k), .02, mat('merd', (.8, .1, .04)))
    # kırmızı vidalar
    KV = mat('kvida', (.75, .012, .012), .22, .35, cila=.9)
    def vida():
        k = bosluk('vida'); p = [(.03, 0), (.05, .02)]; n = 13
        for i in range(n): z = .05 + i * .052; p += [(.062, z), (.085, z + .02), (.085, z + .026), (.062, z + .046)]
        tornala(p + [(.07, .74), (.075, .78)], KV, ust=k, n=24); tornala([(.075, .77), (.17, .8), (.2, .83), (.205, .87), (.19, .92), (.15, .935), (.085, .938)], KV, ust=k, n=36); silindir(.085, .003, mat('yuva', (.02, .0, .0), .6), ust=k, yer=(0, 0, .9375), n=6); return k
    S.v1, S.v2 = vida(), vida()
    # alyan cırcır
    S.an = bosluk('anahtar'); CK = mat('krom', (.75, .76, .78), .16, 1); silindir(.062, .3, CK, .01, ust=S.an, n=6, yer=(0, 0, -.02)); silindir(.15, .16, CK, .03, ust=S.an, yer=(0, 0, .26)); kapsul(.05, .055, .1, 1.5, CK, ust=S.an, yer=(0, 0, .34), don=(pi/2, 0, 0), n=16); kapsul(.085, .085, 1.15, 2.1, mat('sap', (.03, .1, .5), .5, cila=.2), ust=S.an, yer=(0, 0, .34), don=(pi/2, 0, 0), n=18)
    S.vinc = Vinc((17, 6, 0), 14)
    S.sef = Isci(1.6, (.08, .3, .75), (.12, .1, .08), (.9, .9, .88), (.78, .5, .36), sef=True)
    S.i = [Isci(1.5), Isci(1.42, pant=(.12, .1, .07), ten=(.35, .19, .11), kask=(.02, .3, .75)), Isci(1.52, ten=(.8, .55, .42), pant=(.05, .12, .05)), Isci(1.45, ten=(.55, .32, .2))]
    # masa eşyası
    B = mat('porselen', (.82, .8, .75), .12, cila=1); p = [(3.0, 0), (3.5, .15), (4.1, 1.2), (4.3, 4), (4.3, 9.2), (4.22, 9.35), (4.1, 9.2), (4.08, 7.8)]
    tornala(p, B, n=64, yer=(-9, 25, 0)); silindir(4.07, .02, mat('kahve', (.035, .012, .004), .06), yer=(-9, 25, 7.9), n=64)
    cu = bpy.data.curves.new('kulp', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .46; cu.bevel_resolution = 8; sp = cu.splines.new('POLY'); A = np.linspace(-1.45, 1.45, 48); sp.points.add(47)
    for q, a in zip(sp.points, A): q.co = (-9 + 3.85 + 2.8 * math.cos(a), 25, 4.8 + 3 * math.sin(a), 1)
    sp.use_smooth = True; cu.materials.append(B); bpy.context.scene.collection.objects.link(bpy.data.objects.new('kulp', cu))
    DF = mat('defter', (.06, .16, .13), .7, tumsek=.3, ts=1.5); KG = mat('kagit', (.8, .77, .68), .85)
    d = bosluk('d', None, (-20, 6, 0)); d.rotation_quaternion = Q((0, 0, 1), .35); kutu(14, 21, .25, DF, pah=.1, ust=d, yer=(0, 0, .13)); kutu(13.6, 20.6, 1.2, KG, pah=.02, ust=d, yer=(0, 0, .86)); kutu(14, 21, .25, DF, pah=.1, ust=d, yer=(0, 0, 1.59))
    kl = bosluk('kl', None, (-15, 9, 1.72)); kl.rotation_quaternion = Q((0, 0, 1), -.5) @ Q((1, 0, 0), -pi/2); silindir(.38, 14, mat('kalem', (.85, .5, .03), .3, cila=.6), .03, ust=kl, yer=(0, -.38, -7), n=6); tornala([(.38, 0), (.09, 1.6), (.02, 1.95)], mat('uc', (.75, .55, .35), .6), ust=kl, yer=(0, -.38, 7), n=6)
    S.kam = Kamera(120, .15); S.kam.c.sensor_height = 72
    # yollar
    b = 1.5
    S.y3 = Yuru([(15.2, -7.9), (12.4, -5.0), (10.35, -3.1)], [(0, .0), (.6, .02), (10.4, 1)], b); S.y4 = Yuru([(16.0, -7.2), (13.1, -4.35), (11.0, -2.45)], [(0, .0), (.6, .02), (10.4, 1)], b)
    ux, uy = S.uc.x, S.uc.y
    S.y3b = Yuru([(10.35, -3.1), (11.6, -.6), (11.2, 6), (ux + 1.0, uy - .75)], [(16.2, 0), (26.6, 1)], b, .8); S.y4b = Yuru([(11.0, -2.45), (12.4, .2), (12.2, 7), (ux + 1.0, uy + .25)], [(16.5, 0), (27.0, 1)], b, .8)
    v = S.vinc; S.hareketli = [S.sap, *S.ip, S.v1, S.v2, S.an, *v.hep, *S.sef.hep, *S.kam.hep] + [q for i in S.i for q in i.hep]
KAM = [(0, (9.3, 1.8, 3.5, 47, 15, 41)), (4.5, (8.0, 1.0, 3.2, 44, 13, 32)), (8.5, (6.9, .2, 2.9, 40, 13, 23)), (12.6, (9.1, -2.3, 1.7, 34, 12, 18.5)), (15.2, (8.2, -1.6, 2.7, 34, 12, 22)), (18.6, (6.7, -.4, 3.5, 31, 14, 17)), (25.4, (6.8, -.5, 3.3, 24, 17, 15)), (29.2, (6.9, 5.4, 2.4, 44, 21, 40)), (31.6, (7.8, -.4, 2.2, 38, 15, 28)), (33.8, (8.8, -4.8, 1.1, 27, 9, 14)), (38, (8.75, -4.8, 1.0, 22, 8, 11.5))]
def sapm(t):  # sapın dünya dönüşümü
    d = yol([(0, (3.4, 1.0, 1.5, .24)), (3.6, (2.4, .5, 1.1, .12)), (6.6, (.85, .02, .12, .015)), (7.4, (.7, 0, 0, 0)), (8.4, (0, 0, 0, 0))], t); s = 1 - ss(3, 7.2, t); yaw = d[3] + .09 * s * math.sin(t * 1.55 + .5); eg = .035 * s * math.sin(t * 2.1)
    M = Matrix.Translation(S.cog + V(d[:3]) + V((0, 0, .1 * s * math.sin(t * 1.3)))) @ Matrix.Rotation(yaw, 4, 'Z') @ Matrix.Rotation(eg, 4, 'X') @ Matrix.Translation(-S.cog)
    f = yol([(27.6, 0.), (29.0, .24), (29.4, .24), (30.7, 0.)], t); return Matrix.Translation(MEN) @ Matrix.Rotation(f, 4, 'Z') @ Matrix.Translation(-MEN) @ M, f
def mk(o, M): l, q, _ = M.decompose(); o.location = l; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = q
def yuvarla(o, bas_, son_, k, r=.2):  # yatık vida yuvarlanır (eksen harekete dik)
    a, b = V(bas_), V(son_); d = b - a; p = a + d * k; y = math.atan2(d.y, d.x); return Matrix.Translation(p + V((0, 0, .145))) @ Matrix.Rotation(y, 4, 'Z') @ Matrix.Rotation(-(d.length * k) / r, 4, 'Y') @ Matrix.Identity(4), y
STR = [(21.0 + i * 1.0, 21.62 + i * 1.0, 22.0 + i * 1.0) for i in range(5)]  # ileri başlar, ileri biter, geri biter
def cirtim(t):
    a, tur = 0., 0.
    for s0, s1, s2 in STR: i = ss(s0, s1, t); a += i - ss(s1, s2, t); tur += i
    return a, tur
def kare(t):
    M, f = sapm(t); mk(S.sap, M); v = S.vinc; i1, i2, i3, i4 = S.i
    # ---- vida 1
    a, tur = cirtim(t); cik = yol([(0, .5)], t) * (1 - tur / 5); otur = MEN + V((0, 0, -.8 + cik))  # vida dibinin son yeri
    bas_, son_ = (14.7, -7.0, 0), (ALIS.x, ALIS.y, 0); k = S.y3.z and yol(S.y3.z, t); R, yy = yuvarla(None, bas_, son_, k)
    yat = R @ Matrix.Rotation(pi/2, 4, 'X') @ Matrix.Translation((0, 0, -.46))
    dik = Matrix.Translation((ALIS.x, ALIS.y, 0)); kd = ss(12.2, 13.3, t)
    hav = yol([(14.0, (ALIS.x, ALIS.y, 0)), (15.4, (ALIS.x - .4, ALIS.y + .3, 4.6)), (17.0, (MEN.x, MEN.y, 4.9)), (17.5, (MEN.x, MEN.y, 4.7)), (18.9, tuple(MEN + V((0, 0, -.3))))], t)
    if t < 12.2: Mv = yat
    elif t < 14.0:
        l0, q0, _ = yat.decompose(); l1, q1, _ = dik.decompose(); Mv = Matrix.Translation(l0.lerp(l1, kd) + V((0, 0, .12 * math.sin(pi * kd)))) @ q0.slerp(q1, kd).to_matrix().to_4x4()
    elif t < 18.95: sw = ss(14, 14.8, t) * (1 - ss(16.8, 18.2, t)); Mv = Matrix.Translation(hav) @ Matrix.Translation((0, 0, 2)) @ Matrix.Rotation(.12 * sw * math.sin(t * 3.3), 4, 'X') @ Matrix.Rotation(.1 * sw * math.sin(t * 2.7 + 1), 4, 'Y') @ Matrix.Translation((0, 0, -2))
    else: Mv = Matrix.Translation(otur) @ Matrix.Rotation(-tur * 1.15, 4, 'Z')
    mk(S.v1, Mv)
    # ---- vinç kancası + sapanlar
    c = M @ S.cog; bagsap = [M @ q for q in S.bagn]; bv = Mv @ V((0, 0, .8)); usts = Mv @ V((0, 0, 2.0))
    if t < 9.2: h = c + V((0, 0, 2.5))
    elif t < 13.6: h = V(yol([(9.2, tuple(S.cog + V((0, 0, 2.5)))), (10.2, tuple(S.cog + V((.4, 0, 3.9)))), (12.6, (ALIS.x, ALIS.y, 3.6)), (13.6, (ALIS.x, ALIS.y, 2.0))], t))
    elif t < 19.0: h = usts
    else: h = V(yol([(19.0, tuple(MEN + V((0, 0, -.3 + 2.0)))), (19.6, tuple(MEN + V((0, 0, 1.75)))), (21.4, (7.5, 1.5, 8)), (25, (11.5, 6, 7.5)), (34, (11.8, 6.4, 7.3))], t))
    v.poz(h)
    for j, o in enumerate(S.ip):
        q = (-1, 1)[j]; bosta = h + V((q * .12, q * .1, -1.35)); e = bagsap[j]
        if t < 9.2: u = e
        elif t < 10: u = e.lerp(bosta, ss(9.2, 9.9, t))
        elif t < 12.9: u = bosta
        elif t < 13.7: u = bosta.lerp(bv + V((q * .13, 0, 0)), ss(12.9, 13.6, t))
        elif t < 19.0: u = Mv @ V((q * .13, 0, .8))
        else: u = (Mv @ V((q * .13, 0, .8))).lerp(bosta, ss(19.0, 19.7, t))
        ger(o, u, h + V((0, 0, .02)))
    # ---- anahtar: platformda bekler -> vidaya oturur -> çevirir -> çıkar
    tepe = Mv @ V((0, 0, .938)) if t > 18.95 else MEN + V((0, 0, .64)); ac = math.radians(38 - 30 + 60 * a); yer1 = Matrix.Translation(tepe) @ Matrix.Rotation(ac, 4, 'Z')
    bek = Matrix.Translation((7.05, -1.3, PL + .62)) @ Matrix.Rotation(math.radians(75), 4, 'Z'); kk = ss5(19.6, 20.8, t) * (1 - ss5(26.2, 27.0, t))
    l0, q0, _ = bek.decompose(); l1, q1, _ = yer1.decompose(); Ma = Matrix.Translation(l0.lerp(l1, kk) + V((0, 0, .45 * math.sin(pi * kk)))) @ q0.slerp(q1, kk).to_matrix().to_4x4(); mk(S.an, Ma)
    tut = lambda d: Ma @ V((0, -d, .34))
    # ---- platformdaki iki işçi
    cal = ss(19.4, 20.6, t) * (1 - ss(26.4, 27.2, t)); kol = Ma @ V((0, -1.75, 0)); kn = Ma.to_quaternion() @ V((1, 0, 0))
    p1 = V((6.72, -.78, PL)); p2 = V((8.3, -1.9, PL))
    w2 = V((kol.x, kol.y, PL)) + kn * .62; w2 = p2.lerp(w2, cal); w1 = V((kol.x, kol.y, PL)) - kn * .6; w1 = p1.lerp(w1, cal)
    def ayaklar(i, w, y, fz):  # yerinde küçük adımlarla uyum
        r = []
        for j, q in enumerate((-1, 1)): r.append(w + Q((0, 0, 1), y) @ V((q * .075 * i.b, q * .06 * i.b * cal, 0)) + V((0, 0, max(0, math.sin(fz + j * pi)) * .07 * cal * i.b)))
        return r
    hz = sum(1 for s0, s1, s2 in STR if s0 < t < s2) * 2 * pi * t * 1.6
    fr = M @ S.onuc; yak = ss(4.6, 6.6, t) * (1 - ss(8.8, 9.6, t)); yv = ss(16.2, 17.6, t) * (1 - ss(18.9, 19.4, t))
    bk = lambda i, w, hed: math.atan2((V(hed) - w).x, -(V(hed) - w).y)
    y1 = bk(i1, w1, tuple(kol)) if cal > .5 else bk(i1, w1, (5.9, .9, 0)); y2 = bk(i2, w2, tuple(kol)) if cal > .5 else bk(i2, w2, (5.6, .4, 0))
    if .02 < cal < .98: y1 = kar(bk(i1, w1, (5.9, .9, 0)), bk(i1, w1, tuple(kol)), cal); y2 = kar(bk(i2, w2, (5.6, .4, 0)), bk(i2, w2, tuple(kol)), cal)
    sev = ss(30.9, 31.3, t) * (1 - ss(32.6, 33.0, t)); don_ = ss(33.0, 33.5, t)
    def eller(i, w, y, hed, ag, bos=((-.17, -.06, .5), (.17, -.06, .5))):
        o = []
        for j in (0, 1):
            e = i.dunya(w, y, *bos[j]); e = e.lerp(V(hed[j]), ag) if hed else e; e = e.lerp(i.dunya(w, y, (-.24, .24)[j], -.05, 1.2 + .05 * math.sin(t * 13 + j)), sev); o.append(e)
        return o
    zip_ = .1 * abs(math.sin(t * 6.5)) * sev
    g1 = [fr + V((.1, -.12, .1)), fr + V((.22, -.02, -.12))] if t < 12 else ([bv + V((.1, -.1, .05)), bv + V((.16, -.02, -.25))] if t < 19.4 else [tut(1.35), tut(1.6)])
    i1.poz(w1 + V((0, 0, zip_)), y1, None if zip_ > .001 else ayaklar(i1, w1, y1, hz), eller(i1, w1, y1, g1, max(yak, yv, cal)), egil=.12 * max(yak, yv) + .22 * cal, bas=(-.9 * don_, -.15 + .45 * don_), cok=.02 + .05 * cal)
    g2 = [tut(1.95), tut(1.7)] if t > 18 else None
    i2.poz(w2 + V((0, 0, zip_ * .8)), y2, None if zip_ > .001 else ayaklar(i2, w2, y2, hz + 1), eller(i2, w2, y2, g2, cal), egil=.22 * cal, bas=(-.7 * don_, .3 * don_ - .1 * (1 - don_)), cok=.02 + .05 * cal)
    # ---- yerdeki iki işçi: vidayı yuvarlar, sonra sapın ucuna gider
    for n, (i, y, yb) in enumerate(((i3, S.y3, S.y3b), (i4, S.y4, S.y4b))):
        if t < 11.3:
            vp = Mv @ V((0, 0, (.75, .25)[n])); w, yn, *_ = y.al(t); e = [vp + V((math.cos(yn) * q * .1, math.sin(yn) * q * .1, .12)) - V((math.sin(yn), -math.cos(yn), 0)) * .1 for q in (-1, 1)]; yuruyus(i, y, t, el=e, egil=.5, bas=(0, .1))
        elif t < yb.z[0][0]:
            w, yn, A, *_ = y.al(11.3); yy2 = bk(i, w, tuple(ALIS)); k = ss(11.3, 11.9, t); yn = kar(yn, yy2, k); dk = ss(11.6, 12.2, t) * (1 - ss(13.9, 14.4, t)); vp = Mv @ V((0, 0, .72)); bak = ss(14.2, 14.9, t)
            i.poz(w, yn, A, eller(i, w, yn, [vp + V((-.06, 0, .05)), vp + V((.06, 0, -.08))], dk), egil=.35 * dk, bas=(0, -.45 * bak), cok=.03 + .06 * dk)
        elif t < 26.9 + .3 * n: yuruyus(i, yb, t)
        else:
            Mf = Matrix.Translation(MEN) @ Matrix.Rotation(f, 4, 'Z') @ Matrix.Translation(-MEN); w0 = yb.n[-1]; w = Mf @ V((w0.x, w0.y, 0)); w.z = 0; u = Mf @ (S.uc + V((0, -.6 + n * .95, 0))); yn0 = yb.al(t)[1]; yn = kar(yn0, bk(i, w, tuple(u)), ss(26.9 + .3 * n, 27.5, t)); it = ss(27.1, 27.6, t) * (1 - ss(30.7, 31, t)); fz = f * 60
            A = [w + Q((0, 0, 1), yn) @ V((q * .075 * i.b, 0, 0)) + V((0, 0, max(0, math.sin(fz + (q > 0) * pi)) * .1 * (0 < f < .239))) for q in (-1, 1)]
            i.poz(w + V((0, 0, zip_)), yn, None if zip_ > .001 else A, eller(i, w, yn, [u + V((.1, -.12, .1)), u + V((.1, .12, .1))], it), egil=.35 * it, bas=(0, 0), cok=.02 + .03 * it)
    # ---- şef
    s = S.sef; w = V((8.15, -4.75, 0)); b1 = bk(s, w, (7, 0, 0)); b2 = bk(s, w, (9.3, -5.1, 0)); b3 = .42  # kameraya
    y = yol([(0, b1), (10.5, b1), (11.3, bk(s, w, tuple(ALIS))), (14.5, bk(s, w, tuple(ALIS))), (16, b1), (33.3, b1), (33.9, b2), (36.6, b2)], t)
    sal = (1 - ss(7.6, 8.2, t)) + ss(14.2, 14.8, t) * (1 - ss(18.4, 18.9, t)); d1 = [s.dunya(w, y, -.2, -.12, .95 + .1 * math.sin(t * 5)), s.dunya(w, y, .2, -.12, .95 + .1 * math.sin(t * 5 + 2))]
    bel = [s.dunya(w, y, -.13, -.02, .5), s.dunya(w, y, .13, -.02, .5)]; el = [q.lerp(r, sal) for q, r in zip(bel, d1)]; el = [q.lerp(s.dunya(w, y, (-.24, .24)[j], -.05, 1.2 + .05 * math.sin(t * 12 + j)), sev) for j, q in enumerate(el)]
    kb = yol([(33.2, (0., 0.)), (33.8, (0., .55)), (34.4, (0., .55)), (34.75, (b1 - b2, -.25)), (35.3, (b1 - b2, -.25)), (35.7, (b3 - b2, .02)), (36.45, (b3 - b2, .02)), (36.7, (0., .5)), (37.1, (0., .4)), (37.5, (b1 - b2, -.2))], t)
    tek = ss(36.75, 36.95, t) * (1 - ss(37.1, 37.4, t)); ger_ = ss(36.5, 36.75, t) * (1 - ss(36.75, 36.9, t)); A = [w + Q((0, 0, 1), y) @ V((-.12, 0, 0)), w + Q((0, 0, 1), y) @ V((.12, -.75 * tek + .35 * ger_, 0)) + V((0, 0, .22 * tek + .16 * ger_))]
    if t > 36.9: el = [q.lerp(s.dunya(w, y, (.13, -.13)[j], .13, .5), ss(37.2, 37.6, t)) for j, q in enumerate(el)]
    s.poz(w + V((0, 0, zip_ * .7)), y, None if zip_ > .001 else A, el, bas=kb, cok=.012, egil=-.08 * tek)
    # ---- fazladan vida
    e = lambda q: 1 - (1 - min(1, max(0, q))) ** 2; dur = (9.15, -5.05, 0)
    if t < 36.88: Mz, _ = yuvarla(None, (18.5, -9.6, 0), dur, e((t - 31.6) / 1.9))
    else: Mz, _ = yuvarla(None, dur, (20, -8.6, 0), min(1, (t - 36.88) / 1.25)); 
    if t < 31.5: Mz = Matrix.Translation((0, 0, -40))
    mk(S.v2, Mz @ Matrix.Rotation(pi/2, 4, 'X') @ Matrix.Translation((0, 0, -.46)))
    tx, ty, tz, az, el_, d = cr(KAM, t); az, el_ = math.radians(az), math.radians(el_); h = V((tx, ty, tz)); S.kam.poz(h + V((math.cos(el_) * math.sin(az), -math.cos(el_) * math.cos(az), math.sin(el_))) * d, h)
