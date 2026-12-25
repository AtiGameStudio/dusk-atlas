// Sugiyama 2008 çember deneyi: 22 araba, 230 m. En uygun hız + öndekini izleme modeli (Cui ve ark. 2017). Mavi araba devreye girince sabit hız tutar, boşluğu hemen kapatmaz.
export const N = 22, L = 230;
export function sim(o = {}) {
  const { carpan = 6, sure = 38, fren = 6.8, mavi = 25.2, B = 11, R = 0, al = .6, be = 13, d0 = 2.9, u = 5.4, lb = 4.3, ko = 1.3 } = o, dt = 1 / 60, hv = g => Math.tanh(g / d0 - 2) + Math.tanh(2), ol = 8.33 / (hv(L / N - lb) - hv(ko)), V = g => g < ko ? 0 : (hv(g) - hv(ko)) * ol;
  const x = [...Array(N)].map((_, i) => -i * L / N), v = Array(N).fill(8.33), K = [], S = [], n = Math.round(carpan / 30 / dt * 2) / 2;
  let birik = 0; for (let f = 0; f <= sure * 30; f++) { K.push([x.slice(), v.slice()]); const t = f / 30; birik += n; for (; birik >= 1; birik--) { const a = []; for (let i = 0; i < N; i++) { const g = (i ? x[i - 1] : x[N - 1] + L) - x[i] - lb, dv = v[(i + N - 1) % N] - v[i]; let ac = al * (V(g) - v[i]) + be * dv / Math.max(1, g) ** 2; if (i === R && t > fren && t < fren + .5) ac = -2.4; if (t < fren) ac = 0;
        if (i === B && t > mavi) { const gu = 2.5 + Math.max(0, -dv) ** 2 / 2; ac = .8 * ((g < gu ? 0 : g < gu + 5 ? u * (g - gu) / 5 : u) - v[i]); } a.push(Math.max(-6, Math.min(2, ac))); S[i] = Math.max(0, (g - .9) * 1.1 + Math.max(0, g - 2) ** 2 * 1.5); } for (let i = 0; i < N; i++) { v[i] = Math.min(S[i], Math.max(0, v[i] + a[i] * dt)); x[i] += v[i] * dt; } } }
  return K;
}
