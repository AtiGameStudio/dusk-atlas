"""python asecko/kazi/egit.py <kart klasörü> <çıktı.pt> : kazınmış karttan eşyayı tanıyan küçük ağ. Son 60 kart sınav için ayrılır."""
import sys, os, json, numpy as np, torch, torch.nn as nn, torch.nn.functional as F
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../rl')); from halay_egit import tamhiz; tamhiz(); torch.manual_seed(3); torch.set_num_threads(6)
A = json.load(open(sys.argv[1]+'/adlar.json', encoding='utf8')); X = np.stack([np.fromfile(f'{sys.argv[1]}/k{k}.bin', 'u1').reshape(-1, 48, 48, 3) for k in range(13)]).astype('f4')/255; N = X.shape[1]
Xt = torch.from_numpy(X).permute(0, 1, 4, 2, 3); gy, gx = torch.meshgrid(torch.arange(48.), torch.arange(48.), indexing='ij')
def maske(n, r):  # rastgele kazıma: 1–9 çizgi
    M = torch.zeros(n, 48, 48); k = r.integers(1, 10, n)
    for j in range(9):
        p = torch.from_numpy(r.uniform(0, 48, (n, 4)).astype('f4')); a, b = p[:, :2, None, None], p[:, 2:, None, None]; d = b-a; g = torch.stack([gx, gy])[None]; u = (((g-a)*d).sum(1)/((d*d).sum(1)+1e-3)).clamp(0, 1); m = ((g-a-d*u[:, None])**2).sum(1) < 3.4**2; M = torch.maximum(M, m*torch.from_numpy((k > j).astype('f4'))[:, None, None])
    return M
def ag(): return nn.Sequential(nn.Conv2d(4, 24, 5, 2, 2), nn.ReLU(), nn.Conv2d(24, 48, 3, 2, 1), nn.ReLU(), nn.Conv2d(48, 64, 3, 2, 1), nn.ReLU(), nn.Flatten(), nn.Linear(64*36, 96), nn.ReLU(), nn.Linear(96, 12))
gir = lambda x, m: torch.cat([(x-.5)*2*m[:, None], m[:, None]], 1)
if __name__ == '__main__':
    r = np.random.default_rng(1); g = ag(); o = torch.optim.Adam(g.parameters(), 1e-3); an = {}; gor = 0; Tx = Xt[:12, -60:].reshape(-1, 3, 48, 48); Ty = torch.arange(12).repeat_interleave(60); Tm = maske(720, np.random.default_rng(5)); T1 = torch.ones(720, 48, 48)
    def sinav():
        with torch.no_grad(): return [float((g(gir(Tx, m)).argmax(1) == Ty).float().mean()) for m in (Tm, T1)]
    for k in range(1501):
        if k in (0, 5, 20, 50, 100, 200, 400, 800, 1500): an[gor] = {a: b.clone() for a, b in g.state_dict().items()}; print(gor, 'kart, kısmi/tam kazınmış doğru', *[round(q*100, 1) for q in sinav()], flush=True)
        y = r.integers(0, 12, 64); i = r.integers(0, N-60, 64); x = Xt[y, i]; m = maske(64, r); l = F.cross_entropy(g(gir(x, m)), torch.from_numpy(y)); o.zero_grad(); l.backward(); o.step(); gor += 64
    torch.save(dict(an=an, ad=A), sys.argv[2])
    with torch.no_grad(): p = F.softmax(g(gir(Xt[12, :], torch.ones(N, 48, 48))), 1); w = p.argmax(1); print('tavuk →', {A[k]: int((w == k).sum()) for k in range(12) if (w == k).any()}, 'ortalama eminlik', round(float(p.max(1)[0].mean()), 3))
