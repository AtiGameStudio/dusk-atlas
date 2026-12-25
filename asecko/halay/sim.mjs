// Halay: 8 kişi el ele, davul yok. Kimse kimseyi duymaz; herkes yalnızca iki elindeki çekişi ve kendi adımını bilir.
// Adım düzeni verilir (üç adım sağa, bir tekme); öğrenilen şey HIZ: ağ, adım temposunu her an hızlandırır ya da yavaşlatır.
export const N = 8, ROL = ['başı', 'dayı', 'orta', 'orta', 'dayı2', 'orta', 'orta', 'çocuk'].map((_, i) => i === 0 ? 0 : i === 4 ? 2 : i === 7 ? 3 : 1); // 0 halaybaşı, 1 orta, 2 dayı, 3 çocuk
export const M = [75, 70, 72, 68, +(globalThis.process?.env.DAYI || 130), 71, 66, 28], TEMPO = [.50, .54, .47, .52, .38, .51, .55, .70]; // kütle kg, doğal tempo (tur/sn)
export const DT = 1 / 40, SURE = 16, ARA = .82, KOP = 1.24, BAS = .46, GI = 5, GH = 6, NB = GI * GH + GH + GH + 1, NG = NB * 4;
export const rng = s => () => { s = (Math.imul(s, 1664525) + 1013904223) >>> 0; return s / 4294967296; };
export const gaus = r => Math.sqrt(-2 * Math.log(r() + 1e-9)) * Math.cos(6.283185 * r());
export const adimHizi = f => { const b = (f % 1) * 4, k = Math.floor(b), u = Math.sin(Math.PI * (b - k)); return k < 3 ? 1.5 * u * u : -.75 * u * u; };
export function ag(g, r, I) { const o = r * NB; let c = g[o + NB - 1]; for (let j = 0; j < GH; j++) { let q = g[o + GI * GH + j]; for (let i = 0; i < GI; i++) q += g[o + j * GI + i] * I[i]; c += g[o + GI * GH + GH + j] * Math.tanh(q); } return Math.tanh(c); }
// O.sabit = {i, tempo}: i. kişi kimseyi dinlemez, verilen tempoda oynar (kim belirliyor sınavı). O.sagir: hiçbiri çekişi hissetmez
export function dene(g, tohum, O = {}) {
  const r = rng(tohum); for (let i = 0; i < 5; i++) r();
  const x = [], v = Array(N).fill(0), H = Array(N).fill(0), f = [], w = TEMPO.map(t => t * (1 + (r() - .5) * .1)), el = Array(N - 1).fill(1), dus = Array(N).fill(0), K = []; let kop = 0, bas = 0, uyum = 0, ilk = SURE, n = 0; const f0 = [], son = Array(N).fill(-9);
  for (let i = 0; i < N; i++) { x[i] = -i * ARA; f[i] = r() * .5; }
  const T = Math.round((O.sure || SURE) / DT);
  for (let t = 0; t < T; t++) {
    const F = Array(N).fill(0), cek = Array(N).fill(0), itk = Array(N).fill(0), yeni = t % 3 === 0; // cek: öndekinin eli, itk: arkadakinin eli
    for (let i = 0; i < N - 1; i++) { if (!el[i]) continue; const d = x[i] - x[i + 1], q = (d - ARA) * 260 + (v[i] - v[i + 1]) * 34; F[i] -= q; F[i + 1] += q; itk[i] = -q / 120; cek[i + 1] = q / 120;
      if (d > KOP) { el[i] = 0; kop++; ilk = Math.min(ilk, t * DT); dus[i] = dus[i + 1] = t * DT + .001; } else if (d < BAS && t * DT - son[i] > .5) { bas++; son[i] = t * DT; } }
    for (let i = 0; i < N; i++) {
      const a = f[i] * 6.283185; if (yeni) H[i] = ag(g, ROL[i], [Math.sin(a), Math.cos(a), O.sagir ? 0 : Math.max(-2, Math.min(2, cek[i])), O.sagir ? 0 : Math.max(-2, Math.min(2, itk[i])), v[i]]); const c = O.sabit?.i === i ? O.sabit.tempo : w[i] * (1 + .7 * H[i]);
      f[i] += c * DT; const dt = dus[i] ? 0 : adimHizi(f[i]); v[i] += (M[i] * 7 * (dt - v[i]) + F[i]) / M[i] * DT; x[i] += v[i] * DT;
      if (!f0[i] && t * DT > (O.sure || SURE) / 2) f0[i] = f[i];
    }
    if (kop === 0) { let c = 0; for (let i = 0; i < N - 1; i++) c += Math.cos((f[i] - f[i + 1]) * 6.283185); uyum += c / (N - 1); n++; }
    if (O.iz) K.push([x.slice(), f.slice(), el.slice(), dus.slice()]);
  }
  const u = n ? uyum / T : 0, tempo = f.map((q, i) => (q - f0[i]) / ((O.sure || SURE) / 2));
  return { puan: u * 10 + ilk / SURE * 4 - kop * .3 - bas * .15, uyum: u, ilk, kop, bas, tempo, K };
}
export function egit(tohum, O = {}) {
  const P = { n: 48, nesil: 150, dene: 3, elit: 5, ...O }, r = rng(tohum); let H = Array.from({ length: P.n }, () => Float64Array.from({ length: NG }, () => gaus(r) * .8)); const gec = [];
  for (let q = 0; q < P.nesil; q++) {
    const B = Array.from({ length: P.dene }, () => Math.floor(r() * 1e9)), s = H.map(g => { const Z = B.map(b => dene(g, b)); return { g, p: Z.reduce((a, z) => a + z.puan, 0) / P.dene, sag: Z.filter(z => !z.kop).length / P.dene, u: Z.reduce((a, z) => a + z.uyum, 0) / P.dene }; }).sort((a, b) => b.p - a.p);
    gec.push({ q, B, p: s[0].p, sag: s.reduce((a, z) => a + z.sag, 0) / P.n, u: s[0].u, N: P.sakla ? s.map(z => z.g) : [s[0].g] });
    const Y = s.slice(0, P.elit).map(z => z.g), sg = .3 * (.35 + .65 * Math.exp(-q / 60)), sec = () => s[Math.floor(r() ** 2 * P.n * .5)].g;
    while (Y.length < P.n) { const a = sec(), b = sec(), cap = r() < .4, R = [0, 1, 2, 3].map(() => cap && r() < .5); Y.push(Float64Array.from({ length: NG }, (_, i) => (R[Math.floor(i / NB)] ? b[i] : a[i]) + (r() < .25 ? gaus(r) * sg : 0))); } H = Y;
  }
  return gec;
}
