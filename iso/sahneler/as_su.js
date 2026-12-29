// Su içmeyi öğrenen test mankeni (Asecko). Veri: asecko/su/pisir.py → as_su_veri.json (her kare simülasyondan). Görünüm: sarı çarpışma testi stüdyosu, ekranda tek mavi şey su. Başka videoda tekrar kullanma.
import { sm, mix, kl, rnd, yeni, yazi, daire, W, H } from './dv_2d.js';
export async function kur(cfg) {
  const V = await (await fetch('sahneler/as_su_veri.json')).json(), [cv, g] = yeni(), F = 'Bahnschrift, "Arial Narrow", Arial', SARI = '#f6b81a', MUR = '#17150f', KRM = '#e9dfc8', SU = '#0a62e8', C = cfg.cekim;
  const UST = 28, ON = 26;
  function manken(L, f, kap, ince) { // birim cm, y yukarı
    const n = L.f.length, i = Math.min(n - 1, Math.floor(f)), j = Math.min(n - 1, i + 1), u = kl(f - i), A = L.f[i], B = L.f[j], q = A.slice(0, 9).map((v, k) => mix(v, B[k], u)), [om, di, bi, bo, ag, su, ic, yz] = q, [BH, BW] = kap;
    const ex = UST * Math.cos(om), ey = UST * Math.sin(om), bx = ex + ON * Math.cos(om + di), by = ey + ON * Math.sin(om + di), hc = Math.cos(bo), hs = Math.sin(bo), hx = 1 + 3 * hc - 9 * hs, hy = 13 + 3 * hs + 9 * hc, lw = ince ? 1.1 : .75;
    const cz = (P, w, c) => { g.beginPath(); P.forEach(([x, y], k) => g[k ? 'lineTo' : 'moveTo'](x, y)); g.lineWidth = w; g.strokeStyle = c; g.lineCap = g.lineJoin = 'round'; g.stroke(); }, uzuv = (a, b, w) => { cz([a, b], w + lw * 2, MUR); cz([a, b], w, KRM); }, hedef = (x, y, r) => { g.fillStyle = '#fff'; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); g.fillStyle = MUR; for (const k of [0, 2]) { g.beginPath(); g.moveTo(x, y); g.arc(x, y, r, k * Math.PI / 2, (k + 1) * Math.PI / 2); g.fill(); } g.lineWidth = lw * .7; g.strokeStyle = MUR; g.beginPath(); g.arc(x, y, r, 0, 7); g.stroke(); };
    // gövde, masa
    g.fillStyle = KRM; g.strokeStyle = MUR; g.lineWidth = lw; g.beginPath(); g.moveTo(-9, 3); g.quadraticCurveTo(-8, 10, -3, 11); g.lineTo(5, 11); g.quadraticCurveTo(9, 8, 9, 2); g.lineTo(8, -46); g.lineTo(-9, -46); g.closePath(); g.fill(); g.stroke();
    uzuv([1, 10], [1 + 1.5 * hc - 5 * hs, 13 + 1.5 * hs + 5 * hc], 5.5);
    g.fillStyle = MUR; g.fillRect(14, -26.4, 60, 2.4); g.fillRect(40, -46, 3, 20);
    // yere/masaya giden su: birikinti, kayıttaki yer payı kadar
    const yr = q[8]; if (yr > .01) { g.fillStyle = SU; g.beginPath(); g.ellipse(30, -23.8, 15 * Math.sqrt(yr), 1.1 * Math.sqrt(yr) * (BW / 6.6), 0, 0, 7); g.fill(); }
    // kafa
    g.save(); g.translate(hx, hy); g.rotate(bo); g.fillStyle = KRM; g.lineWidth = lw; g.beginPath(); g.moveTo(-8.6, 3); g.bezierCurveTo(-8.6, 13, 8, 13, 8.8, 4); g.lineTo(9.4, 1.4); g.lineTo(11, -.6); g.lineTo(9.2, -1.4); const m = ag * 2.6; g.lineTo(9.1, -3 + m * .35); g.lineTo(4.2, -3.1); g.lineTo(8.4, -3.3 - m); g.lineTo(7.6, -7.4 - m * .7); g.lineTo(0, -8.4 - m * .3); g.bezierCurveTo(-7, -8, -8.6, -3, -8.6, 3); g.closePath(); g.fill(); g.stroke(); g.fillStyle = MUR; g.beginPath(); g.arc(5.6, 3.2, 1.05, 0, 7); g.fill(); if (!ince) cz([[3.6, 5.8], [7.6, 5.4]], .7, MUR); hedef(-1.6, 1.6, 3.1);
    if (yz > .015) { const r = rnd(7), nD = Math.ceil(Math.min(1, yz * 1.6) * 13); g.fillStyle = SU; for (let k = 0; k < nD; k++) { const a = -.9 + r() * 2.4, R = 8.2 - r() * 4.5, X = Math.cos(a) * R, Y = Math.sin(a) * R, ak = (f * .05 * (0.4 + r()) + r()) % 1; g.beginPath(); g.ellipse(X, Y - ak * 6, .55 + r() * .5, 1 + r() * .9, 0, 0, 7); g.fill(); } } g.restore();
    // bardak + su yüzeyi (yer çekimine dik)
    g.save(); g.translate(bx, by); g.rotate(bi); g.beginPath(); g.moveTo(-BW / 2, BH / 2); g.lineTo(-BW / 2, -BH / 2); g.lineTo(BW / 2, -BH / 2); g.lineTo(BW / 2, BH / 2); g.closePath(); g.fillStyle = 'rgba(255,255,255,.55)'; g.fill(); if (su > .004) { g.save(); g.clip(); g.rotate(-bi); let a = -30, b = 30; const kose = [[-BW / 2, BH / 2], [-BW / 2, -BH / 2], [BW / 2, -BH / 2], [BW / 2, BH / 2]].map(([x, y]) => [x * Math.cos(bi) - y * Math.sin(bi), x * Math.sin(bi) + y * Math.cos(bi)]), alan = s => { let P = kose, O = [], T = 0; P.forEach((p, k) => { const r = P[(k + 1) % 4]; if (p[1] <= s) O.push(p); if ((p[1] <= s) !== (r[1] <= s)) { const w = (s - p[1]) / (r[1] - p[1]); O.push([mix(p[0], r[0], w), s]); } }); O.forEach((p, k) => { const r = O[(k + 1) % O.length]; T += p[0] * r[1] - r[0] * p[1]; }); return Math.abs(T) / 2; }; for (let k = 0; k < 18; k++) { const s = (a + b) / 2; alan(s) < su * .8 * BW * BH ? a = s : b = s; } g.fillStyle = SU; g.fillRect(-40, -40, 80, 40 + a); g.restore(); }
    g.lineWidth = lw; g.strokeStyle = MUR; g.lineJoin = 'round'; g.stroke(); if (BH > 15) cz([[BW / 2, BH * .32], [BW / 2 + 5, BH * .28], [BW / 2 + 5, -BH * .22], [BW / 2, -BH * .26]], 1.5, MUR); g.restore();
    // uçan damlalar
    g.fillStyle = SU; const D = A[9]; for (let k = 0; k < D.length; k += 3) { g.beginPath(); g.arc(D[k] / 10, D[k + 1] / 10, (ince ? .55 : .28) + Math.sqrt(D[k + 2] / 100) * .62, 0, 7); g.fill(); }
    // kol en üstte
    uzuv([0, 0], [ex, ey], 5.6); uzuv([ex, ey], [bx - Math.cos(om + di) * 1.5, by - Math.sin(om + di) * 1.5], 4.8); g.fillStyle = KRM; g.lineWidth = lw; g.strokeStyle = MUR; g.beginPath(); g.ellipse(bx, by, 3.3, 2.7, bi, 0, 7); g.fill(); g.stroke(); hedef(0, 0, 2.7); hedef(ex, ey, 2.5); return q; }
  function cetvel() { g.fillStyle = MUR; g.fillRect(0, 0, W, 26); for (let x = 0; x < W; x += 26) g.fillRect(x, 26, 5, x % 130 ? 22 : 44); g.save(); g.fillStyle = MUR; for (let x = -60; x < W + 60; x += 120) { g.beginPath(); g.moveTo(x, 1868); g.lineTo(x + 60, 1868); g.lineTo(x + 20, 1920); g.lineTo(x - 40, 1920); g.fill(); } g.restore(); }
  const st = { font: F, renk: '#fff', zemin: MUR, boy: 62, x: 495, y: 262, en: 800, kose: 2, pay: 30 };
  return { canvas: cv, ciz(t) {
    const p = C.findLast(c => t >= c.t) || C[0], k = V[p.v], f = Math.max(0, (t - p.t) * 30 * (p.hiz || 1) + (p.bas || 0)); g.fillStyle = SARI; g.fillRect(0, 0, W, H); let ic = 0, yz = 0, yr = 0;
    if (k.L.length > 1) { const say = 6, bw = 160, bh = 132, s = 2.02; for (let i = 0; i < 40; i++) { const x = 92 + (i % say) * bw, y = 524 + Math.floor(i / say) * bh; g.save(); g.beginPath(); g.rect(x - 32, y - 92, bw - 8, bh - 8); g.fillStyle = 'rgba(255,255,255,.16)'; g.fill(); g.clip(); g.translate(x, y - 21); g.scale(s, -s); const q = manken(k.L[i], f, k.kap, 1); g.restore(); ic += q[6] / 40; yz += q[7] / 40; yr += q[8] / 40; } }
    else { const z = p.yakin || 12.6, [ox, oy] = p.orta || [14, 2]; g.save(); g.translate(W / 2 - ox * z, 960 + oy * z); g.scale(z, -z); const q = manken(k.L[0], f, k.kap); g.restore(); [ic, yz, yr] = q.slice(6, 9); }
    cetvel(); if (p.et) { g.textAlign = 'left'; g.font = `700 46px ${F}`; const w = g.measureText(p.et).width; g.fillStyle = MUR; g.fillRect(60, 336, w + 48, 70); g.fillStyle = SARI; g.fillText(p.et, 84, 387); }
    if (p.say) { const L = [['AĞIZ', ic, SU], ['YÜZ', yz, MUR], ['YER', yr, MUR]]; L.forEach(([a, v, c], i) => { const x = 70 + i * 290, y = p.sy || 1480; g.fillStyle = c; g.fillRect(x, y - 78, 266, 104); g.fillStyle = '#fff'; g.textAlign = 'left'; g.font = `700 34px ${F}`; g.fillText(a, x + 16, y - 6); g.textAlign = 'right'; g.font = `700 58px ${F}`; g.fillText('%' + Math.round(v * 100), x + 252, y - 4); }); }
    yazi(g, t, cfg.yazi, st);
  } };
}
