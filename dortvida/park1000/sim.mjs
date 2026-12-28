// 1000 araba paralel park öğreniyor (One Screw Left, uzun 1). Her arabanın kendi beyni var: 8 girdi → 12 gizli → direksiyon + gaz.
// KURAL 'kati': park hâlindeki arabaya dokunan elenir. KURAL 'temas': dokunmak serbest, park hâlindeki araba itilince kayar. Puan iki kuralda da aynı.
export const L = 4.2, G = 1.66, DING = 2.45, ARKA = .85, YOL = 7.4, DT = 1 / 30, KARAR = 6, SURE = 20, KY = 1.12, NI = 8, NH = 12, NG = NI * NH + NH + NH * 2 + 2, SIRA = .7;
export const rng = s => () => { s = (Math.imul(s, 1664525) + 1013904223) >>> 0; return s / 4294967296; };
export const gaus = r => Math.sqrt(-2 * Math.log(r() + 1e-9)) * Math.cos(6.283185 * r());
export const baslar = r => [6.3 + (r() - .5) * 1.6, 3.35 + (r() - .5) * .5, (r() - .5) * .12];
const H = new Float64Array(NH), I = new Float64Array(NI);
function beyin(g, O) { let p = 0; for (let j = 0; j < NH; j++) { let q = g[p++]; for (let i = 0; i < NI; i++) q += g[p++] * I[i]; H[j] = Math.tanh(q); } for (let k = 0; k < 2; k++) { let q = g[p++]; for (let j = 0; j < NH; j++) q += g[p++] * H[j]; O[k] = Math.tanh(q); } }
// iki dikdörtgen (biri eksene paralel, merkezi px,KY): çakışma yoksa null, varsa en kısa ayırma [eksen x, eksen y, derinlik] (arabayı iten yön)
export function cakis(x, y, a, px) { const c = Math.cos(a), s = Math.sin(a); let en = null;
  for (const [ax, ay] of [[1, 0], [0, 1], [c, s], [-s, c]]) { const m = (x - px) * ax + (y - KY) * ay, k = L / 2 * Math.abs(c * ax + s * ay) + G / 2 * Math.abs(-s * ax + c * ay) + L / 2 * Math.abs(ax) + G / 2 * Math.abs(ay) - Math.abs(m); if (k <= 0) return null; if (!en || k < en[2]) en = [ax * Math.sign(m || 1), ay * Math.sign(m || 1), k]; }
  return en; }
export function dene(g, bas, bosluk, kural, iz) {
  let [x, y, a] = bas, v = 0, d = 0, dur = 0, ok = 0, c = 0, t = 0, enIyi = 9, yol = 0, itme = 0, vurus = 0, degdi = 0; const O = [0, 0], K = [], ON = [0, 1, 2].map(i => bosluk / 2 + L / 2 + i * (L + SIRA)), AR = ON.map(q => -q);
  const orta = () => (ON[0] + AR[0]) / 2, hata = () => Math.abs(y - KY) * 1.1 + Math.max(0, Math.abs(x - orta()) - .5) * .5 + Math.abs(Math.sin(a)) * 1.6;
  for (; t < SURE / DT; t++) {
    const ex = L / 2 * Math.abs(Math.cos(a)) + G / 2 * Math.abs(Math.sin(a));
    if (t % KARAR === 0) { I[0] = (x - orta()) / 4; I[1] = (y - KY) / 2; I[2] = Math.sin(a) * 2; I[3] = Math.cos(a); I[4] = v / 1.9; I[5] = d / .62; I[6] = (ON[0] - L / 2 - x - ex) / 3; I[7] = (x - ex - AR[0] - L / 2) / 3; beyin(g, O); }
    d += Math.max(-.075, Math.min(.075, O[0] * .62 - d)); v += Math.max(-.1, Math.min(.1, (Math.abs(O[1]) < .12 ? 0 : O[1] * 1.9) - v));
    const w = L / 2 - ARKA, ax = x - Math.cos(a) * w + Math.cos(a) * v * DT, ay = y - Math.sin(a) * w + Math.sin(a) * v * DT; a += v / DING * Math.tan(d) * DT; x = ax + Math.cos(a) * w; y = ay + Math.sin(a) * w; yol += Math.abs(v) * DT;
    let dg = 0;
    for (const [S, yon] of [[ON, 1], [AR, -1]]) for (let i = 0; i < 3; i++) { const z = cakis(x, y, a, S[i]); if (!z) continue; dg = 1; if (kural === 'kati') { c = 1; break; }
      if (!degdi) vurus = Math.max(vurus, Math.abs(v));
      if (i === 0 && Math.abs(z[0]) > .8 && -z[0] * yon > 0) { // boyuna temas: komşu kayar, zincir uzadıkça ağırlaşır
        let n = 1; while (n < 3 && (S[n] - S[n - 1]) * yon - L < .06) n++; const pay = z[2] / Math.abs(z[0]), it = pay * (.75 / n); S[0] += yon * it; itme += it; for (let j = 1; j < 3; j++) { const m = S[j - 1] + yon * L; if ((S[j] - m) * yon < 0) S[j] = m; } x -= yon * (pay - it); v *= 1 - .06 * n; }
      else { x += z[0] * z[2]; y += z[1] * z[2]; v *= .3; } }
    degdi = dg;
    if (!c) { const co = Math.cos(a), s = Math.sin(a), alt = y - L / 2 * Math.abs(s) - G / 2 * Math.abs(co), ust = y + L / 2 * Math.abs(s) + G / 2 * Math.abs(co); if (alt < .02) c = 3; else if (ust > YOL || Math.abs(x) > 15) c = 4; }
    if (iz) K.push([x, y, a, d, v, ON[0], AR[0], ON[1], AR[1], ON[2], AR[2], dg]);
    if (c) break;
    enIyi = Math.min(enIyi, hata());
    if (Math.abs(y - KY) < .3 && Math.abs(Math.sin(a)) < .11 && x < ON[0] && x > AR[0] && Math.abs(v) < .06) { if (++dur > 25) { ok = 1; break; } } else dur = 0;
  }
  const puan = ok ? 10 + (1 - t * DT / SURE) * 3 - hata() : 5 - hata() * 1.2 - enIyi * .4 - (c ? 1.2 : 0) - (yol < 1 ? 2 : 0);
  return { ok, puan, c, t: t * DT, itme, vurus, K };
}
export function sinav(g, bosluk, kural, n = 400) { const r = rng(777), s = { ok: 0, kaza: 0, itme: 0, vurus: 0, t: 0 }; for (let i = 0; i < n; i++) { const z = dene(g, baslar(r), bosluk, kural); s.ok += z.ok; s.kaza += z.c > 0; if (z.ok) { s.itme += z.itme; s.vurus += z.vurus; s.t += z.t; } } const k = Math.max(1, s.ok); return { ok: s.ok / n, kaza: s.kaza / n, itme: s.itme / k, vurus: s.vurus / k, t: s.t / k }; }
