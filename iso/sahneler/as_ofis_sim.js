// Ofis ekosistemi: çay (ot), çalışan (av), müdür (yırtıcı). Her birinin beyni 14 bağlantılı küçük bir ağ; bölünürken bağlantılar biraz değişir.
export const EN = 1000, BOY = 1000;
export function calistir(tohum = 1, ADIM = 4600, O = {}) {
  let s = tohum; const r = () => { s = (Math.imul(s, 1664525) + 1013904223) >>> 0; return s / 4294967296; }, ga = () => Math.sqrt(-2 * Math.log(r() + 1e-9)) * Math.cos(6.283 * r());
  const P = { cay: 80, cayHiz: .62, cE: 34, cBol: 120, cHiz: 2.1, mHiz: 2.35, mE: 62, mBol: 230, mGor: 230, cGor: 170, mGid: .16, cGid: .13, nC: 50, nM: 5, bek: 45, mut: .28, ...O };
  let no = 0; const yeni = (tur, x, y, e, w, nesil) => ({ no: no++, tur, x, y, a: r() * 6.283, e, w: w || Array.from({ length: 14 }, () => ga() * .8), nesil, yas: 0, bek: 0, v: 0 });
  let C = Array.from({ length: P.nC }, () => yeni(0, r() * EN, r() * BOY, 60, null, 0)), M = Array.from({ length: P.nM }, () => yeni(1, r() * EN, r() * BOY, 130, null, 0)), T = Array.from({ length: P.cay }, () => ({ x: 30 + r() * (EN - 60), y: 30 + r() * (BOY - 60), t: 0 }));
  const kare = [], say = [], olay = [], omur = []; let yak = 0;
  const enYakin = (b, L, g) => { let d = g * g, e = null; for (const o of L) { const q = (o.x - b.x) ** 2 + (o.y - b.y) ** 2; if (q < d) { d = q; e = o; } } return e ? [e, Math.sqrt(d)] : null; };
  const gir = (b, n, g) => { if (!n) return [0, 0, 0]; const q = Math.atan2(n[0].y - b.y, n[0].x - b.x) - b.a, k = 1 - n[1] / g; return [Math.sin(q), Math.cos(q), k]; };
  const yur = (b, i, vm) => { const w = b.w; let d = 0, h = 0; for (let j = 0; j < 7; j++) { d += w[j] * i[j]; h += w[7 + j] * i[j]; } b.a += Math.tanh(d) * .22; b.v = vm * (.25 + .75 / (1 + Math.exp(-h * 1.5))); b.x += Math.cos(b.a) * b.v; b.y += Math.sin(b.a) * b.v; if (b.x < 18 || b.x > EN - 18) { b.a = Math.PI - b.a; b.x = Math.max(18, Math.min(EN - 18, b.x)); } if (b.y < 18 || b.y > BOY - 18) { b.a = -b.a; b.y = Math.max(18, Math.min(BOY - 18, b.y)); } b.yas++; };
  const kacis = L => L.length ? L.reduce((q, c) => { let k = 0, n = 0; for (let j = 0; j < 12; j++) { const a = j / 12 * 6.283, i = [0, 0, 0, Math.sin(a), Math.cos(a), .6, 1], d = Math.tanh(i.reduce((z, v, y) => z + v * c.w[y], 0)); if (Math.abs(Math.sin(a)) > .3) { k += d * Math.sin(a) < 0 ? 1 : 0; n++; } } return q + k / n; }, 0) / L.length : null;
  const ogren = [];
  for (let t = 0; t < ADIM; t++) {
    if (t % 100 === 0) ogren.push(kacis(C));
    if (r() < P.cayHiz * (1 - T.length / P.cay)) T.push({ x: 30 + r() * (EN - 60), y: 30 + r() * (BOY - 60), t });
    const YC = [], YM = [];
    for (const c of C) { const n = enYakin(c, T, P.cGor), m = enYakin(c, M, P.cGor); yur(c, [...gir(c, n, P.cGor), ...gir(c, m, P.cGor), 1], P.cHiz); c.e -= P.cGid * (.5 + .5 * (c.v / P.cHiz) ** 2); if (n && n[1] < 22) { T.splice(T.indexOf(n[0]), 1); c.e += P.cE; } if (c.e > P.cBol && C.length + YC.length < 170) { c.e /= 2; YC.push(yeni(0, c.x, c.y, c.e, c.w.map(q => q + ga() * P.mut), c.nesil + 1)); } if (c.e <= 0) { c.ol = 1; omur.push([t, c.yas, 'a']); } }
    C = C.filter(c => !c.ol).concat(YC);
    for (const m of M) { if (m.bek > 0) { m.bek--; m.v = 0; m.e -= P.mGid * .5; } else { const n = enYakin(m, C.filter(c => !c.ol), P.mGor), k = enYakin(m, M.filter(o => o !== m), 90); yur(m, [...gir(m, n, P.mGor), ...gir(m, k, 90), 1], P.mHiz); m.e -= P.mGid * (.5 + .5 * (m.v / P.mHiz) ** 2); if (n && n[1] < 26) { n[0].ol = 1; m.e += P.mE; m.bek = P.bek; yak++; omur.push([t, n[0].yas, 'y']); olay.push([t, n[0].x, n[0].y]); } } if (m.e > P.mBol) { m.e /= 2; YM.push(yeni(1, m.x, m.y, m.e, m.w.map(q => q + ga() * P.mut), m.nesil + 1)); } if (m.e <= 0) m.ol = 1; }
    C = C.filter(c => !c.ol); M = M.filter(m => !m.ol).concat(YM);
    say.push([T.length, C.length, M.length]); if (O.iz && t % O.iz === 0) kare.push({ C: C.map(b => [b.no, b.x, b.y, b.a, b.v, b.e, b.nesil]), M: M.map(b => [b.no, b.x, b.y, b.a, b.v, b.bek, b.nesil]), T: T.map(b => [b.x, b.y, t - b.t]) });
  }
  return { ogren, say, kare, olay, omur, yak, kacis: kacis(C), nesilC: Math.max(0, ...C.map(c => c.nesil)), nesilM: Math.max(0, ...M.map(m => m.nesil)) };
}
