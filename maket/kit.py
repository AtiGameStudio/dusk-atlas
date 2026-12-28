"""Gerçekçi minyatür kiti (Blender/Cycles, bpy). 1 birim = 1 cm. Masa üstü z=0.
Isci: eklemli minik işçi; ayak ve el ters kinematikle hedefe gider, ayak kaymaz. Vinc: kancası istenen noktaya gider."""
import bpy, math, os, json
import numpy as np
from mathutils import Vector as V, Matrix, Quaternion as Q
K = os.path.dirname(os.path.abspath(__file__)); VAR = os.path.join(K, '../iso/varlik')
pi = math.pi
def ss(a, b, t): x = min(1, max(0, (t - a) / (b - a))); return x * x * (3 - 2 * x)
def ss5(a, b, t): x = min(1, max(0, (t - a) / (b - a))); return x * x * x * (x * (6 * x - 15) + 10)
def kar(a, b, k): return a + (b - a) * k
def yol(anah, t, e=ss):  # [(t, değer|tuple)...] arası yumuşak geçiş
    if t <= anah[0][0]: return anah[0][1]
    for (t0, a), (t1, b) in zip(anah, anah[1:]):
        if t < t1:
            k = e(t0, t1, t); return tuple(kar(x, y, k) for x, y in zip(a, b)) if isinstance(a, tuple) else kar(a, b, k)
    return anah[-1][1]
def cr(anah, t):  # Catmull-Rom: kamera durmadan akar
    n = len(anah); i = max(0, min(n - 2, next((j - 1 for j in range(1, n) if t < anah[j][0]), n - 2)))
    g = lambda j: anah[max(0, min(n - 1, j))]; (t0, a), (t1, b) = g(i), g(i + 1); u = min(1, max(0, (t - t0) / (t1 - t0))); o = []
    for q in range(len(a)):
        ma = 0 if i == 0 else (b[q] - g(i - 1)[1][q]) / (t1 - g(i - 1)[0]) * (t1 - t0); mb = 0 if i + 2 >= n else (g(i + 2)[1][q] - a[q]) / (g(i + 2)[0] - t0) * (t1 - t0)
        o.append((2*u**3 - 3*u*u + 1) * a[q] + (u**3 - 2*u*u + u) * ma + (3*u*u - 2*u**3) * b[q] + (u**3 - u*u) * mb)
    return o
def bos():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def mat(ad, renk, p=.4, m=0., cila=0., gecir=0., tumsek=0., ts=60):
    if ad in bpy.data.materials: return bpy.data.materials[ad]
    x = bpy.data.materials.new(ad); x.use_nodes = True; n = x.node_tree; b = n.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*renk, 1); b.inputs['Roughness'].default_value = p; b.inputs['Metallic'].default_value = m
    b.inputs['Coat Weight'].default_value = cila; b.inputs['Coat Roughness'].default_value = .12; b.inputs['Transmission Weight'].default_value = gecir
    if tumsek:
        g = n.nodes.new('ShaderNodeTexNoise'); g.inputs['Scale'].default_value = ts; g.inputs['Detail'].default_value = 4
        c = n.nodes.new('ShaderNodeTexCoord'); n.links.new(c.outputs['Object'], g.inputs['Vector'])
        u = n.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value = tumsek; u.inputs['Distance'].default_value = .01
        n.links.new(g.outputs['Fac'], u.inputs['Height']); n.links.new(u.outputs['Normal'], b.inputs['Normal'])
        r = n.nodes.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value = max(0, p - .12); r.inputs['To Max'].default_value = min(1, p + .15); n.links.new(g.outputs['Fac'], r.inputs['Value']); n.links.new(r.outputs['Result'], b.inputs['Roughness'])
    return x
def resim(n, yol_, renkli=True):
    t = n.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(yol_); t.image.colorspace_settings.name = 'sRGB' if renkli else 'Non-Color'; return t
