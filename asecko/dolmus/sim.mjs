// Dolmuşta para uzatmak: arkadaki yolcu 100 lira yollar, 4 kişi elden ele şoföre taşır, 70 lira üstü aynı yoldan döner.
// İki ayrı kalabalık birlikte öğrenir. ARADAKİ: her an tut / uzat / cebe at. ARKADAKİ: para kaybolunca suçla / sus. Neyin ne zaman çalınacağı YAZILI DEĞİL.
// Arkadaki, paranın düştüğünü mü cebe girdiğini mi bilmez; sadece kimde ve o an yolun sarsıp sarsmadığını bilir.
export const N = 4, DT = .2, GA = 5, HA = 5, GS = 4, HS = 4, NA = HA * (GA + 1) + 3 * (HA + 1), NS = HS * (GS + 1) + HS + 1;
export const rng = s => () => { s = (s + 0x6D2B79F5) | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
export const gaus = r => Math.sqrt(-2 * Math.log(r() + 1e-9)) * Math.cos(6.283185 * r());
function ag(g, I, h, c) { const n = I.length, z = []; let p = 0; for (let j = 0; j < h; j++) { let q = g[p + n]; for (let i = 0; i < n; i++) q += g[p + i] * I[i]; p += n + 1; z[j] = Math.tanh(q); } const o = []; for (let k = 0; k < c; k++) { let q = g[p + h]; for (let j = 0; j < h; j++) q += g[p + j] * z[j]; p += h + 1; o[k] = q; } return o; }
export const karar = (g, sar, geri, uzak, sure) => { const o = ag(g, [sar ? 1 : -1, geri ? 1 : -1, uzak / 2 - 1, sure / 2 - 1, sar ? 1 - sure : sure - 1], HA, 3), m = Math.max(...o), e = o.map(v => Math.exp(v - m)), t = e[0] + e[1] + e[2]; return e.map(v => v / t); };
export const suphe = (g, sar, geri, uzak, sure) => 1 / (1 + Math.exp(-ag(g, [sar ? 1 : -1, geri ? 1 : -1, uzak / 2 - 1, sure / 2 - 1], HS, 1)[0]));
// O.cukur: saniyede çukur sayısı (0 = asfalt)
export function tur(P, S, r, O = {}) {
  const ck = O.cukur ?? .3, p = Array(N).fill(0), iz = []; let sar = 0, yer = 0, geri = 0, sure = 0, son = null, t = 0; // yer 0 = arkadakinin dibi, 3 = şoförün dibi
  const bit = (tip) => { son = { tip, yer, geri, sar: sar > 0, sure, t }; };
  for (; t < 40 && !son; t += DT) {
    if (sar > 0) sar -= DT; else if (r() < ck * DT) { sar = .8; if (r() < .10) { bit('dustu'); break; } }
    const s = sar > 0, k = karar(P[yer], s, geri, yer, Math.min(4, sure)), z = r(), a = z < k[0] ? 0 : z < k[0] + k[1] ? 1 : 2;
    if (O.iz) iz.push([t, yer, geri, s, a]);
    if (a === 0) { sure += DT; continue; }
    if (a === 2) { bit('cebe'); break; }
    if (r() < (s ? .35 : .01)) { bit('dustu'); break; }
    sure = 0; if (!geri) { if (yer === N - 1) geri = 1; else yer++; } else if (yer === 0) { son = { tip: 'tamam', t }; } else yer--;
  }
  let sp = 0, suc = false; if (!son) son = { tip: 'gec', t };
  if (son.tip === 'tamam') { for (let i = 0; i < N; i++) p[i] += .25; sp = 1; }
  if (son.tip === 'dustu' || son.tip === 'cebe') {
    const q = suphe(S, son.sar, son.geri, son.yer, Math.min(4, son.sure)), para = son.geri ? .7 : 1; suc = r() < q;
    if (son.tip === 'cebe') { p[son.yer] += suc ? -1.5 : para; sp = suc ? .6 : 0; } else { p[son.yer] -= suc ? .6 : .1; sp = suc ? -1 : 0; }
  }
  return { p, sp, son, suc, iz };
}
export const bos = () => ({ n: 0, tamam: 0, cebe: 0, cebeS: 0, dus: 0, dusS: 0, gec: 0, sucS: 0, sucD: 0, yan: 0, yakala: 0 });
export function say(z, a) { z.n++; const s = a.son; if (s.tip === 'tamam') z.tamam++; else if (s.tip === 'gec') z.gec++; else { const c = s.tip === 'cebe'; if (c) { z.cebe++; if (s.sar) z.cebeS++; if (a.suc) z.yakala++; } else { z.dus++; if (s.sar) z.dusS++; if (a.suc) z.yan++; } if (a.suc) s.sar ? z.sucS++ : z.sucD++; } }
export function egit(tohum, O = {}) {
  const K = { a: 64, s: 32, nesil: 300, tur: 60, ...O }, r = rng(tohum), G = []; let A = Array.from({ length: K.a }, () => Float64Array.from({ length: NA }, () => gaus(r) * .8)), S = Array.from({ length: K.s }, () => Float64Array.from({ length: NS }, () => gaus(r) * .8));
  for (let q = 0; q < K.nesil; q++) {
    const pa = Array(K.a).fill(0), ps = Array(K.s).fill(0), z = bos();
    for (let e = 0; e < K.tur; e++) { const d = [...A.keys()]; for (let i = d.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [d[i], d[j]] = [d[j], d[i]]; }
      for (let i = 0; i < K.a / N; i++) { const L = d.slice(i * N, i * N + N), s = (i + e * (K.a / N)) % K.s; for (let m = 0; m < 2; m++) { const y = tur(L.map(j => A[j]), S[s], r, O); y.p.forEach((v, j) => pa[L[j]] += v); ps[s] += y.sp; say(z, y); } } }
    G.push({ q, z, ...(K.sakla?.(q) ? { A, S } : {}) });
    const nes = (X, p, el, sg) => { const s = [...X.keys()].sort((a, b) => p[b] - p[a]), n = X.length, Y = s.slice(0, el).map(i => X[i]), sec = () => X[s[Math.floor(r() ** 1.7 * n * .6)]]; while (Y.length < n) { const a = sec(), b = sec(), c = r() < .3; Y.push(a.map((v, i) => (c && r() < .5 ? b[i] : v) + (r() < .2 ? gaus(r) * sg : 0))); } return Y; };
    if (q < K.nesil - 1) { const sg = .12 + .3 * Math.exp(-q / 50); A = nes(A, pa, 6, sg); S = nes(S, ps, 3, sg); }
  }
  return { G, A, S };
}
export function sinav(A, S, n, O = {}, t = 77) { const r = rng(t), z = bos(); for (let i = 0; i < n; i++) say(z, tur(Array.from({ length: N }, () => A[Math.floor(r() * A.length)]), S[Math.floor(r() * S.length)], r, O)); return z; }
