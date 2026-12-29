// Bakakaldın: izleyen eliyle ekranın sol yarısını kapatır, sağda canavar gölgesi kediyi korkutur; el çekilince gölgeyi yapan çocuk görünür. Son = ilk.
import { sm, mix, kl, rnd, yeni, yazi, W, H } from './dv_2d.js';
export async function kur(cfg) {
  const [cv, g] = yeni(), S = cfg.sure, F = [100, 1150], K = 3.2, YER = 1290, w = k => 2 * Math.PI * k / S;
  const cene = t => Math.max(0, ...cfg.isir.map(a => t < a || t > a + .32 ? 0 : Math.sin(Math.PI * (t - a) / .32)));
  // dinozor: ayak ortası (0,0), boy ~235, sağa bakar. golge = tek renk
  function dino(j, tek) {
    const c = (r) => { g.fillStyle = tek || r; }, y = (d) => { g.beginPath(); g.fill(new Path2D(d)); };
    c('#3f9d4e'); y('M-20-60 C-60-50-85-30-112-52 C-92-6-50 4-12-22 Z');                       // kuyruk
    c('#2f7d3d'); y('M-30-60 L-34 0 L4 0 L4-14 L-10-18 L0-60 Z');
    c('#4fb75f'); y('M-42-62 C-46-120-18-150 6-172 L48-160 C40-120 44-70 18-44 C-6-26-38-30-42-62 Z'); // gövde
    y('M-34-150 C-34-190-10-204 14-196 L44-172 L46-140 L-20-120 Z'); y('M-10-60 L-2 0 L38 0 L36-14 L18-18 L24-60 Z');
    c('#f3e08a'); if (!tek) y('M36-140 C32-100 34-72 16-50 C10-80 16-110 26-146 Z');
    c('#e2574c'); for (let i = 0; i < 5; i++) { const u = i / 4, x = mix(-44, -14, u), yy = mix(-70, -188, u); g.beginPath(); g.moveTo(x - 1, yy + 14); g.lineTo(x - 22, yy - 8); g.lineTo(x + 9, yy - 12); g.fill(); }
    g.lineCap = 'round'; g.lineWidth = 9; g.strokeStyle = tek || '#2f7d3d'; g.beginPath(); g.moveTo(34, -112); g.lineTo(58, -104); g.lineTo(64, -116); g.moveTo(58, -104); g.lineTo(66, -98); g.stroke();
    g.save(); g.translate(8, -178); g.rotate(j * .42); c('#4fb75f'); y('M-14-6 C0 14 40 22 82 12 L86 2 L0-14 Z'); c('#fff'); for (let i = 0; i < 4; i++) { g.beginPath(); g.moveTo(34 + i * 13, 5); g.lineTo(40 + i * 13, -9); g.lineTo(46 + i * 13, 4); g.fill(); } g.restore();
    g.save(); g.translate(8, -182); g.rotate(-j * .3); c('#4fb75f'); y('M-20 8 C-26-34 2-54 30-46 C48-42 84-40 92-22 C96-12 92-4 86-4 L4 2 Z'); c('#fff'); for (let i = 0; i < 5; i++) { g.beginPath(); g.moveTo(26 + i * 13, -5); g.lineTo(32 + i * 13, 9); g.lineTo(38 + i * 13, -5); g.fill(); } if (!tek) { g.fillStyle = '#fff'; g.beginPath(); g.arc(24, -28, 9, 0, 7); g.fill(); g.fillStyle = '#1c2a1e'; g.beginPath(); g.arc(27, -28, 5, 0, 7); g.fill(); } g.restore();
  }
  const oyuncak = t => { const o = sm(cfg.cek, cfg.cek + .5, t) * (1 - sm(12, 12.5, t)); return { x: 292 + 7 * Math.sin(w(6) * t) + o * 9 * Math.sin(w(22) * t), y: 1196 + 5 * Math.sin(w(4) * t + 1) - .5 * 5, a: .045 * Math.sin(w(6) * t + .6) + o * .07 * Math.sin(w(22) * t), j: cene(t) }; };
  const oval = (x, y, a, b, r, c) => { g.fillStyle = c; g.beginPath(); g.ellipse(x, y, a, b, r, 0, 7); g.fill(); };
  function kedi(t, k, bak) { // k=1 korkmuş, 0 sakin; bak: çocuğa dönme
    const R = '#f08a2c', KO = '#c9641a', tr = k * 3.2 * Math.sin(t * 2 * Math.PI * 14), X = 792 + tr, Y = 1420; g.save(); g.translate(X, Y); g.fillStyle = 'rgba(20,8,20,.35)'; g.beginPath(); g.ellipse(10, 6, 175, 24, 0, 0, 7); g.fill();
    // kuyruk
    const n = 16, kq = []; for (let i = 0; i <= n; i++) { const u = i / n; kq.push([mix(130 + 70 * Math.sin(u * 2.2) + u * 20, 118 + 16 * Math.sin(u * 5), k), mix(-26 - 50 * u * u, -110 - 235 * u, k)]); }
    kq.forEach(([a, b], i) => { const u = i / n, q = mix(17, 19 + 25 * Math.sin(Math.PI * Math.min(1, u * 1.05)), k); if (k > .05) { g.strokeStyle = i % 4 < 2 ? R : KO; g.lineWidth = 7; for (const s of [-1, 1]) { g.beginPath(); g.moveTo(a, b); g.lineTo(a + s * q * 1.35, b - 12 * k); g.stroke(); } } oval(a, b, q, q * .9 + 8, 0, i % 4 < 2 ? R : KO); });
    // bacaklar
    g.strokeStyle = KO; g.lineCap = 'round'; g.lineWidth = 34; const L = [[-92, -120], [100, -125]]; for (const [x, y] of L) { g.beginPath(); g.moveTo(x * .9, mix(-60, y, k)); g.lineTo(x * 1.06, -14); g.stroke(); } g.strokeStyle = R; for (const [x, y] of [[-58, -120], [68, -125]]) { g.beginPath(); g.moveTo(x, mix(-60, y, k)); g.lineTo(x * 1.1, -10); g.stroke(); }
    // gövde: kambur yay
    const top = mix(-165, -285, k), alt = mix(-14, -96, k); g.fillStyle = R; const sirt = u => { const x = mix(-118, 138, u); return [x, mix(mix(-120, -100, u), 0, 0) + (top + 110) * Math.pow(Math.sin(Math.PI * kl(u * .94 + .03)), .8)]; };
    g.beginPath(); g.moveTo(-118, alt); for (let i = 0; i <= 44; i++) { const [x, y] = sirt(i / 44); const d = k * (i % 2 ? 26 : 0); const nx = (x - 10) / 150; g.lineTo(x + nx * d, y - d); } g.quadraticCurveTo(162, alt - 20, 120, alt); g.quadraticCurveTo(10, mix(alt + 14, alt - 58, k), -118, alt); g.fill();
    g.strokeStyle = KO; g.lineWidth = 15; for (const u of [.4, .56, .72]) { const [x, y] = sirt(u); g.beginPath(); g.moveTo(x, y + 8); g.quadraticCurveTo(x + 8, y + 36, x + 2, y + 66); g.stroke(); }
    if (k < 1) oval(-96, -78, 52 * (1 - k), 74 * (1 - k), 0, R);
    // kafa
    const kx = -128, ky = mix(-168, -150, k), ku = k; g.translate(kx, ky); g.rotate(mix(-.05 - .06 * bak, .16, k));
    g.fillStyle = R; for (const s of [-1, 1]) { g.save(); g.translate(s * 44, -44); g.rotate(s * mix(.12, .95, ku)); g.fillStyle = R; g.beginPath(); g.moveTo(-27, 16); g.lineTo(2, -54); g.lineTo(27, 16); g.fill(); g.fillStyle = '#ffc2b0'; g.beginPath(); g.moveTo(-12, 8); g.lineTo(2, -30); g.lineTo(13, 8); g.fill(); g.restore(); }
    oval(0, 0, 78, 66, 0, R); oval(0, 28, 40, 27, 0, '#ffe7cc'); g.strokeStyle = KO; g.lineWidth = 9; for (const s of [-1, 0, 1]) { g.beginPath(); g.moveTo(s * 17, -60); g.lineTo(s * 13, -38); g.stroke(); }
    for (const s of [-1, 1]) { const ex = s * 32, ry = mix(17, 27, k); oval(ex, -8, 23, ry, 0, '#fff8d8'); const bx = mix(-12 * bak, 8, k), by = mix(2, -11, k); oval(ex + bx, -8 + by, mix(9, 7, k), mix(13, 9, k), 0, '#1d1220'); if (k < .6) { const h = (1 - k / .6); g.save(); g.beginPath(); g.ellipse(ex, -8, 24, ry + 1, 0, 0, 7); g.clip(); g.fillStyle = KO; g.fillRect(ex - 26, -8 - ry - 2, 52, (ry * .95) * h + 2); g.restore(); } }
    g.fillStyle = '#d4566a'; g.beginPath(); g.moveTo(-9, 18); g.lineTo(9, 18); g.lineTo(0, 27); g.fill(); if (k > .3) oval(0, 41, 11 * k, 13 * k, 0, '#5a1626'); else { g.strokeStyle = '#7a3a2a'; g.lineWidth = 5; g.beginPath(); g.moveTo(-17, 39); g.lineTo(17, 39); g.stroke(); }
    g.strokeStyle = '#fff3e0'; g.lineWidth = 4; for (const s of [-1, 1]) for (const q of [-7, 5]) { g.beginPath(); g.moveTo(s * 44, 28 + q * .4); g.lineTo(s * 100, 24 + q * 1.8 - k * 10); g.stroke(); } g.restore();
  }
  function cocuk(t, o) {
    const gul = sm(cfg.cek, cfg.cek + .3, t) * (1 - sm(12, 12.4, t)), z = gul * 4 * Math.sin(w(26) * t);
    oval(280, 1540, 210, 26, 0, 'rgba(20,8,20,.35)'); g.fillStyle = '#31539e'; g.beginPath(); g.roundRect(110, 1462, 330, 74, 37); g.fill(); oval(422, 1512, 40, 25, 0, '#ffd3ae'); oval(130, 1514, 40, 25, 0, '#ffd3ae');
    g.save(); g.beginPath(); g.moveTo(205, 1360); g.quadraticCurveTo(270, 1338, 335, 1360); g.lineTo(362, 1500); g.lineTo(178, 1500); g.fillStyle = '#4c78d6'; g.fill(); g.clip(); g.fillStyle = '#8fb2f2'; for (let i = 0; i < 5; i++) g.fillRect(150, 1372 + i * 30, 240, 11); g.restore();
    // kol
    g.lineCap = 'round'; g.lineJoin = 'round'; g.strokeStyle = '#4c78d6'; g.lineWidth = 40; g.beginPath(); g.moveTo(326, 1388); g.lineTo(388, 1330); g.lineTo(mix(o.x, 388, .35) + 14, 1262); g.stroke(); g.strokeStyle = '#ffd3ae'; g.lineWidth = 28; g.beginPath(); g.moveTo(mix(o.x, 388, .3) + 10, 1256); g.lineTo(o.x + 6, o.y + 10); g.stroke();
    g.strokeStyle = '#4c78d6'; g.lineWidth = 38; g.beginPath(); g.moveTo(212, 1388); g.lineTo(178, 1450); g.lineTo(212, 1482); g.stroke(); oval(222, 1484, 20, 18, 0, '#ffd3ae');
    // kafa
    g.save(); g.translate(258, 1312 + z); g.rotate(-.06); oval(0, 6, 66, 62, 0, '#ffd3ae'); oval(-60, 12, 13, 17, 0, '#f5bd94'); g.fillStyle = '#3b2320'; g.beginPath(); g.moveTo(-68, 10); g.bezierCurveTo(-84, -78, 62, -92, 68, -8); g.lineTo(44, -26); g.lineTo(28, -8); g.lineTo(4, -30); g.lineTo(-16, -8); g.lineTo(-40, -20); g.fill();
    g.strokeStyle = '#3b2320'; g.lineWidth = 6; for (const x of [2, 40]) if (gul > .5) { g.beginPath(); g.arc(x, 14, 10, Math.PI, 2 * Math.PI); g.stroke(); } else oval(x + 2, 9, 6.5, 9, 0, '#2a1715');
    oval(-14, 28, 12, 8, 0, 'rgba(240,110,100,.45)'); oval(53, 27, 10, 8, 0, 'rgba(240,110,100,.45)'); g.fillStyle = '#8c2734'; g.beginPath(); g.moveTo(2, 32); g.quadraticCurveTo(22, 36, 42, 31); g.quadraticCurveTo(24, 46 + gul * 16, 2, 32); g.fill(); g.restore();
  }
  function oda(t, o) {
    g.fillStyle = '#3a2350'; g.fillRect(0, 0, W, YER); g.save(); g.beginPath(); g.rect(0, 0, W, YER); g.clip();
    const q = g.createRadialGradient(F[0] + 640, 900, 120, F[0] + 640, 900, 760); q.addColorStop(0, '#ffd98c'); q.addColorStop(.55, '#f4a95c'); q.addColorStop(.8, 'rgba(190,96,84,.55)'); q.addColorStop(1, 'rgba(58,35,80,0)'); g.fillStyle = q; g.fillRect(0, 0, W, YER);
    // gölge: fenerden oyuncağa gerçek izdüşüm
    g.save(); g.translate(F[0], F[1]); g.scale(K, K); g.translate(o.x - F[0], o.y - F[1]); g.rotate(o.a); dino(o.j, '#2b1433'); g.restore();
    g.strokeStyle = '#2b1433'; g.lineCap = 'round'; g.lineWidth = 28 * K; g.beginPath(); g.moveTo(F[0] + (o.x + 6 - F[0]) * K, F[1] + (o.y + 12 - F[1]) * K); g.lineTo(F[0] + (o.x + 40 - F[0]) * K, F[1] + (1262 - F[1]) * K); g.stroke(); g.restore();
    g.fillStyle = '#5b2f3c'; g.fillRect(0, YER, W, H - YER); g.fillStyle = '#7d4650'; g.fillRect(0, YER - 16, W, 20); g.fillStyle = '#6b3946'; for (let i = 0; i < 6; i++) g.fillRect(0, YER + 50 + i * i * 20 + i * 40, W, 6);
    oval(560, 1530, 620, 150, 0, '#8a3f63'); oval(560, 1530, 560, 126, 0, '#a5527a');
  }
  function fener() {
    [['#d2574f', 26, 170, 60], ['#3e8f8a', 38, 150, 56], ['#e0a63c', 22, 166, 62], ['#6a5bb0', 34, 150, 60], ['#d2574f', 28, 160, 58]].forEach(([c, x, en, h], i) => { const y = 1500 - (i + 1) * 60; g.fillStyle = c; g.beginPath(); g.roundRect(x, y, en, h, 8); g.fill(); g.fillStyle = 'rgba(255,255,255,.65)'; g.fillRect(x + 14, y + 12, en - 60, 7); });
    g.save(); g.translate(F[0], F[1]); g.rotate(-.33); const q = g.createLinearGradient(0, 0, 420, 0); q.addColorStop(0, 'rgba(255,240,170,.75)'); q.addColorStop(1, 'rgba(255,240,170,0)'); g.fillStyle = q; g.beginPath(); g.moveTo(8, -26); g.lineTo(420, -200); g.lineTo(420, 200); g.lineTo(8, 26); g.fill(); g.fillStyle = '#2c3e66'; g.beginPath(); g.roundRect(-92, -18, 74, 36, 10); g.fill(); g.fillStyle = '#4a66a4'; g.beginPath(); g.moveTo(-26, -18); g.lineTo(6, -32); g.lineTo(6, 32); g.lineTo(-26, 18); g.fill(); oval(8, 0, 8, 30, 0, '#fff6cf'); g.restore();
    g.fillStyle = '#2c3e66'; g.beginPath(); g.moveTo(20, 1200); g.lineTo(74, 1162); g.lineTo(96, 1200); g.fill();
  }
  const el = new Path2D('M-92 210 C-130 150-150 90-176 40 C-190 10-150-14-126 14 L-88 66 L-100-120 C-102-156-54-158-50-122 L-38 0 L-30-168 C-28-204 20-204 20-168 L18 0 L40-146 C46-180 90-172 86-138 L68 14 L102-82 C114-112 152-98 144-66 C130 10 122 110 84 210 Z');
  function perde(t, v) { if (v <= 0) return; g.save(); g.globalAlpha = v; g.fillStyle = '#ff5a4d'; g.fillRect(0, 0, 540, H); const p = 1 + .035 * Math.sin(w(13) * t); g.save(); g.translate(270, 900); g.scale(1.25 * p, 1.25 * p); g.fillStyle = 'rgba(255,255,255,.2)'; g.fill(el); g.strokeStyle = '#fff'; g.lineWidth = 10; g.lineJoin = 'round'; g.setLineDash([26, 17]); g.stroke(el); g.restore(); g.fillStyle = '#fff'; g.textAlign = 'center'; g.font = '900 76px Verdana'; ['ELİNİ', 'BURAYA', 'KOY'].forEach((s, i) => g.fillText(s, 285, 350 + i * 88)); g.restore(); }
  return { canvas: cv, ciz(t) {
    const o = oyuncak(t), kap = sm(cfg.kapan, cfg.kapan + .45, t), v = 1 - sm(cfg.ac, cfg.ac + .7, t) + kap, bak = sm(cfg.sakin - .3, cfg.sakin, t) * (1 - kap), k = 1 - sm(cfg.sakin, cfg.sakin + .55, t) + sm(cfg.kapan + .1, cfg.kapan + .45, t);
    g.globalAlpha = 1; oda(t, o); fener(); kedi(t, kl(k), bak); cocuk(t, o); g.save(); g.translate(o.x, o.y); g.rotate(o.a); dino(o.j); g.restore(); oval(o.x + 6, o.y + 4, 22, 17, 0, '#ffd3ae'); perde(t, kl(v));
    const Z = { font: 'Verdana', renk: '#fff', zemin: '#2b1433', boy: 52, x: 740, y: 330, en: 340, kose: 22, pay: 24, kalin: 900 };
    yazi(g, t, [[-1, cfg.soru - .1, 'Sakın kaldırma'], [cfg.soru, cfg.cek - .05, 'Kedi neden korktu?'], [cfg.kapan + .1, S + 1, 'Sakın kaldırma']], Z);
    yazi(g, t, [[cfg.cek, cfg.kapan, 'Şimdi elini çek']], { ...Z, x: 495, en: 860, boy: 76, renk: '#2b1433', zemin: '#ffe14a', pay: 36 }); } }; }
