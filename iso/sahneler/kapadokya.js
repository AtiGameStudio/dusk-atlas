// Kapadokya gecesi: peri bacaları, mağara ev pencereleri, vadide sis, baca dumanı. Alacakaranlık → gece → şafak öncesi, sonda balonlar.
// 1280x720 guaj illüstrasyon (yumuşak büyütme). cfg.tilavet.altyazi'den sure adı değişince sol altta küçük ad belirir.
export async function kur(cfg) {
  const W = 1280, H = 720, cv = document.createElement('canvas'); cv.width = W; cv.height = H;
  const c = cv.getContext('2d'), S = cfg.sure;
  let s = 11; const R = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const SANS = '"Noto Sans", "Segoe UI", Arial, sans-serif', SERIF = '"Noto Serif", Georgia, serif';
  const mix = (a, b, k) => a.map((v, i) => Math.round(v + (b[i] - v) * k));
  const rgb = a => `rgb(${a[0]},${a[1]},${a[2]})`;
  const ss = (a, b, x) => { const k = Math.max(0, Math.min(1, (x - a) / (b - a))); return k * k * (3 - 2 * k); };
  const yeni = (w, h) => { const k = document.createElement('canvas'); k.width = w; k.height = h; return [k, k.getContext('2d')]; };

  // --- yıldızlar + samanyolu (sabit) ---
  const [yk, y] = yeni(W + 200, H);
  for (let i = 0; i < 900; i++) { const a = R() ** 2 * .9; y.fillStyle = `rgba(255,${235 + R() * 20 | 0},${210 + R() * 45 | 0},${a})`; y.fillRect(R() * (W + 200), R() * H * .75, R() < .03 ? 2 : 1, R() < .03 ? 2 : 1); }
  for (let i = 0; i < 2600; i++) { const u = R(), x = u * (W + 200), yy = 60 + u * 260 + (R() - .5) * 120 * (1 - Math.abs(u - .5)); y.fillStyle = `rgba(200,190,255,${R() * .05})`; y.beginPath(); y.arc(x, yy, 2 + R() * 12, 0, 7); y.fill(); }
  const PAR = Array.from({ length: 140 }, () => [R() * (W + 200), R() * H * .7, R() * 6.28, .5 + R()]);

  // --- kaya katmanları: üç tonlu (alacakaranlık/gece/şafak) önceden çizilir ---
  const TON = { aksam: [[190, 120, 120], [120, 70, 80]], gece: [[120, 120, 160], [45, 45, 75]], safak: [[215, 160, 150], [120, 85, 100]] };
  function baca(g, x, taban, h, w, acik, koyu) {
    const gr = g.createLinearGradient(x - w, 0, x + w, 0); gr.addColorStop(0, rgb(acik)); gr.addColorStop(.6, rgb(mix(acik, koyu, .5))); gr.addColorStop(1, rgb(koyu));
    g.fillStyle = gr; g.beginPath(); g.moveTo(x - w, taban);
    g.bezierCurveTo(x - w * .7, taban - h * .5, x - w * .25, taban - h * .85, x - w * .18, taban - h);
    g.lineTo(x + w * .18, taban - h); g.bezierCurveTo(x + w * .25, taban - h * .85, x + w * .7, taban - h * .5, x + w, taban); g.fill();
    g.strokeStyle = rgb(mix(koyu, [20, 15, 30], .25)); g.globalAlpha = .35; g.lineWidth = 1;
    for (let q = 0; q < 7; q++) { const xx = x + (R() - .5) * w * 1.1; g.beginPath(); g.moveTo(xx, taban - 2); g.lineTo(x + (xx - x) * .25, taban - h * (.55 + R() * .4)); g.stroke(); }
    g.globalAlpha = 1;
    const sw = w * (.42 + R() * .2), sh = w * (.22 + R() * .12);
    const sg = g.createLinearGradient(x - sw, 0, x + sw, 0); sg.addColorStop(0, rgb(mix(acik, koyu, .45))); sg.addColorStop(1, rgb(mix(koyu, [15, 10, 20], .45)));
    g.fillStyle = sg; g.beginPath(); g.moveTo(x - sw, taban - h + 2); g.quadraticCurveTo(x - sw * .8, taban - h - sh * 1.6, x, taban - h - sh * 1.7); g.quadraticCurveTo(x + sw * .8, taban - h - sh * 1.6, x + sw, taban - h + 2); g.closePath(); g.fill(); // koyu bazalt şapka
  }
  const PENC = [];
  function katman(derin, ton) {
    const [k, g] = yeni(W + 200, H); const [acik0, koyu0] = TON[ton];
    const sis = [[40, 40, 70], [30, 30, 50], [22, 20, 36]][derin];
    const acik = mix(acik0, sis, [.55, .25, 0][derin]), koyu = mix(koyu0, sis, [.55, .25, .1][derin]);
    s = 100 + derin * 17;
    const taban = [470, 545, 640][derin];
    if (derin === 0) { // uzak düz tepeli yayla
      g.fillStyle = rgb(mix(koyu, acik, .3)); g.beginPath(); g.moveTo(0, H);
      for (let x = 0; x <= W + 200; x += 20) g.lineTo(x, 400 + Math.sin(x / 210) * 18 + Math.sin(x / 53) * 4 + (x > 700 && x < 980 ? -30 : 0));
      g.lineTo(W + 200, H); g.fill();
    }
    g.fillStyle = rgb(koyu); g.fillRect(0, taban - 4, W + 200, H);
    const n = [16, 11, 6][derin];
    for (let i = 0; i < n; i++) {
      const x = (i + .3 + R() * .5) / n * (W + 200), h = [70, 140, 260][derin] * (.7 + R() * .6), w = [22, 40, 75][derin] * (.8 + R() * .4);
      baca(g, x, taban + 6, h, w, acik, koyu);
      if (derin === 2 && ton === 'gece') for (let j = 0; j < 2 + (R() * 3 | 0); j++) PENC.push({ x: x + (R() - .5) * w * .8, y: taban - h * (.15 + R() * .5), w: 7 + R() * 5, h: 10 + R() * 8, kapi: R() < .25, son: .35 + R() * .6, f: R() * 9 });
      if (derin === 1 && ton === 'gece') for (let j = 0; j < 2; j++) if (R() < .6) PENC.push({ x: x + (R() - .5) * w * .7, y: taban - h * (.1 + R() * .4), w: 4, h: 6, kapi: false, son: .3 + R() * .65, f: R() * 9, uzak: 1 });
    }
    if (derin === 2) { // ön planda taş duvar + kayısı ağacı silueti
      g.fillStyle = 'rgb(16,13,22)'; g.beginPath(); g.moveTo(0, H); for (let x = 0; x <= W + 200; x += 30) g.lineTo(x, 680 + Math.sin(x / 40) * 4 + R() * 4); g.lineTo(W + 200, H); g.fill();
      g.strokeStyle = 'rgb(14,11,18)'; g.lineCap = 'round';
      const dal = (x, yy, a, l, k) => { if (k <= 0) return; const x2 = x + Math.cos(a) * l, y2 = yy + Math.sin(a) * l; g.lineWidth = k * 2.2; g.beginPath(); g.moveTo(x, yy); g.lineTo(x2, y2); g.stroke(); dal(x2, y2, a - .45 + R() * .2, l * .75, k - 1); dal(x2, y2, a + .4 + R() * .2, l * .72, k - 1); if (k < 3) { g.fillStyle = 'rgb(14,11,18)'; for (let q = 0; q < 6; q++) { g.beginPath(); g.ellipse(x2 + (R() - .5) * 20, y2 + (R() - .5) * 16, 5, 3, R() * 3, 0, 7); g.fill(); } } };
      dal(1250, 720, -1.75, 120, 7);
    }
    return k;
  }
  const KAT = [0, 1, 2].map(d => ({ aksam: katman(d, 'aksam'), gece: katman(d, 'gece'), safak: katman(d, 'safak') }));

  // vadide köy ışıkları
  const KOY = Array.from({ length: 50 }, () => [R() * (W + 200), 548 + R() * 20, R() * 9, .25 + R() * .7]);
  const BAL = Array.from({ length: 9 }, (_, i) => ({ x: 120 + i * 135 + R() * 60, d: .5 + R() * .5, g: R() * 6, renk: [[200, 60, 50], [230, 160, 40], [70, 120, 190], [180, 70, 140], [60, 150, 110], [220, 110, 60], [90, 80, 170], [210, 190, 80], [160, 50, 60]][i], bas: .86 + R() * .07 }));
  const SURELER = []; let son = '';
  for (const a of (cfg.tilavet && cfg.tilavet.altyazi) || []) { const ad = a[2].split(' · ')[0]; if (ad !== son) { SURELER.push([a[0], ad]); son = ad; } }

  const [AY, ay] = yeni(60, 60); ay.fillStyle = 'rgb(255,243,210)'; ay.beginPath(); ay.arc(30, 30, 22, 0, 7); ay.fill();
  ay.globalCompositeOperation = 'destination-out'; ay.beginPath(); ay.arc(40, 24, 21, 0, 7); ay.fill();
  function gok(u) { // ufuk ve tepe renkleri
    const D = [[0, [40, 30, 80], [230, 120, 80]], [.07, [22, 22, 60], [110, 60, 90]], [.14, [8, 10, 30], [25, 30, 60]], [.8, [8, 10, 30], [25, 30, 60]], [.9, [20, 30, 70], [90, 90, 130]], [1, [60, 80, 140], [240, 170, 140]]];
    let i = 0; while (i < D.length - 2 && u > D[i + 1][0]) i++;
    const k = ss(D[i][0], D[i + 1][0], u); return [mix(D[i][1], D[i + 1][1], k), mix(D[i][2], D[i + 1][2], k)];
  }

  function ciz(t) {
    const u = cfg.kapak ? .9 : t / S, [tepe, ufuk] = gok(u), kay = Math.sin(t / 240) * 60 + (t / S) * 40;
    let g = c.createLinearGradient(0, 0, 0, 560); g.addColorStop(0, rgb(tepe)); g.addColorStop(1, rgb(ufuk)); c.fillStyle = g; c.fillRect(0, 0, W, H);
    const yA = (1 - ss(.0, .12, u)) * 0 + ss(.05, .15, u) * (1 - ss(.86, .97, u));
    if (yA > 0) {
      c.globalAlpha = yA; c.drawImage(yk, -kay * .05 - 50, 0); c.globalAlpha = 1;
      for (const [x, yy, f, b] of PAR) { const a = yA * (.4 + .6 * Math.sin(t * b * 1.3 + f) ** 2); c.fillStyle = `rgba(255,245,225,${a})`; c.beginPath(); c.arc(x - kay * .05 - 50, yy, 1.3, 0, 7); c.fill(); }
      const ky = (t * 37) % 410; if (ky < 1.2 && !cfg.kapak) { } // yer tutucu
    }
    // ay (hilal) yavaş yay
    const ma = .15 + u * .7, mx = 200 + ma * 900, my = 230 - Math.sin(ma * Math.PI) * 130, mA = 1 - ss(.9, 1, u);
    if (mA > 0) {
      g = c.createRadialGradient(mx, my, 10, mx, my, 160); g.addColorStop(0, `rgba(255,240,200,${.22 * mA})`); g.addColorStop(1, 'rgba(255,240,200,0)'); c.fillStyle = g; c.fillRect(mx - 160, my - 160, 320, 320);
      c.globalAlpha = mA; c.drawImage(AY, mx - 30, my - 30); c.globalAlpha = 1;
    }
    // kayan yıldız (nadir, yumuşak)
    const ks = Math.floor(t / 173), kf = t / 173 - ks;
    if (!cfg.kapak && yA > .5 && ((ks * 7919) % 5 === 1) && kf < .012) { const p = kf / .012, x0 = 300 + (ks * 131 % 600), y0 = 80 + (ks * 37 % 120); c.strokeStyle = `rgba(255,250,230,${.6 * Math.sin(p * Math.PI)})`; c.lineWidth = 1.5; c.beginPath(); c.moveTo(x0 + p * 160, y0 + p * 50); c.lineTo(x0 + p * 160 - 40, y0 + p * 50 - 12); c.stroke(); }
    // katmanlar: ton geçişi
    const kA = 1 - ss(.0, .12, u), kS = ss(.82, .98, u);
    KAT.forEach((L, d) => {
      const ox = -100 - kay * [.15, .35, .7][d];
      c.drawImage(L.gece, ox, 0);
      if (kA > 0) { c.globalAlpha = kA; c.drawImage(L.aksam, ox, 0); }
      if (kS > 0) { c.globalAlpha = kS; c.drawImage(L.safak, ox, 0); }
      c.globalAlpha = 1;
      if (d === 1) { // vadi: köy ışıkları + sis
        for (const [x, yy, f, sn] of KOY) { if (u > sn) continue; const a = .6 + .4 * Math.sin(t * 1.7 + f); c.fillStyle = `rgba(255,190,110,${a * (1 - ss(sn - .03, sn, u))})`; c.fillRect(x + ox + 100 - 100, yy, 2, 2); }
        for (let i = 0; i < 4; i++) { const sx = ((t * (3 + i) + i * 400) % (W + 600)) - 300; g = c.createRadialGradient(sx, 560 + i * 8, 10, sx, 560 + i * 8, 340); const sa = .09 + .05 * Math.sin(t / 60 + i); g.addColorStop(0, `rgba(${rgb(mix(ufuk, [200, 200, 230], .5)).slice(4, -1)},${sa})`); g.addColorStop(1, 'rgba(0,0,0,0)'); c.fillStyle = g; c.fillRect(sx - 340, 450, 680, 220); }
      }
      if (d >= 1) for (const p of PENC) { // pencereler
        if ((d === 2) === !!p.uzak) continue;
        const ac = cfg.kapak ? 1 : 1 - ss(p.son - .02, p.son, u); if (ac <= 0) continue;
        const fl = .85 + .1 * Math.sin(t * 3 + p.f) + .05 * Math.sin(t * 11 + p.f * 2), px = p.x + ox, ph = p.kapi ? p.h * 1.6 : p.h;
        g = c.createRadialGradient(px, p.y, 1, px, p.y, p.w * 3.5); g.addColorStop(0, `rgba(255,170,80,${.35 * ac * fl})`); g.addColorStop(1, 'rgba(255,170,80,0)'); c.fillStyle = g; c.fillRect(px - p.w * 4, p.y - p.w * 4, p.w * 8, p.w * 8);
        c.fillStyle = `rgba(255,${190 + 30 * fl | 0},110,${ac})`; c.beginPath(); c.moveTo(px - p.w / 2, p.y + ph / 2); c.lineTo(px - p.w / 2, p.y - ph / 2 + p.w / 2); c.arc(px, p.y - ph / 2 + p.w / 2, p.w / 2, Math.PI, 0); c.lineTo(px + p.w / 2, p.y + ph / 2); c.fill();
      }
      if (d === 2) { // baca dumanı (sağdaki büyük bacanın tepesinden)
        const bx = PENC.length ? PENC[0].x + ox : 400, by = PENC.length ? PENC[0].y - 40 : 400;
        for (let i = 0; i < 18; i++) { const q = ((t * .05 + i / 18) % 1); const x = bx + Math.sin(q * 6 + t * .2) * 10 + q * 60, yy = by - q * 160; c.fillStyle = `rgba(180,180,200,${.08 * (1 - q)})`; c.beginPath(); c.arc(x, yy, 6 + q * 22, 0, 7); c.fill(); }
      }
    });
    // balonlar (şafakta)
    for (const b of BAL) {
      const bu = cfg.kapak ? b.bas + .03 : u; if (bu < b.bas || (cfg.kapak && b.x < 600)) continue;
      const q = (bu - b.bas) / (1 - b.bas + .02), x = b.x - kay * .2 * b.d + Math.sin(t / 30 + b.g) * 8, yy = 520 - (b.g * 23 % 60) - q * (260 + 260 * b.d) - (cfg.kapak ? 60 + b.d * 160 : 0), r = 16 + 18 * b.d;
      const ac = Math.min(1, q * 4 + (cfg.kapak ? 1 : 0));
      c.globalAlpha = ac;
      const ates = .5 + .5 * Math.max(0, Math.sin(t * .7 + b.g * 3)) ** 8;
      g = c.createRadialGradient(x - r * .3, yy - r * .4, 2, x, yy, r * 1.2); g.addColorStop(0, rgb(mix(b.renk, [255, 230, 200], .35))); g.addColorStop(1, rgb(mix(b.renk, [40, 30, 60], .45)));
      c.fillStyle = g; c.beginPath(); c.moveTo(x - r * .35, yy + r * .9); c.bezierCurveTo(x - r * 1.25, yy + r * .2, x - r * 1.1, yy - r * 1.1, x, yy - r * 1.1); c.bezierCurveTo(x + r * 1.1, yy - r * 1.1, x + r * 1.25, yy + r * .2, x + r * .35, yy + r * .9); c.fill();
      c.strokeStyle = 'rgba(0,0,0,.15)'; c.lineWidth = 1; for (let k = -2; k <= 2; k++) { c.beginPath(); c.moveTo(x + k * r * .18, yy + r * .9); c.quadraticCurveTo(x + k * r * .55, yy - r * .1, x + k * r * .1, yy - r * 1.08); c.stroke(); }
      g = c.createRadialGradient(x, yy + r * .9, 1, x, yy + r * .9, r * .5); g.addColorStop(0, `rgba(255,190,90,${.7 * ates})`); g.addColorStop(1, 'rgba(255,150,60,0)'); c.fillStyle = g; c.fillRect(x - r, yy, r * 2, r * 2);
      c.fillStyle = 'rgb(60,40,30)'; c.fillRect(x - r * .17, yy + r * 1.08, r * .34, r * .24);
      c.globalAlpha = 1;
    }
    // sure adı (değişince 10 sn)
    const sa = SURELER.filter(q => q[0] <= t).pop();
    if (sa && !cfg.kapak) { const k = t - sa[0], a = Math.min(1, k / 2) * Math.min(1, Math.max(0, (12 - k) / 2)); if (a > 0) { c.font = `italic 30px ${SERIF}`; c.textAlign = 'left'; c.fillStyle = `rgba(255,236,205,${a * .9})`; c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 8; c.fillText(sa[1] + ' Suresi', 60, 662); c.shadowBlur = 0; } }
    if (cfg.kapak) {
      c.textAlign = 'left'; c.shadowColor = 'rgba(10,5,20,.85)'; c.shadowBlur = 18;
      for (const l of cfg.thumb.yazi) { c.font = `${l.w || 800} ${l.b}px ${l.serif ? SERIF : SANS}`; c.fillStyle = l.renk || '#fff4e0'; c.fillText(l.m, l.x || 60, l.y); }
      c.shadowBlur = 0;
    }
    g = c.createRadialGradient(W / 2, H / 2, 380, W / 2, H / 2, 820); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,.45)'); c.fillStyle = g; c.fillRect(0, 0, W, H);
  }
  return { canvas: cv, ciz };
}
