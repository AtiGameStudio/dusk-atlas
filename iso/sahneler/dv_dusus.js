// Burj Khalifa'dan gerçek zamanlı düşüş. Düz afiş çizimi. Fizik: karesel hava direnci, v_t = 81 / 21,9 / 1 m/sn
import { W, H, PI, kl, lin, sm, mix, rnd, yeni, yazi, vida, daire } from './dv_2d.js';
const G = 9.81, YK = 828, T0 = 1, YU = 300, YA = 1500, Y = h => YA - h / YK * (YA - YU);
const dus = vt => t => t <= 0 ? [0, 0] : [vt * vt / G * Math.log(Math.cosh(G * t / vt)), vt * Math.tanh(G * t / vt)];
const sure = vt => vt / G * Math.acosh(Math.exp(G * YK / vt / vt));
export const CIS = [{ ad: 'BOWLING BALL', vt: 81, x: 678, r: 30 }, { ad: 'TENNIS BALL', vt: 21.9, x: 592, r: 20 }, { ad: 'FEATHER', vt: 1, x: 505, r: 18 }].map(c => ({ ...c, f: dus(c.vt), son: sure(c.vt) }));
export async function kur(cfg) {
  const [cv, g] = yeni(), F = 'Bahnschrift', B = 'Bahnschrift';
  const [arka, a] = yeni(); { const r = rnd(5); a.fillStyle = '#f2b48a'; a.fillRect(0, 0, W, H); [['#f6c79d', 1050], ['#f8d9b4', 760], ['#cfe0d8', 470], ['#9cc9cf', 220]].forEach(([c, y]) => { a.fillStyle = c; a.beginPath(); a.moveTo(0, 0); a.lineTo(0, y); for (let x = 0; x <= W; x += 20) a.lineTo(x, y + Math.sin(x * .006 + y) * 26 + Math.sin(x * .017) * 9); a.lineTo(W, 0); a.fill(); });
    daire(a, 215, 1110, 92, '#e8573c'); // şehir
    [['#d98a6b', 210, 60], ['#a7584f', 150, 44], ['#5b2f45', 90, 40]].forEach(([c, h0, w0], k) => { a.fillStyle = c; let x = -20; while (x < W) { const w = w0 + r() * 60, h = h0 * (.35 + r() * .95); a.fillRect(x, YA - h, w + 1, h + 40); if (r() < .25) a.fillRect(x + w / 2 - 3, YA - h - 40, 6, 42); x += w; } });
    // kule: basamaklı Y plan
    const kx = 850; const kat = [[0, 104], [.1, 98], [.2, 86], [.31, 76], [.42, 64], [.53, 52], [.63, 41], [.72, 31], [.8, 20], [.87, 11], [.93, 5], [1, 1.5]];
    for (let i = 0; i < kat.length - 1; i++) { const y0 = Y(kat[i][0] * YK), y1 = Y(kat[i + 1][0] * YK), w = kat[i][1]; a.fillStyle = '#24324f'; a.fillRect(kx - w, y1, w * 2, y0 - y1 + 1); a.fillStyle = '#3f5a80'; a.fillRect(kx - w, y1, w * .62, y0 - y1 + 1); a.fillStyle = '#f2b48a'; a.fillRect(kx - w * .1, y1, w * .12, y0 - y1 + 1); a.fillStyle = '#18233a'; for (let y = y1 + 10; y < y0; y += 15) a.fillRect(kx - w, y, w * 2, 3); }
    a.fillStyle = '#2b1a30'; a.fillRect(0, YA, W, H - YA); a.fillStyle = '#e8573c'; a.fillRect(0, YA, W, 8); for (let i = 0; i < 60; i++) { a.fillStyle = `rgba(242,180,138,${.05 + r() * .1})`; a.fillRect(r() * W, YA + 30 + r() * 380, 40 + r() * 160, 4); }
    a.font = `600 26px ${B}`; a.textAlign = 'right'; for (const m of [0, 200, 400, 600, 828]) { a.fillStyle = '#24324f'; a.fillRect(962, Y(m) - 1.5, 18, 3); a.textAlign = 'left'; a.fillText(m, 988, Y(m) + 9); }
    vida(a, 850, Y(600) + 40, 11); }
  const cis = (g, i, x, y, r, don) => { g.save(); g.translate(x, y); g.rotate(don); if (i === 0) { daire(g, 0, 0, r, '#1f1a3d'); daire(g, -r * .3, -r * .35, r * .3, '#5a4fa0'); g.fillStyle = '#f8d9b4'; for (const [a, b] of [[.25, -.3], [.55, -.1], [.2, .08]]) { g.beginPath(); g.arc(a * r, b * r, r * .12, 0, 7); g.fill(); } } else if (i === 1) { daire(g, 0, 0, r, '#d6e03c'); g.strokeStyle = '#fdfbe6'; g.lineWidth = r * .16; g.beginPath(); g.arc(-r * 1.1, 0, r * .95, -.85, .85); g.stroke(); g.beginPath(); g.arc(r * 1.1, 0, r * .95, PI - .85, PI + .85); g.stroke(); }
    else { g.fillStyle = '#fffaf0'; g.beginPath(); g.moveTo(-r * 1.5, 0); g.quadraticCurveTo(0, -r * .95, r * 1.6, -r * .1); g.quadraticCurveTo(0, r * .7, -r * 1.5, 0); g.fill(); g.strokeStyle = '#e8573c'; g.lineWidth = 3; g.beginPath(); g.moveTo(-r * 2, r * .1); g.lineTo(r * 1.3, -r * .1); g.stroke(); } g.restore(); };
  const A = cfg.anlat, S = [[A[0], 4.0, 'DROPPED OFF THE BURJ KHALIFA'], [4.0, 6.4, 'THIS IS REAL TIME'], [6.4, A[1], 'GUESS WHEN THE TENNIS BALL LANDS'], [A[1], 12.6, 'ALREADY 200 KM/H'], [A[2], 20.6, 'BOWLING BALL: 16 SECONDS'], [A[3], 26.6, 'AIR HOLDS THE TENNIS BALL AT 80 KM/H'], [A[4], 32.6, 'ON THE MOON THEY LAND TOGETHER'], [33.6, 40, 'LAST CHANCE TO GUESS'], [A[5], 44.5, 'TENNIS BALL: 39 SECONDS'], [A[6], 49, 'FEATHER: ABOUT 14 MINUTES']];
  function ciz(t) {
    const q = t - T0; g.drawImage(arka, 0, 0); g.save(); if (q > CIS[0].son) { const k = Math.exp(-(q - CIS[0].son) * 6) * 12; g.translate(Math.sin(t * 70) * k, Math.cos(t * 83) * k); g.drawImage(arka, 0, 0); }
    CIS.forEach((c, i) => { const yer = q >= c.son; let [d, v] = c.f(Math.min(q, c.son)), h = Math.max(0, YK - d), x = c.x, y = Y(h) - c.r, don = q > 0 ? Math.min(q, c.son) * [2, 5, 0][i] : 0;
      if (i === 2) { x += Math.sin(q * 1.9) * 26 * lin(0, 1, q); don = Math.sin(q * 1.9 + .7) * .5; }
      if (yer) { const z = q - c.son; v = 0; if (i === 0) { y += 16; g.fillStyle = 'rgba(248,217,180,' + .75 * Math.exp(-z * 1.6) + ')'; for (let k = 0; k < 14; k++) { const an = PI + (k + .5) / 14 * PI, s = 1 - Math.exp(-z * 3); g.beginPath(); g.arc(x + Math.cos(an) * 190 * s, YA + Math.sin(an) * 95 * s, 34 * (.5 + s), 0, 7); g.fill(); } } else { const per = .9; let zz = z, e = 1; for (let k = 0; k < 5 && zz > per * e; k++) { zz -= per * e; e *= .68; } y -= 150 * e * e * 4 * (zz / (per * e)) * (1 - zz / (per * e)); don += z * 3; } }
      else if (q > 0 && i < 2) { const L = v * 2.2 * (i ? 1.6 : 1.3); const gr = g.createLinearGradient(0, y - L, 0, y); gr.addColorStop(0, 'rgba(255,250,240,0)'); gr.addColorStop(1, 'rgba(255,250,240,.75)'); g.fillStyle = gr; g.beginPath(); g.moveTo(x - c.r * .8, y); g.lineTo(x, y - L); g.lineTo(x + c.r * .8, y); g.fill(); }
      cis(g, i, x, y, c.r, don);
      if (q > 3) { g.font = `600 28px ${B}`; g.textAlign = 'center'; const m = yer ? c.son.toFixed(1) + ' s' : Math.round(v * 3.6) + ' km/h', w = g.measureText(m).width + 26, yx = yer ? YA + 52 : y + c.r + 36, px = x + (yer ? [34, -34, 0][i] : 0); g.fillStyle = yer ? '#e8573c' : '#24324f'; g.beginPath(); g.roundRect(px - w / 2, yx - 21, w, 42, 8); g.fill(); g.fillStyle = '#fff4e2'; g.fillText(m, px, yx + 10); } });
    g.restore();
    const ay = sm(28.6, 29.3, t) * (1 - sm(32.8, 33.5, t)); if (ay > 0) { g.save(); g.translate(235, 1190); g.scale(ay, ay); g.beginPath(); g.arc(0, 0, 178, 0, 7); g.fillStyle = '#0f1226'; g.fill(); g.clip(); const r = rnd(8); for (let i = 0; i < 40; i++) daire(g, r() * 360 - 180, r() * 300 - 180, 1.5, '#fff'); daire(g, 0, 760, 640, '#c9c4bb'); daire(g, -70, 160, 20, '#a8a39b'); daire(g, 60, 150, 13, '#a8a39b'); const z = (t - 29.3) % 1.7, yy = -120 + Math.min(230, 162 * z * z); [0, 1, 2].forEach(i => cis(g, i, 70 - i * 70, yy, [26, 18, 18][i], i === 2 ? .2 : z)); g.restore(); }
    // sayaç
    g.fillStyle = '#24324f'; g.font = `700 176px ${F}`; g.textAlign = 'left'; g.fillText(Math.max(0, q).toFixed(1), 60, 400); g.font = `600 34px ${B}`; g.fillText('seconds, real time', 66, 448);
    yazi(g, t, S, { font: F, boy: 70, kalin: 700, renk: '#24324f', x: 64, y: 560, en: 365, hiza: 'left', ara: 1.06 });
  } return { canvas: cv, ciz };
}
