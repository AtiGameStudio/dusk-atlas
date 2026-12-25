// Gel gel gel: değnekçi arabayı görür ama süremez, şoför sürer ama göremez. Aralarında yalnızca 6 kelime var, anlamları verilmez.
// Değnekçi: 5 girdi → 8 gizli → 6 kelime (en yüksek puanlı söylenir). Şoför: her kelime için bir direksiyon + bir gaz değeri. Hepsi rastgele başlar, çiftler birlikte elenir.
export const KEL = ['GEL', 'SAĞ', 'SOL', 'TOPLA', 'İLERİ', 'DUR'], L = 4.2, G = 1.66, DING = 2.45, ARKA = .85, BOSLUK = 6.7, YOL = 7.4, DT = 1 / 30, KARAR = 12, SURE = 15;
export const NW = 5 * 8 + 8 + 8 * 6 + 6, NG = NW + 12;
const KY = 1.12, PARK = [[BOSLUK / 2 + L / 2, KY], [-BOSLUK / 2 - L / 2, KY]];
export const rng = s => () => { s = (Math.imul(s, 1664525) + 1013904223) >>> 0; return s / 4294967296; };
export const gaus = r => Math.sqrt(-2 * Math.log(r() + 1e-9)) * Math.cos(6.283185 * r());
const KOSE = [[L / 2, G / 2], [L / 2, -G / 2], [-L / 2, -G / 2], [-L / 2, G / 2]];
function carp(x, y, a) { // 0 yok, 1 ön araba, 2 arka araba, 3 kaldırım, 4 karşı taraf
  const c = Math.cos(a), s = Math.sin(a), P = KOSE.map(([u, v]) => [x + u * c - v * s, y + u * s + v * c]);
  for (const p of P) { if (p[1] < .02) return 3; if (p[1] > YOL || Math.abs(p[0]) > 15) return 4; }
  for (let i = 0; i < 2; i++) { const [px, py] = PARK[i]; let ayri = false;
    for (const [ax, ay] of [[1, 0], [0, 1], [c, s], [-s, c]]) { const d = Math.abs((x - px) * ax + (y - py) * ay), r1 = L / 2 * Math.abs(c * ax + s * ay) + G / 2 * Math.abs(-s * ax + c * ay), r2 = L / 2 * Math.abs(ax) + G / 2 * Math.abs(ay); if (d > r1 + r2) { ayri = true; break; } }
    if (!ayri) return i + 1; }
  return 0; }
export function soyle(g, x, y, a) { const I = [x / 4, (y - KY) / 2, Math.sin(a) * 2, Math.cos(a), (x - ((y - KY) * 2)) / 5]; let k = 0, en = -1e9; const H = []; for (let j = 0; j < 8; j++) { let q = g[40 + j]; for (let i = 0; i < 5; i++) q += g[j * 5 + i] * I[i]; H.push(Math.tanh(q)); } for (let w = 0; w < 6; w++) { let q = g[96 + w]; for (let j = 0; j < 8; j++) q += g[48 + w * 8 + j] * H[j]; if (q > en) { en = q; k = w; } } return k; }
export const anlam = g => KEL.map((_, k) => { const v = Math.tanh(g[NW + k * 2 + 1] * 1.3); return [Math.tanh(g[NW + k * 2] * 1.3), Math.abs(v) < .18 ? 0 : v]; }); // [direksiyon: + sol, gaz: + ileri]
export const TURKCE = [[0, -.7], [-1, -.7], [1, -.7], [0, -.4], [0, .7], [0, 0]];
export const icinde = (x, y, a) => Math.abs(y - KY) < .3 && Math.abs(Math.sin(a)) < .11 && Math.abs(x) < 1.15;
export function dene(g, bas, sozluk, iz) {
  let [x, y, a] = bas, d = 0, v = 0, k = 0, olc = 0, dur = 0, yol = 0, enIyi = 9; const S = sozluk || anlam(g), K = [], hata = () => Math.abs(y - KY) * 1.1 + Math.max(0, Math.abs(x) - .7) * .5 + Math.abs(Math.sin(a)) * 1.6; let t = 0, c = 0;
  for (; t < SURE / DT; t++) {
    if (t % KARAR === 0) k = soyle(g, x, y, a);
    d += Math.max(-.075, Math.min(.075, S[k][0] * .62 - d)); v += Math.max(-.1, Math.min(.1, S[k][1] * 1.9 - v));
    const ax = x - Math.cos(a) * (L / 2 - ARKA), ay = y - Math.sin(a) * (L / 2 - ARKA), a2 = a + v / DING * Math.tan(d) * DT, bx = ax + Math.cos(a) * v * DT, by = ay + Math.sin(a) * v * DT; a = a2; x = bx + Math.cos(a) * (L / 2 - ARKA); y = by + Math.sin(a) * (L / 2 - ARKA); yol += Math.abs(v) * DT;
    if (iz) K.push([x, y, a, d, v, k]);
    c = carp(x, y, a); if (c) break;
    enIyi = Math.min(enIyi, hata()); if (icinde(x, y, a) && Math.abs(v) < .06) { if (++dur > 25) { olc = 1; if (!iz || dur > 45) break; } } else { dur = 0; olc = 0; }
  }
  const puan = olc ? 10 + (1 - t * DT / SURE) * 3 - hata() : 5 - hata() * 1.2 - enIyi * .4 - (c ? 1.2 : 0) - (yol < 1 ? 2 : 0);
  return { ok: !!olc, puan, c, t: t * DT, K };
}
export const baslar = r => [6.3 + (r() - .5) * 1.6, 3.35 + (r() - .5) * .5, (r() - .5) * .12];
export function egit(tohum, O = {}) {
  const P = { n: 60, nesil: 400, bas: 6, elit: 6, mut: .32, ...O }, r = rng(tohum); let N = Array.from({ length: P.n }, () => Float64Array.from({ length: NG }, () => gaus(r) * .9)); const gec = [];
  for (let q = 0; q < P.nesil; q++) {
    const B = Array.from({ length: P.bas }, () => baslar(r)), s = N.map(g => { let p = 0, ok = 0, c = 0; for (const b of B) { const z = dene(g, b); p += z.puan; ok += z.ok; c += z.c > 0; } return { g, p: p / P.bas, ok, c }; }).sort((a, b) => b.p - a.p);
    gec.push({ q, B, N: O.sakla ? s.map(z => z.g) : [s[0].g], ok: s.reduce((a, z) => a + z.ok, 0) / P.n / P.bas, c: s.reduce((a, z) => a + z.c, 0) / P.n / P.bas, en: s[0].ok });
    const Y = s.slice(0, P.elit).map(z => z.g), sec = () => s[Math.floor(r() ** 2 * P.n * .5)].g, sg = P.mut * (.35 + .65 * Math.exp(-q / 150));
    while (Y.length < P.n) { const a = sec(), b = sec(), cap = r() < .3; Y.push(Float64Array.from({ length: NG }, (_, i) => (cap && r() < .5 ? b[i] : a[i]) + (r() < .25 ? gaus(r) * sg : 0))); } N = Y;
  }
  return gec;
}
export function sinav(g, n = 200, sozluk) { const r = rng(777); let ok = 0; const say = Array(6).fill(0); for (let i = 0; i < n; i++) { const z = dene(g, baslar(r), sozluk, 1); ok += z.ok; z.K.forEach(k => say[k[5]]++); } return { ok: ok / n, say }; }
