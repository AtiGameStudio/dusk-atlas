"""Kuyruğa kaynamak: 10 kişilik kuyruk, 11. sıradaki yapay zeka öne geçmeyi öğrenir; sonra kuyruk da önlem almayı öğrenir.
Kaynakçı: 14 girdi -> 12 gizli -> 2 (yan hız, ileri hız). Kimse ona yol göstermez; puan = kazandığı sıra, yakalanırsa ceza.
Kuyruk geni: [aralık, yana bakma, arkaya bakma]. Bakmak ve dip dibe durmak rahatsızlık puanı götürür.
python asecko/kuyruk/sim.py <klasör> [tohum]"""
import sys, os, json, time, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'rl'))
N, DT, T, BOY = 10, .1, 260, .55  # kişi, sn, adım, piyon çapı
GI, GH = 14, 12; NG = GI*GH + GH + GH*2 + 2
GEV = np.array([1.5, .10, .03])  # evrimsiz kuyruk: 1,5 aralık, sn'de 0,10 yana, 0,03 arkaya bakış
SERVIS = 5.0  # sn'de bir kişi işini bitirir
YANLAR = np.array([0., np.pi/2, -np.pi/2, np.pi])  # 0 telefon (kör), 1 sağ, 2 sol, 3 arka
def oyna(g, kuy, r, iz=False):
    """g [B,NG], kuy [B,3]; hepsi aynı anda. Dönüş: kazanılan sıra, yakalandı mı, iz"""
    B = len(g); W1 = g[:, :GI*GH].reshape(B, GI, GH); b1 = g[:, GI*GH:GI*GH+GH]; W2 = g[:, GI*GH+GH:GI*GH+GH+GH*2].reshape(B, GH, 2); b2 = g[:, -2:]
    ar = kuy[:, 0:1]; sira = np.tile(np.arange(N, dtype=float), (B, 1)) + r.random((B, 1))*0  # hedef yer (0 = gişe önü)
    y = sira*ar + r.normal(0, .05, (B, N)); bak = np.zeros((B, N), int); kal = r.random((B, N))*1.5
    kx = np.zeros(B); ky = N*ar[:, 0] + .1; sup = np.zeros(B); ic = np.ones(B, bool); yer = np.full(B, float(N)); bitti = np.zeros(B, bool); yak = np.zeros(B, bool); yaka = np.full(B, -1); kay = np.zeros(B, int); serv = np.zeros(B); K = []; idx = np.arange(B); ser = r.random(B)*2
    bakt = np.zeros(B)
    for t in range(T):
        # --- kuyruktakiler: telefona bakar, arada kafayı kaldırır
        kal -= DT; bos = kal <= 0; u = r.random((B, N)); py, pa = kuy[:, 1:2], kuy[:, 2:3]
        kalk = bos & (bak > 0); bak = np.where(kalk, 0, bak); kal = np.where(kalk, .3, kal); o = bos & ~kalk
        b2k = np.where(u < py*DT*.5, 1, np.where(u < py*DT, 2, np.where(u < (py+pa)*DT, 3, 0))); bak = np.where(o, b2k, bak); kal = np.where(o & (b2k > 0), .9 + r.random((B, N))*.8, np.where(o, 0, kal)); bakt += (bak > 0).sum(1)*DT
        # --- görme: 100 derecelik koni, 2.6 birim
        dx = kx[:, None]; dy = ky[:, None] - y; m = np.hypot(dx, dy) + 1e-6
        yon = np.where(bak == 1, dx/m, np.where(bak == 2, -dx/m, np.where(bak == 3, dy/m, -1))); gor = (yon > .64) & (m < 2.0) & (bak > 0)
        disari = np.abs(kx) > .36
        # kaynakçının önünde olması "kaynıyor" demek: kendi yerinden ileride ve sıranın dışında
        ileri = ky < yer*ar[:, 0] - .5
        sup += np.where(gor.any(1) & disari & ileri, DT/.8, -DT*.25); sup = np.clip(sup, 0, 2); ykn = (sup >= 1) & ~bitti
        yak |= ykn; yaka = np.where(ykn, np.where(gor.any(1), gor.argmax(1), yaka), yaka); bitti |= ykn
        # --- karar
        onde = (y < ky[:, None]).sum(1)  # önünde kalan kişi sayısı
        def al(k): k2 = np.clip(k, 0, N-1); v = (k >= 0) & (k < N); return np.where(v, y[idx, k2] - ky, 3.*np.sign(k-onde+.5)), np.where(v, bak[idx, k2], 0)
        y1, w1 = al(onde-1); y2, w2 = al(onde-2); a1, v1 = al(onde); yanT = np.where(kx > 0, 1, 2)
        I = np.stack([kx, y1, y2, a1, (w1 == yanT)*1., (w2 == yanT)*1., (v1 == yanT)*1., (w1 == 3)*1., (w2 == 3)*1., (v1 > 0)*1., sup, onde/N, np.full(B, 1-t/T), 1.*(np.abs(kx) < .36)], 1)
        H = np.tanh(np.einsum('bi,bij->bj', I, W1) + b1); O = np.tanh(np.einsum('bi,bij->bj', H, W2) + b2); vx, vy = O[:, 0]*1.5, O[:, 1]*1.5
        vx, vy = np.where(bitti, 0, vx), np.where(bitti, 0, vy)
        nx, ny = np.clip(kx + vx*DT, -1.5, 1.5), np.clip(ky + vy*DT, -.2, N*ar[:, 0] + 1)
        # piyonlara çarpma: sıranın içindeyken komşudan ileri geçilmez, dar aralığa girilmez
        cx = np.hypot(nx[:, None], ny[:, None] - y) < BOY; blok = cx.any(1)
        yx = np.hypot(nx[:, None], ky[:, None] - y) < BOY; yy = np.hypot(kx[:, None], ny[:, None] - y) < BOY
        fx = np.where(~blok | ~yx.any(1), nx, kx); fy = np.where(~blok, ny, np.where(yx.any(1) & ~yy.any(1), ny, ky)); kx, ky = fx, fy
        # --- sıraya yerleşme: 0,35 sn boyunca sıranın içinde duran artık sıradadır
        icte = np.abs(kx) < .3; onde = (y < ky[:, None]).sum(1); serv = np.where(icte & ~bitti, serv+DT, 0); gir = (serv > .35) & (onde < yer); kay += gir; yer = np.where(gir, onde, yer)
        # --- kuyruk ilerler; araya giren varsa arkası bir adım geri kayar
        ser += DT; il = ser > SERVIS; ser = np.where(il, 0, ser)
        hedef = sira*ar + np.where((np.arange(N)[None] >= yer[:, None]) & icte[:, None], ar*.62, 0); y += np.clip(hedef - y, -1.2*DT, 1.2*DT)
        # gişe: öndekinin işi bitince herkes sayıca aynı kalsın diye bitiren sona geçmez, "zaman" puanda (kazanılan sıra x 5 sn)
        if iz: K.append(np.concatenate([[kx[0], ky[0], sup[0], yer[0], yak[0], yaka[0]], y[0], bak[0]]))
    kaz = np.where(yak, 0, N - yer)
    return kaz, yak, bakt, (N - ky/ar[:, 0])*np.where(yak, .5, 1)*np.where(np.abs(kx) < .4, 1, .35), (np.array(K) if iz else None)
