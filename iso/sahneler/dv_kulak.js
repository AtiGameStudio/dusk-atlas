// Kulak deneyi: sesin spektrogramı kazak örgüsü olarak. Boğuk kayıt = 5 kalın sıra, temiz kayıt = 40 ince sıra.
import { W, H, kl, lin, sm, rnd, yeni, yazi } from './dv_2d.js';
export async function kur(cfg) {
  const [cv, g] = yeni(), CX = 18, CY = 15, NX = 60, NY = 128, X0 = 4, Y0 = 41, ZEMIN = '#123c34', R = ['#1a4d42', '#2f7a5c', '#e9a13b', '#f6d9a0', '#fff6e2'];
  const sus = []; const r = rnd(3); // kenar deseni: vida başı motifleri + zikzak
  const VID = ['..xxx..', '.xxxxx.', 'xx...xx', 'xxxxxxx', '.xxxxx.', '..xxx..'];
  const des = (y0, kir) => { for (let i = 0; i < NX; i++) { sus.push([i, y0 + (i % 6 < 3 ? i % 6 : 6 - i % 6), '#e9a13b']); sus.push([i, y0 + 15 + (i % 6 < 3 ? 3 - i % 6 : i % 6 - 3), '#e9a13b']); } for (let k = 0; k < 6; k++) VID.forEach((s, j) => [...s].forEach((c, i) => c === 'x' && sus.push([k * 10 + 1 + i, y0 + 6 + j, k === kir ? '#e2341d' : '#f6d9a0']))); };
  des(12, -1); des(100, 4); for (let i = 0; i < NX; i++) for (const y of [2, 5, 8, 119, 122, 125]) if ((i + y) % 2) sus.push([i, y, '#e9a13b']);
  // ilmek yolu
  const ilmek = (c, x, y) => { const a = x * CX, b = y * CY; c.moveTo(a + 1.2, b - 4); c.lineTo(a + 5.5, b - 4); c.lineTo(a + 9, b + 6); c.lineTo(a + 12.5, b - 4); c.lineTo(a + 16.8, b - 4); c.lineTo(a + 11.5, b + 12.5); c.quadraticCurveTo(a + 9, b + 15, a + 6.5, b + 12.5); c.closePath(); };
  const boya = (c, L) => { const m = new Map(); for (const [x, y, k] of L) { if (!m.has(k)) m.set(k, []); m.get(k).push([x, y]); } for (const [k, v] of m) { c.fillStyle = k; c.beginPath(); v.forEach(p => ilmek(c, ...p)); c.fill(); } };
  const [ark, a] = yeni(); a.fillStyle = '#0a2621'; a.fillRect(0, 0, W, H); { const L = []; for (let y = 0; y < NY; y++) for (let x = 0; x < NX; x++) L.push([x, y, r() < .5 ? ZEMIN : '#154439']); boya(a, L); boya(a, sus); }
  // yün tüyü
  const [tuy, q] = yeni(); q.lineWidth = 1; for (let i = 0; i < 9000; i++) { q.strokeStyle = r() < .5 ? 'rgba(255,255,255,.10)' : 'rgba(0,0,0,.16)'; const x = r() * W, y = r() * H; q.beginPath(); q.moveTo(x, y); q.quadraticCurveTo(x + r() * 10 - 5, y + r() * 8, x + r() * 16 - 8, y + r() * 14 - 4); q.stroke(); }
  const V = cfg.veri, A = cfg.anlat, P = [...cfg.boguk.map(([t, c]) => [t, c, 'az']), [A[3], 0, 'cok']].sort((x, y) => x[0] - y[0]);
  const S = [[-1, 3.5, 'CAN YOU UNDERSTAND THIS?'], [3.6, 6.5, 'ANY WORDS IN THERE?'], [6.5, 9, 'ONE MORE TIME'], [9.1, 12, 'NOW WITH THE MISSING PARTS'], [12.05, 14.6, '“THE PLUMBER LEFT A SCREW IN MY SOUP”'], [14.7, 18.5, 'THE FIRST ONE AGAIN'], [18.6, 22.6, 'THE SOUND NEVER CHANGED'], [22.7, 25.3, 'A NEW ONE. NO HELP.'], [25.35, 28.2, 'WHAT DID IT SAY?'], [28.2, 30.8, 'LAST CHANCE'], [30.9, 34, 'WRITE WHAT YOU HEARD']];
  function ciz(t) {
    g.drawImage(ark, 0, 0); let p = P[0]; for (const k of P) if (t >= k[0] - .05) p = k; const v = V[p[1]], u = (t - p[0]) / v.sn, L = [], bit = 1 - sm(p[0] + v.sn + 1.6, p[0] + v.sn + 2.2, t);
    // temiz kayda geçerken 5 kalın sıra 40 ince sıraya ayrılır
    const M = v[p[2]], n = M.length, k = 40 / n; for (let x = 0; x < 48; x++) { const c = x / 48; if (c > u) break; const taze = kl(1 - (u - c) * 9); for (let y = 0; y < 40; y++) { let s = +M[n - 1 - Math.floor(y / k)][x]; if (p[2] === 'az' && y % 8 === 7) s = 0; if (!s) continue; if (rnd(x * 57 + y * 131 + 7)() > bit) continue; if (taze > .55) s = Math.min(4, s + 1); L.push([X0 + x, Y0 + y, R[s]]); } }
    boya(g, L); if (u > 0 && u < 1) { const x = (X0 + u * 48) * CX; g.strokeStyle = '#d9dfe2'; g.lineWidth = 9; g.lineCap = 'round'; g.beginPath(); g.moveTo(x, Y0 * CY - 60); g.lineTo(x, (Y0 + 40) * CY + 60); g.stroke(); g.fillStyle = '#e9a13b'; g.beginPath(); g.arc(x, Y0 * CY - 64, 17, 0, 7); g.fill(); } // şiş
    g.drawImage(tuy, 0, 0);
    yazi(g, t, S, { font: 'Candara', boy: 74, kalin: 700, renk: '#123c34', zemin: '#fff6e2', x: 495, y: 1330, en: 760, ara: 1.08, pay: 46, kose: 6 });
  }
  return { canvas: cv, ciz };
}
