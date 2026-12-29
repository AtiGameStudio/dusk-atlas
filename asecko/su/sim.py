"""Yapay zeka su içmeyi öğreniyor. Kol (omuz, dirsek, bilek) + boyun + ağız; bardaktaki su eğime ve ivmeye göre taşar, taşan her damla ayrı uçar.
python asecko/su/sim.py <tohum> <nesil> <dökme cezası | bos> <çıktı.npz>   (ölçü cm, 60 adım/sn, tur 5 sn, nesilde 400 beyin x 3 deneme)"""
import sys, time, numpy as np, numba as nb
G, DT, T, NI, NH, NO = 981., 1 / 60, 300, 15, 12, 5; NG = (NI + 1) * NH + (NH + 1) * NO
UST, ON, DOLU = 28., 26., .8; HR = 9.5; MASA = -24.
BAS = np.array([-1.05, 1.05, 0., 0., 0.])   # omuz, dirsek, bilek (bardak dik), boyun, ağız kapalı
ALT = np.array([-1.9, 0., -2.6, -.3, 0.]); UZT = np.array([1.2, 2.6, 2.6, .9, 1.]); HIZ = np.array([4., 5., 6., 3., 6.]); IVM = np.array([40., 50., 70., 30., 80.])
@nb.njit(cache=True, fastmath=False)
def dene(g, z0, kayit, BH=11., BW=6.6):
    q = BAS.copy(); q[0] += z0[0]; q[1] += z0[1]; q[2] = 0.; v = np.zeros(5); h = np.zeros(NH); o = np.zeros(NO); x = np.zeros(NI)
    A0 = BW * BH * DOLU; su = A0; ic = 0.; yuz = 0.; yer = 0.; carp = 0; yak = 1e9; P = np.zeros((T, 5)); np_ = 0; K = np.zeros((T, 12)) if kayit else np.zeros((1, 12)); D = np.zeros((T, T, 3), np.float32) if kayit else np.zeros((1, 1, 3), np.float32)
    pbx = pby = pvx = pvy = 0.; ic_t = -1.
    for i in range(T):
        # iskelet: açılar mutlak toplanır, bardak eğimi fi (0 = dik, + = ağza doğru devrik)
        a = q[0]; b = q[0] + q[1]; ex = UST * np.cos(a); ey = UST * np.sin(a); bx = ex + ON * np.cos(b); by = ey + ON * np.sin(b); fi = q[2]
        nx, ny = 1., 13.; hc, hs = np.cos(q[3]), np.sin(q[3]); hx = nx + (3.) * hc - 9. * hs; hy = ny + 3. * hs + 9. * hc; mx = hx + 9.3 * np.cos(q[3] - .32); my = hy + 9.3 * np.sin(q[3] - .32)
        ux, uy = -np.sin(fi), np.cos(fi)   # bardak ekseni (dipten ağza)
        if i == 0: pbx, pby = bx, by
        vx, vy = (bx - pbx) / DT, (by - pby) / DT; ax, ay = (vx - pvx) / DT, (vy - pvy) / DT
        if i < 2: ax = ay = 0.
        ax = min(3000., max(-3000., ax)); ay = min(3000., max(-900., ay)); pbx, pby, pvx, pvy = bx, by, vx, vy
        # suyun gördüğü yukarı yön
        gx, gy = ax, G + ay; n = np.sqrt(gx * gx + gy * gy) + 1e-6; gx /= n; gy /= n; co = ux * gx + uy * gy; cr = ux * gy - uy * gx   # cr<0: sola (ağza) devrik
        if co <= .01: kap = 0.
        else:
            tg = abs(cr) / co; kap = BW * BH - .5 * BW * BW * tg if BW * tg <= BH else .5 * BH * BH / max(tg, 1e-6)
        yon = 1. if cr > 0 else -1.; kx = bx + ux * BH / 2 - yon * uy * BW / 2; ky = by + uy * BH / 2 + yon * ux * BW / 2   # alçak kenar
        if su > kap and su > 1e-3:
            d = min(su, (su - kap) * .22 + .05); su -= d; hz = 18. + 40. * (1 - max(co, 0.)); P[np_, 0] = kx; P[np_, 1] = ky; P[np_, 2] = vx + ux * hz; P[np_, 3] = vy + uy * hz * .5; P[np_, 4] = d; np_ += 1
        ag = .8 + 2.8 * q[4]   # ağız yarıçapı
        for j in range(np_):
            if P[j, 4] <= 0: continue
            P[j, 3] -= G * DT; P[j, 0] += P[j, 2] * DT; P[j, 1] += P[j, 3] * DT; X, Y = P[j, 0], P[j, 1]
            s = P[j, 2] * DT, P[j, 3] * DT; dx, dy = X - mx, Y - my; L2 = s[0] ** 2 + s[1] ** 2; u = min(1., max(0., (dx * s[0] + dy * s[1]) / (L2 + 1e-9))); dd = np.sqrt((dx - u * s[0]) ** 2 + (dy - u * s[1]) ** 2)
            if q[4] > .3 and dd < ag:
                ic += P[j, 4]; P[j, 4] = 0.; ic_t = i * DT if ic_t < 0 else ic_t
            elif (X - hx) ** 2 + (Y - hy) ** 2 < HR * HR: yuz += P[j, 4]; P[j, 4] = 0.
            elif Y < -46 or (Y < MASA and X > 14) or (X < 9 and X > -9 and Y < 8): yer += P[j, 4]; P[j, 4] = 0.
            if kayit and P[j, 4] > 0: D[i, j, 0] = X; D[i, j, 1] = Y; D[i, j, 2] = P[j, 4]
        # bardak kafaya / masaya çarpıyor mu (iki ağız köşesi, iki dip köşesi)
        vur = False
        for s1 in (-1., 1.):
            for s2 in (-1., 1.):
                cx = bx + s1 * ux * BH / 2 + s2 * uy * BW / 2; cy = by + s1 * uy * BH / 2 - s2 * ux * BW / 2
                if (cx - hx) ** 2 + (cy - hy) ** 2 < (HR - .9) ** 2 or cy < MASA - .8 and cx > 14: vur = True
        carp += vur; yak = min(yak, np.sqrt((kx - mx) ** 2 + (ky - my) ** 2))
        if kayit: K[i, :5] = q; K[i, 5] = su / A0; K[i, 6] = ic / A0; K[i, 7] = yuz / A0; K[i, 8] = (yer) / A0; K[i, 9] = vur; K[i, 10] = kx; K[i, 11] = ky
        x[0], x[1], x[2] = q[0], q[1] - 1.2, q[2]; x[3], x[4] = q[3], q[4]; x[5], x[6] = (kx - mx) / 25, (ky - my) / 25; x[7], x[8] = (bx - mx) / 25, (by - my) / 25; x[9] = su / A0; x[10] = 1. if ic > 0 else 0.; x[11] = v[0] / 4; x[12] = v[1] / 5; x[13] = v[2] / 6; x[14] = i / T
        p = 0
        for k in range(NH):
            t = g[p + NI]
            for m in range(NI): t += g[p + m] * x[m]
            h[k] = np.tanh(t); p += NI + 1
        for k in range(NO):
            t = g[p + NH]
            for m in range(NH): t += g[p + m] * h[m]
            o[k] = np.tanh(t); p += NH + 1
        for k in range(NO):
            hd = o[k] * HIZ[k]; dv = max(-IVM[k] * DT, min(IVM[k] * DT, hd - v[k])); v[k] += dv; q[k] += v[k] * DT
            if q[k] < ALT[k]: q[k] = ALT[k]; v[k] = 0.
            if q[k] > UZT[k]: q[k] = UZT[k]; v[k] = 0.
    kal = 0.
    for j in range(np_): kal += P[j, 4]
    return ic / A0, yuz / A0, (yer + kal) / A0, carp / T, yak, ic_t, K, D