def dokulu(ad, dif, arm, nor, olcek=None):
    x = bpy.data.materials.new(ad); x.use_nodes = True; n = x.node_tree; b = n.nodes['Principled BSDF']; d, a, r = resim(n, dif), resim(n, arm, False), resim(n, nor, False)
    n.links.new(d.outputs[0], b.inputs['Base Color'])
    if '_rough' in arm: n.links.new(a.outputs[0], b.inputs['Roughness'])
    else: s = n.nodes.new('ShaderNodeSeparateColor'); n.links.new(a.outputs[0], s.inputs[0]); n.links.new(s.outputs[1], b.inputs['Roughness']); n.links.new(s.outputs[2], b.inputs['Metallic'])
    nm = n.nodes.new('ShaderNodeNormalMap'); n.links.new(r.outputs[0], nm.inputs['Color']); n.links.new(nm.outputs[0], b.inputs['Normal'])
    if olcek:
        c = n.nodes.new('ShaderNodeTexCoord'); m = n.nodes.new('ShaderNodeMapping'); m.inputs['Scale'].default_value = (olcek,) * 3; n.links.new(c.outputs['Object'], m.inputs[0])
        for q in (d, a, r): n.links.new(m.outputs[0], q.inputs[0])
    return x
def bag(o, ust): o.parent = ust; return o
def nesne(ad, me, m, ust=None, yer=(0, 0, 0), don=(0, 0, 0), olc=(1, 1, 1), duz=True):
    o = bpy.data.objects.new(ad, me); bpy.context.scene.collection.objects.link(o); o.location = yer; o.rotation_euler = don; o.scale = olc
    if m: me.materials.clear(); me.materials.append(m)
    if duz: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    if ust: o.parent = ust
    return o
def bosluk(ad, ust=None, yer=(0, 0, 0)):
    o = bpy.data.objects.new(ad, None); bpy.context.scene.collection.objects.link(o); o.location = yer; o.rotation_mode = 'QUATERNION'
    if ust: o.parent = ust
    return o
def tornala(prof, m, ad='t', n=32, **k):  # prof: [(r,z)...] z ekseninde döner
    v = [(r * math.cos(2*pi*i/n), r * math.sin(2*pi*i/n), z) for r, z in prof for i in range(n)]; f = []
    for j in range(len(prof) - 1):
        for i in range(n): f.append((j*n + i, j*n + (i+1) % n, (j+1)*n + (i+1) % n, (j+1)*n + i))
    f += [tuple(range(n))[::-1], tuple(range((len(prof)-1)*n, len(prof)*n))]
    me = bpy.data.meshes.new(ad); me.from_pydata(v, [], f); me.update(); return nesne(ad, me, m, **k)
def kapsul(r1, r2, z1, z2, m, n=20, **k):  # iki ucu yuvarlak
    p = [(max(1e-4, r1 * math.cos(a)), z1 - r1 * math.sin(a)) for a in np.linspace(pi/2, 0, 7)] + [(max(1e-4, r2 * math.cos(a)), z2 + r2 * math.sin(a)) for a in np.linspace(0, pi/2, 7)]
    return tornala(p, m, n=n, **k)
def silindir(r, h, m, pah=.0, n=32, **k):
    b = min(pah, r * .9, h * .45); p = [(r - b, 0), (r - b * .3, b * .3), (r, b), (r, h - b), (r - b * .3, h - b * .3), (r - b, h)] if b else [(r, 0), (r, h)]
    o = tornala(p, m, n=n, **k); 
    if not b: o.data.polygons.foreach_set('use_smooth', [len(q.vertices) == 4 for q in o.data.polygons])
    return o