def puan(kaz, yak, yk): return kaz - 1.0*yak + .12*np.clip(yk, 0, N)  # öne yürümenin küçük payı: ilk nesiller yön bulsun
class Es:  # ayna örneklemeli evrim + Adam
    def __init__(s, x, sg, lr, alt=None, ust=None): s.x, s.sg, s.lr, s.m, s.v, s.t, s.alt, s.ust = x.astype(float), sg, lr, 0, 0, 0, alt, ust
    def sor(s, r, n): e = r.normal(size=(n//2, len(s.x))); s.e = np.concatenate([e, -e]); X = s.x + s.e*s.sg; return X if s.alt is None else np.clip(X, s.alt, s.ust)
    def soyle(s, p):
        q = np.argsort(np.argsort(p))/(len(p)-1) - .5; g = (q[:, None]*s.e).mean(0)/.3; s.t += 1; s.m = .9*s.m + .1*g; s.v = .99*s.v + .01*g*g; s.x = s.x + s.lr*(s.m/(1-.9**s.t))/(np.sqrt(s.v/(1-.99**s.t))+1e-8)
        if s.alt is not None: s.x = np.clip(s.x, s.alt, s.ust)
def olc(g, k, n=1000, toh=5): r = np.random.default_rng(toh); a, y, b, yk, _ = oyna(np.tile(g, (n, 1)), np.tile(k, (n, 1)), r); return dict(kazanc=float(a.mean()), yakalanma=float(y.mean()), one=float((a > 0).mean()), dag=np.bincount(a.astype(int), minlength=N+1).tolist())
if __name__ == '__main__':
    if os.name == 'nt':  # arka planda verimlilik moduna düşmesin
        import ctypes; k = ctypes.windll.kernel32; k.GetCurrentProcess.restype = ctypes.c_void_p; w = (ctypes.c_ulong*3)(1, 5, 0); k.SetProcessInformation(ctypes.c_void_p(k.GetCurrentProcess()), 4, w, 12)
    cik = sys.argv[1]; toh = int(sys.argv[2]) if len(sys.argv) > 2 else 1; r = np.random.default_rng(toh); P, E = 64, 6
    X0 = r.normal(0, .8, (400, NG)); a, y, b, yk, _ = oyna(np.repeat(X0, 4, 0), np.tile(GEV, (1600, 1)), r); K = Es(X0[puan(a, y, yk).reshape(400, 4).mean(1).argmax()], .15, .05); Q = Es(GEV.copy(), np.array([.1, .05, .05]), np.array([.02, .012, .012]), np.array([.7, 0, 0]), np.array([1.8, 1.2, 1.2])); kay = []; t0 = time.time()
    for q in range(601):
        if q % 20 == 0: o = olc(K.x, Q.x, 300); kay.append(dict(q=q, g=K.x.tolist(), k=Q.x.tolist(), **o)); print(q, f"{time.time()-t0:.0f}sn", 'kazanç %.2f yakalanma %.2f önde %.2f' % (o['kazanc'], o['yakalanma'], o['one']), 'kuyruk', Q.x.round(2), flush=True)
        g = K.sor(r, P); a, y, b, yk, _ = oyna(np.repeat(g, E, 0), np.tile(Q.x, (P*E, 1)), r); K.soyle(puan(a, y, yk).reshape(P, E).mean(1))
        if q >= 300: k = Q.sor(r, 32); a, y, b, yk, _ = oyna(np.tile(K.x, (32*12, 1)), np.repeat(k, 12, 0), r); p = -a - .05*b - 2*np.maximum(0, 1.4 - np.repeat(k, 12, 0)[:, 0]); Q.soyle(p.reshape(32, 12).mean(1))
    json.dump(kay, open(f'{cik}/s{toh}.json', 'w'))