@nb.njit(parallel=True, cache=True)
def halk(N, Z, ceza, bos, BH=11., BW=6.6):
    n = len(N); R = np.zeros((n, 6))
    for i in nb.prange(n):
        for z in Z:
            ic, yu, ye, ca, yk, _, _, _ = dene(N[i], z, False, BH, BW); R[i, 0] += (100 * (ic + yu + ye) if bos else 100 * ic - ceza * 100 * (yu + ye) - .25 * min(yk, 60.)) - 60 * ca; R[i, 1] += ic; R[i, 2] += yu; R[i, 3] += ye; R[i, 4] += ca; R[i, 5] += (ic > .5)
    return R / len(Z)
def egit(tohum, nesil, ceza, n=400, N=None, q0=0, bos=False, kap=(11., 6.6), sakla=(1, 2, 5, 10, 20, 30, 50, 75, 100, 150, 200, 300, 400)):
    r = np.random.default_rng(tohum); N = r.normal(0, .8, (n, NG)) if N is None else N.copy(); E = []; H = {}; S = {}
    for q in range(q0 + 1, q0 + nesil + 1):
        Z = r.normal(0, .06, (3, 2)); R = halk(N, Z, ceza, bos, *kap); s = np.argsort(-R[:, 0]); E.append([q, *R.mean(0), *R[s[0]]]); H[q] = N[s[0]].copy()
        if q in sakla or q == q0 + nesil: S[q] = N.copy()
        if q == q0 + nesil: break
        Y = [N[k] for k in s[:12]]; sg = .3 * (.2 + .8 * np.exp(-q / 90))
        while len(Y) < n: a, b = N[s[int(r.random() ** 2 * n * .3)]], N[s[int(r.random() ** 2 * n * .3)]]; g = np.where(r.random(NG) < .5, a, b) if r.random() < .3 else a.copy(); Y.append(g + (r.random(NG) < .15) * r.normal(0, sg, NG))
        N = np.array(Y)
    return np.array(E), H, S, N
if __name__ == '__main__':
    import os; nb.set_num_threads(int(os.environ.get('IP', 2))); bo = sys.argv[3] == 'bos'; t, k, c, f = int(sys.argv[1]), int(sys.argv[2]), 0. if bo else float(sys.argv[3]), sys.argv[4]; b = time.time(); E, H, S, N = egit(t, k, c, bos=bo)
    for e in E:
        if e[0] in (1, 2, 5, 10, 20, 30, 50, 75, 100, 150, 200, 300, 400): print(f'n{int(e[0])} ort: içti %{100*e[2]:.1f} yüz %{100*e[3]:.0f} yer %{100*e[4]:.0f} | en iyi: içti %{100*e[8]:.0f} yüz %{100*e[9]:.0f} yer %{100*e[10]:.0f} vur {e[11]:.2f}')
    np.savez_compressed(f, E=E, best=np.array([H[q] for q in sorted(H)]), q=np.array(sorted(S)), S=np.array([S[q] for q in sorted(S)])); print(round(time.time() - b), 'sn')