def kutu(x, y, z, m, pah=.02, **k):
    me = bpy.data.meshes.new('kutu'); a, b, c = x/2, y/2, z/2
    me.from_pydata([(-a,-b,-c),(a,-b,-c),(a,b,-c),(-a,b,-c),(-a,-b,c),(a,-b,c),(a,b,c),(-a,b,c)], [], [(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]); me.update()
    o = nesne('kutu', me, m, duz=False, **k)
    if pah: q = o.modifiers.new('p', 'BEVEL'); q.width = min(pah, min(x, y, z) * .4); q.segments = 2; q.harden_normals = False
    return o
def cubuk(a, b, r, m, ust=None, n=10):  # iki nokta arası sabit çubuk
    a, b = V(a), V(b); d = b - a; o = silindir(r, 1, m, n=n, ust=ust); o.rotation_mode = 'QUATERNION'; o.location = a; o.rotation_quaternion = V((0, 0, 1)).rotation_difference(d); o.scale = (1, 1, d.length); return o
def ger(o, a, b):  # çubuğu/ipi iki nokta arasına gerer (her karede)
    a, b = V(a), V(b); d = b - a; o.location = a; o.rotation_quaternion = V((0, 0, 1)).rotation_difference(d); o.scale = (1, 1, max(1e-3, d.length))
def ip(r=.018, renk=(.05, .05, .05)): return cubuk((0, 0, 0), (0, 0, 1), r, mat('ip%s' % (renk,), renk, .7), n=8)

class Isci:
    """boy: cm. poz(yer, yon, ayak=[(x,y,z)x2], el=[hedef|None x2], egil, bas=(yaw,pitch))"""
    def __init__(s, boy=1.5, yelek=(.95, .23, .02), pant=(.03, .07, .2), kask=(1, .62, .02), ten=(.72, .42, .28), sef=False):
        s.b = b = boy; ad = 'i%d' % len(bpy.data.objects); s.kok = bosluk(ad); s.govde = bosluk('g', s.kok); s.bas = bosluk('b', s.govde, (0, 0, .375*b))
        Y, P, H, T = mat('y%s' % (yelek,), yelek, .45, cila=.25, tumsek=.12, ts=9), mat('p%s' % (pant,), pant, .55, tumsek=.15, ts=9), mat('k%s' % (kask,), kask, .22, cila=.8), mat('t%s' % (ten,), ten, .45, cila=.15, tumsek=.06, ts=9)
        S, B, G = mat('serit', (.85, .87, .8), .25, .2), mat('bot', (.045, .028, .018), .5, tumsek=.2, ts=9), mat('gomlek%s' % sef, (.8, .8, .78) if sef else (.1, .17, .3), .6)
        # gövde: bel -> omuz
        prof = [(.02, -.045), (.085, -.04), (.098, 0), (.092, .06), (.1, .13), (.118, .21), (.122, .26), (.1, .305), (.055, .33), (.035, .345)]
        tornala([(r*b, z*b) for r, z in prof], Y, n=28, ust=s.govde, olc=(1.12, .78, 1))
        tornala([(.1*b, -.05*b), (.104*b, -.045*b), (.104*b, .005*b), (.1*b, .012*b)], P, n=28, ust=s.govde, olc=(1.12, .8, 1))
        for z, r in ((.085, .0985), (.165, .1125)): tornala([(r*b, (z-.013)*b), ((r+.002)*b, (z-.011)*b), ((r+.003)*b, (z+.011)*b), ((r+.001)*b, (z+.013)*b)], S, n=28, ust=s.govde, olc=(1.12, .79, 1))
        kapsul(.036*b, .036*b, .33*b, .39*b, T, ust=s.govde)
        kapsul(.082*b, .086*b, .065*b, .1*b, T, n=24, ust=s.bas, olc=(.95, 1, 1)); kapsul(.013*b, .017*b, 0, .01*b, T, ust=s.bas, yer=(0, -.085*b, .07*b), n=12)
        for q in (-1, 1): kapsul(.0095*b, .0095*b, 0, .008*b, mat('goz', (.01, .01, .01), .15), ust=s.bas, yer=(q*.032*b, -.078*b, .092*b), n=10); kapsul(.017*b, .017*b, 0, .012*b, T, ust=s.bas, yer=(q*.081*b, 0, .072*b), n=10)
        if sef: o = kapsul(.013*b, .013*b, -.028*b, .028*b, mat('biyik', (.08, .035, .015), .7), ust=s.bas, yer=(0, -.086*b, .047*b), don=(0, pi/2, 0), n=12)
        tornala([(.1*b, 0), (.128*b, .002*b), (.13*b, .008*b), (.1*b, .016*b), (.098*b, .04*b), (.085*b, .075*b), (.055*b, .1*b), (.015*b, .108*b)], H, n=32, ust=s.bas, yer=(0, -.004*b, .118*b), olc=(.96, 1.06, 1))
        kutu(.022*b, .17*b, .016*b, H, ust=s.bas, yer=(0, 0, .222*b), pah=.006*b)
        s.U, s.F, s.T_, s.S_ = .135*b, .135*b, .235*b, .235*b
        s.kol, s.bacak = [], []
        for q in (-1, 1):
            u = bosluk('u', s.govde, (q*.135*b, 0, .285*b)); kapsul(.043*b, .034*b, -s.U, 0, Y if not sef else G, ust=u, n=16); f = bosluk('f', u, (0, 0, -s.U)); kapsul(.028*b, .033*b, -s.F*.82, 0, G, ust=f, n=16); kapsul(.031*b, .03*b, -s.F*1.12, -s.F*.92, mat('eldiven', (.75, .6, .3), .7, tumsek=.2, ts=9), ust=f, n=14); s.kol.append((u, f))
            t = bosluk('t', s.kok); kapsul(.047*b, .06*b, -s.T_, 0, P, ust=t, n=16); d = bosluk('d', t, (0, 0, -s.T_)); kapsul(.04*b, .046*b, -s.S_*.8, 0, P, ust=d, n=16)
            a = bosluk('a', d, (0, 0, -s.S_)); kapsul(.042*b, .042*b, 0, .05*b, B, ust=a, n=16); kapsul(.036*b, .042*b, -.075*b, .0, B, ust=a, don=(-pi/2, 0, 0), yer=(0, 0, -.004*b), n=16, olc=(1, 1, 1)); s.bacak.append((t, d, a))
        s.hep = [s.kok, s.govde, s.bas] + [x for k in s.kol + s.bacak for x in k]
    @staticmethod
    def ik(h, l1, l2, diz):  # h: yerel hedef; diz: dirseğin baktığı yön → iki kuaterniyon (alt parça üstün yerelinde)
        d = min(max(h.length, abs(l1 - l2) + 1e-3), (l1 + l2) * .999); u = h.normalized(); a = math.acos((l1*l1 + d*d - l2*l2) / (2*l1*d)); p = diz - u * diz.dot(u); p = p.normalized() if p.length > 1e-4 else V((0, 1, 0))
        d1 = u * math.cos(a) + p * math.sin(a); e = d1 * l1; d2 = (u * d - e).normalized(); y1 = (-p - d1 * -p.dot(d1)).normalized()
        def yonel(z, p_):  # -Z = z yönü, -Y = p_ yönüne yakın
            Z = -z; Y = -(p_ - z * p_.dot(z)).normalized(); X = Y.cross(Z); return Matrix((X, Y, Z)).transposed().to_quaternion()
        q1 = yonel(d1, diz if abs(diz.normalized().dot(d1)) < .98 else V((0, 0, 1))); q2 = yonel(d2, diz if abs(diz.normalized().dot(d2)) < .98 else V((0, 0, 1))); return q1, q1.inverted() @ q2
    def poz(s, yer, yon, ayak=None, el=(None, None), egil=0., bas=(0, 0), cok=0., yan=0.):
        b = s.b; kal = (.5 - cok) * b; R = Q((0, 0, 1), yon); s.kok.rotation_quaternion = R; o = V(yer) + V((0, 0, kal)) ; s.kok.location = o
        E = Q((0, 1, 0), yan) @ Q((1, 0, 0), egil); s.govde.rotation_quaternion = E; s.bas.rotation_quaternion = Q((0, 0, 1), bas[0]) @ Q((1, 0, 0), bas[1] - egil * .6)
        Ri = R.inverted()
        for i, (t, d, a) in enumerate(s.bacak):
            q = (-1, 1)[i]; k = V((q*.062*b, 0, -.01*b)); t.location = k; w = V(ayak[i]) if ayak else V(yer) + R @ V((q*.075*b, 0, 0)); h = Ri @ (w + V((0, 0, .042*b)) - o) - k
            q1, q2 = s.ik(h, s.T_, s.S_, V((0, -1, 0))); t.rotation_quaternion = q1; d.rotation_quaternion = q2; a.rotation_quaternion = (q1 @ q2).inverted()
        for i, (u, f) in enumerate(s.kol):
            q = (-1, 1)[i]
            if el[i] is None: h = V((q*.03*b, -.05*b, -(s.U + s.F) * .96))
            else: h = E.inverted() @ (Ri @ (V(el[i]) - o)) - u.location
            q1, q2 = s.ik(h, s.U, s.F * 1.05, V((q*.7, .6, -.5))); u.rotation_quaternion = q1; f.rotation_quaternion = q2
    def dunya(s, yer, yon, x, y, z): return V(yer) + Q((0, 0, 1), yon) @ V((x, y, z)) * s.b
class Yuru:
    """Kırık çizgi yürüyüş: noktalar + hız profili. ayak kaymaz. al(t) -> yer, yön, ayaklar, sekme"""
    def __init__(s, nok, zaman, boy=1.5, adim=.62, geri=False):  # zaman: [(t, 0..1)]
        s.n = [V((*p[:2], p[2] if len(p) > 2 else 0)) for p in nok]; s.L = [0]; s.z = zaman; s.S = adim * boy; s.b = boy; s.g = geri
        for a, b in zip(s.n, s.n[1:]): s.L.append(s.L[-1] + (b - a).length)
    def p(s, d):
        d0 = d; d = min(max(d, 0), s.L[-1]); i = max(0, min(len(s.n) - 2, next((j - 1 for j in range(1, len(s.L)) if d <= s.L[j]), len(s.n) - 2))); u = (s.n[i+1] - s.n[i]).normalized()
        return s.n[i] + u * (d - s.L[i]), math.atan2(u.x, -u.y)
    def yonu(s, d):
        w = .5 * s.b; xs = [s.p(d + k * w)[1] for k in (-1, -.5, 0, .5, 1)]; return math.atan2(sum(map(math.sin, xs)), sum(map(math.cos, xs)))
    def al(s, t):
        f = lambda q: yol(s.z, q) * s.L[-1]; d = f(t); hz = abs(f(t + .04) - f(t - .04)) / .08; can = min(1, hz / (.5 * s.b)); A = []; y = s.yonu(d)
        for i in (0, 1):
            x = d / s.S + .5 * i; k = math.floor(x); fr = x - k; u = ss(0, .5, fr); fd = s.S * (k + u - .25 - .5 * i); kay = d + (fd - d) * min(1, can + .25) if can < 1 else fd
            c, _ = s.p(kay); yy = s.yonu(min(max(kay, 0), s.L[-1])); n = V((math.cos(yy), math.sin(yy), 0)); ek = V((0, 0, math.sin(pi * min(1, fr / .5)) * .1 * s.b * can)) if fr < .5 else V((0, 0, 0)); A.append(c + n * (-1, 1)[i] * .068 * s.b + ek)
        c, _ = s.p(d); return c, y + (pi if s.g else 0), A[::-1] if s.g else A, .018 * abs(math.sin(2 * pi * d / s.S)) * can, d / s.S, can
def yuruyus(i, y, t, **k):  # kolları doğal sallanan yürüyüş
    c, yn, A, se, fz, can = y.al(t); sl = math.sin(2 * pi * fz) * can * .5; b = i.b; el = k.pop('el', None)
    if el is None: el = [i.dunya(c, yn, -.17, -.05 + sl * .3, .53 + abs(sl) * .06), i.dunya(c, yn, .17, -.05 - sl * .3, .53 + abs(sl) * .06)]
    i.poz(c, yn, A, el, egil=k.pop('egil', .06 * can), cok=.012 + se, **k); return c, yn

class Vinc:
    def __init__(s, yer, L=12, renk=(1, .5, .01)):
        s.y = V(yer); s.L = L; R = mat('vinc', renk, .3, cila=.7, tumsek=.04, ts=5); D = mat('demir', (.09, .09, .1), .4, .6); C = mat('camk', (.02, .04, .05), .05, cila=1); LA = mat('palet', (.02, .02, .02), .75, tumsek=.3, ts=8)
        k = s.sabit = bosluk('vs', None, yer)
        for q in (-1, 1):
            o = kutu(.75, 3.6, .8, LA, pah=.3, ust=k, yer=(q*1.05, 0, .42))
            for j in range(15): kutu(.8, .09, .86, LA, pah=.02, ust=k, yer=(q*1.05, -1.4 + j*.2, .42))
            for j in range(4): silindir(.24, .08, R, .02, ust=k, yer=(q*1.05 + q*.36 - .04, -1.1 + j*.73, .42), don=(0, pi/2, 0), n=20)
        kutu(1.7, 2.4, .35, D, ust=k, yer=(0, 0, .62)); silindir(.7, .25, D, .04, ust=k, yer=(0, 0, .75))
        s.kule = bosluk('kule', k, (0, 0, .98)); u = s.kule  # -Y ileri
        kutu(1.9, 3.1, .3, R, pah=.06, ust=u, yer=(0, .4, .15)); kutu(1.85, 1.0, 1.05, R, pah=.12, ust=u, yer=(0, 1.55, .78)); kutu(1.95, .5, .9, D, pah=.1, ust=u, yer=(0, 2.05, .6))
        kutu(.8, 1.15, 1.35, R, pah=.1, ust=u, yer=(-.56, -.35, .95)); kutu(.83, .95, .62, C, pah=.06, ust=u, yer=(-.56, -.38, 1.18)); kutu(.62, 1.17, .62, C, pah=.05, ust=u, yer=(-.56, -.36, 1.18))
        for j in range(6): kutu(1.5, .03, .06, D, pah=0, ust=u, yer=(0, 2.31, .3 + j*.12))
        s.bum = bosluk('bum', u, (.25, -.7, .45)); w = .3  # bum yerel +Z boyunca
        for x in (-1, 1):
            for y in (-1, 1):
                g = lambda z: (.12 + .88 * ss(0, 1.4, z)) * (1 - .7 * ss(L - 2, L, z)) * w
                for a, b_ in ((0, 1.4), (1.4, L - 2), (L - 2, L)): cubuk((x*g(a), y*g(a), a), (x*g(b_), y*g(b_), b_), .05, R, s.bum, 8)
        n = int((L - 3.4) / .55)
        for j in range(n):
            z0 = 1.4 + j * (L - 3.4) / n; z1 = z0 + (L - 3.4) / n; q = 1 if j % 2 else -1
            for (a, b_) in (((-q*w, -w, z0), (q*w, -w, z1)), ((-q*w, w, z0), (q*w, w, z1)), ((-w, -q*w, z0), (-w, q*w, z1)), ((w, -q*w, z0), (w, q*w, z1))): cubuk(a, b_, .024, R, s.bum, 6)
        silindir(.2, .14, D, .03, ust=s.bum, yer=(-.07, 0, L), don=(0, pi/2, 0), n=24)
        s.halat = ip(.022); s.arka = [ip(.02), ip(.02)]; s.kanca = bosluk('kanca'); kutu(.3, .16, .4, R, pah=.05, ust=s.kanca, yer=(0, 0, .3)); silindir(.12, .2, D, .02, ust=s.kanca, yer=(-.1, 0, .34), don=(0, pi/2, 0), n=20)
        pr = [(.13 * math.cos(a), .13 * math.sin(a) - .05) for a in np.linspace(pi * .55, pi * 2.15, 10)]
        for a, b_ in zip(pr, pr[1:]): cubuk((a[0], 0, a[1]), (b_[0], 0, b_[1]), .032, D, s.kanca, 8)
        s.hep = [s.kule, s.bum, s.halat, *s.arka, s.kanca]
    def poz(s, h, sal=(0, 0)):  # h: kancanın alt noktası; sal: bum ucuna göre sarkma payı
        h = V(h); a = V((h.x - sal[0], h.y - sal[1], 0)); d = a - s.y; an = math.atan2(d.x, -d.y); r = math.hypot(d.x, d.y)
        yb = .25; an -= math.asin(min(.9, yb / r)); s.kule.rotation_quaternion = Q((0, 0, 1), an); rr = math.sqrt(r*r - yb*yb) - .7; e = math.acos(min(.999, rr / s.L)); s.bum.rotation_quaternion = Q((1, 0, 0), pi/2 - e)
        k = s.y + V((0, 0, .98)) + Q((0, 0, 1), an) @ (V((.25, -.7, .45)) + Q((1, 0, 0), pi/2 - e) @ V((0, 0, s.L))); s.uc = k
        s.kanca.location = h + V((0, 0, .18)); s.kanca.rotation_quaternion = Q((0, 0, 1), an); ger(s.halat, h + V((0, 0, .66)), k)
        for q, o in zip((-1, 1), s.arka): ger(o, s.y + V((0, 0, .98)) + Q((0, 0, 1), an) @ V((q*.55, 1.6, 1.3)), k)

def isik(hdr, guc=1., don=0.):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; n = w.node_tree; b = n.nodes['Background']; e = n.nodes.new('ShaderNodeTexEnvironment'); e.image = bpy.data.images.load(os.path.join(VAR, hdr + '.hdr'))
    c = n.nodes.new('ShaderNodeTexCoord'); m = n.nodes.new('ShaderNodeMapping'); m.inputs['Rotation'].default_value = (0, 0, don); n.links.new(c.outputs['Generated'], m.inputs[0]); n.links.new(m.outputs[0], e.inputs[0]); n.links.new(e.outputs[0], b.inputs[0]); b.inputs[1].default_value = guc
def pencere(yer, hedef, boy, guc, renk=(1, .93, .82)):
    l = bpy.data.lights.new('p', 'AREA'); l.shape = 'RECTANGLE'; l.size, l.size_y = boy; l.energy = guc; l.color = renk; o = bpy.data.objects.new('p', l); bpy.context.scene.collection.objects.link(o); o.location = yer; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (V(hedef) - V(yer)).to_track_quat('-Z', 'Y'); return o
class Kamera:
    def __init__(s, mm=60, f=4.):
        c = bpy.data.cameras.new('k'); s.o = bpy.data.objects.new('k', c); bpy.context.scene.collection.objects.link(s.o); bpy.context.scene.camera = s.o; c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; c.lens = mm; c.clip_start = .5; c.clip_end = 3000; c.dof.use_dof = True; c.dof.aperture_fstop = f; c.dof.aperture_blades = 7; s.c = c; s.o.rotation_mode = 'QUATERNION'; s.hep = [s.o]
    def poz(s, yer, hedef, odak=None):
        s.o.location = yer; s.o.rotation_quaternion = (V(hedef) - V(yer)).to_track_quat('-Z', 'Y'); s.c.dof.focus_distance = odak or (V(hedef) - V(yer)).length
def gltf_parca(ad, boy, sec):  # sec(bbox_min, bbox_max, prim) -> grup adı | None
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components as cc
    p = os.path.join(VAR, ad) + '/'; g = json.load(open(p + ad + '.gltf')); bf = open(p + ad + '.bin', 'rb').read(); G = {}
    def acc(i):
        a = g['accessors'][i]; v = g['bufferViews'][a['bufferView']]; n = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[a['type']]; return np.frombuffer(bf, {5126: '<f4', 5123: '<u2', 5125: '<u4'}[a['componentType']], a['count'] * n, v.get('byteOffset', 0) + a.get('byteOffset', 0)).reshape(-1, n)
    for pi_, pr in enumerate(g['meshes'][0]['primitives']):
        P = acc(pr['attributes']['POSITION']) * 100; P = np.c_[P[:, 0], -P[:, 2], P[:, 1]]; N = acc(pr['attributes']['NORMAL']); N = np.c_[N[:, 0], -N[:, 2], N[:, 1]]; U = acc(pr['attributes']['TEXCOORD_0']); I = acc(pr['indices']).reshape(-1, 3).astype(int)
        w = np.unique(P.round(4), axis=0, return_inverse=True)[1].ravel(); T = w[I]; e = np.r_[T[:, :2], T[:, 1:]]; n = w.max() + 1; L = cc(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), (n, n)), directed=False)[1][w]
        for c in range(L.max() + 1):
            q = L == c; k = sec(P[q].min(0), P[q].max(0), pi_)
            if k: G.setdefault(k, []).append((P, N, U, I[q[I[:, 0]]]))
    out = {}
    for k, pp in G.items():
        v, no, uv, f, s0 = [], [], [], [], 0
        for P, N, U, I in pp: v.append(P); no.append(N); uv.append(U[I.ravel()]); f.append(I + s0); s0 += len(P)
        f = np.concatenate(f); uv = np.concatenate(uv); no = np.concatenate(no); kul, ters = np.unique(f.ravel(), return_inverse=True); ff = ters.reshape(-1, 3); me = bpy.data.meshes.new(k); me.from_pydata(np.concatenate(v)[kul].tolist(), [], ff.tolist()); l = me.uv_layers.new(); l.data.foreach_set('uv', np.c_[uv[:, 0], 1 - uv[:, 1]].ravel()); me.update(); me.polygons.foreach_set('use_smooth', [True] * len(ff)); me.normals_split_custom_set_from_vertices(no[kul].tolist()); out[k] = me
    return out
