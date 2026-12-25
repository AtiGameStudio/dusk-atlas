// Ramazan günü: eski şehrin damından tek bir gün; hilal, sahur karanlığı, seher, gündüz pusu, gün batımı, fenerli gece.
// Guaş boya görünümü. İnsan figürü yok. cfg.fazlar [[t, faz]], metin öndeki alçak duvarda. 1280x720, yumuşak büyütme.
export async function kur(cfg) {
  const W = 1280, H = 720, cv = document.createElement('canvas'); cv.width = W; cv.height = H;
  const c = cv.getContext('2d'), S = cfg.sure, ALT = (cfg.tilavet && cfg.tilavet.altyazi) || [];
  let s = 19; const R = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const SERIF = 'Georgia, "Noto Serif", serif';
  const ss = (a, b, x) => { const k = Math.max(0, Math.min(1, (x - a) / (b - a))); return k * k * (3 - 2 * k); };
  const mix = (a, b, k) => a.map((v, i) => v + (b[i] - v) * k), rgb = a => `rgb(${a.map(Math.round)})`, L = (a, b, k) => a + (b - a) * k;
  const yeni = (w, h) => { const k = document.createElement('canvas'); k.width = w; k.height = h; return [k, k.getContext('2d')]; };
  // faz: gök üst/orta/ufuk, uzak/orta/yakın şehir, duvar, yıldız, pencere ışığı, fener, hilal, güneş yüksekliği (0 yok)
  const F = {
    aksam: { g: [[26, 30, 74], [104, 72, 122], [232, 140, 112]], k: [[92, 68, 112], [60, 48, 90], [36, 32, 66]], d: [27, 24, 48], y: .25, p: .35, f: .45, h: 1, gn: 0 },
    gece: { g: [[8, 13, 38], [18, 30, 70], [44, 58, 104]], k: [[34, 44, 84], [23, 31, 64], [14, 20, 45]], d: [12, 15, 32], y: 1, p: .3, f: .5, h: 0, gn: 0 },
    sahur: { g: [[7, 12, 36], [16, 32, 72], [40, 70, 112]], k: [[32, 50, 88], [21, 33, 66], [13, 20, 45]], d: [12, 15, 32], y: 1, p: .85, f: .35, h: 0, gn: 0 },
    seher: { g: [[44, 72, 124], [128, 140, 176], [240, 190, 166]], k: [[124, 122, 158], [82, 84, 126], [50, 54, 92]], d: [36, 38, 66], y: .15, p: .3, f: .08, h: 0, gn: 0 },
    gunduz: { g: [[112, 150, 178], [176, 188, 186], [226, 208, 178]], k: [[176, 166, 156], [142, 126, 122], [98, 84, 92]], d: [62, 50, 60], y: 0, p: 0, f: 0, h: 0, gn: .9 },
    ikindi: { g: [[110, 126, 160], [204, 172, 150], [246, 200, 134]], k: [[190, 148, 126], [146, 104, 104], [94, 66, 84]], d: [56, 40, 56], y: 0, p: 0, f: .05, h: 0, gn: .45 },
    iftar: { g: [[58, 52, 108], [190, 94, 112], [255, 166, 92]], k: [[156, 82, 104], [100, 56, 88], [58, 38, 70]], d: [38, 26, 48], y: .1, p: .45, f: .55, h: 0, gn: .08 },
    fener: { g: [[14, 16, 48], [46, 38, 88], [112, 72, 108]], k: [[66, 50, 92], [44, 36, 74], [26, 24, 52]], d: [22, 19, 38], y: .8, p: .75, f: 1, h: .9, gn: 0 },
    son: { g: [[7, 10, 30], [17, 24, 58], [38, 44, 84]], k: [[30, 36, 70], [20, 25, 53], [12, 16, 37]], d: [11, 12, 26], y: 1, p: .16, f: .55, h: .6, gn: 0 }
  };
  const FZ = cfg.fazlar || [[0, 'aksam']];
  const har = (a, b, k) => { const o = {}; for (const q in a) o[q] = typeof a[q] === 'number' ? L(a[q], b[q], k) : Array.isArray(a[q][0]) ? a[q].map((v, i) => mix(v, b[q][i], k)) : mix(a[q], b[q], k); return o; };
  const faz = t => { let o = F[FZ[0][1]]; for (let i = 1; i < FZ.length; i++) if (t > FZ[i][0] - 14) o = har(o, F[FZ[i][1]], ss(FZ[i][0] - 14, FZ[i][0] + 26, t)); return o; };

  // guaş dokusu: geniş, belirsiz fırça izleri + kâğıt greni
  const [DOKU, dk] = yeni(W, H);
  for (let i = 0; i < 1500; i++) { const x = R() * W, y = R() * H, w = 60 + R() * 200; dk.strokeStyle = `rgba(${R() < .5 ? '255,240,220' : '10,5,30'},${.008 + R() * .02})`; dk.lineWidth = 3 + R() * 10; dk.lineCap = 'round'; dk.beginPath(); dk.moveTo(x, y); dk.quadraticCurveTo(x + w / 2, y + (R() - .5) * 14, x + w, y + (R() - .5) * 12); dk.stroke(); }
  for (let i = 0; i < 26000; i++) { dk.fillStyle = `rgba(${R() < .5 ? '255,255,255' : '0,0,0'},${R() * .05})`; dk.fillRect(R() * W, R() * H, 1 + R(), 1); }
  const YIL = Array.from({ length: 300 }, () => [R() * W, R() ** 1.4 * 400, .5 + R() * 1.1, R() * 6.28, .3 + R() * .7]);
  const BUL = Array.from({ length: 9 }, () => ({ x: R() * 1700, y: 90 + R() * 250, w: 130 + R() * 240, h: 5 + R() * 11, v: .5 + R() * .9 }));

  // şehir katmanları: Path2D + pencereler
  const kat = (taban, en0, en1, h0, h1, kubbeP, minare) => {
    const p = new Path2D(), pen = []; let x = -30;
    while (x < W + 40) {
      const w = en0 + R() * (en1 - en0), h = h0 + R() * (h1 - h0), y = taban - h; p.rect(x, y, w + 1, H - y);
      const z = R();
      if (z < kubbeP) { const r = w * .36, m = x + w / 2; p.rect(m - r, y - 7, r * 2, 8); p.moveTo(m - r, y - 6); p.bezierCurveTo(m - r * 1.08, y - r * .9, m - r * .3, y - r * 1.15, m, y - r * 1.5); p.bezierCurveTo(m + r * .3, y - r * 1.15, m + r * 1.08, y - r * .9, m + r, y - 6); p.rect(m - 1, y - r * 1.5 - 11, 2, 13); }
      else if (z < kubbeP + .28) p.rect(x + w * .15, y - 13, w * .36, 14);
      else if (z < kubbeP + .5) for (let k = 0; k < 4; k++) p.rect(x + w * (.06 + k * .25), y - 6, w * .12, 7);
      const n = Math.max(1, Math.floor(w / Math.max(25, en1 / 3.4))), m2 = Math.max(1, Math.floor(h / 36));
      for (let a = 0; a < n; a++) for (let b = 0; b < m2; b++) if (R() < .5) pen.push([x + (a + .5) * w / n, y + 20 + b * 32, R(), R() * 6.28, Math.min(4.4, en1 / 24)]);
      x += w;
    }
    for (const [mx, mh, mw] of minare) { const y = taban - mh; p.rect(mx - mw / 2, y, mw, H - y); p.rect(mx - mw * .95, y + mh * .2, mw * 1.9, 7); p.rect(mx - mw * .35, y - mw * 1.6, mw * .7, mw * 1.7); p.moveTo(mx - mw * .55, y - mw * 1.5); p.lineTo(mx, y - mw * 4); p.lineTo(mx + mw * .55, y - mw * 1.5); }
    return { p, pen };
  };
  const KAT = [kat(452, 34, 74, 14, 58, .3, [[190, 150, 9], [610, 128, 8], [1080, 160, 9]]), kat(512, 52, 104, 26, 84, .24, [[392, 224, 14], [884, 206, 13]]), kat(572, 86, 160, 26, 78, .1, [])];
  // fener dizileri: iki ip, sallanan fenerler
  const IP = [{ a: [-20, 52], b: [700, 34], s: 92, n: 6 }, { a: [660, 30], b: [1300, 74], s: 84, n: 5 }];
  const FR = [[255, 176, 84], [240, 110, 84], [98, 190, 180], [255, 204, 110], [214, 122, 168]];
  const nokta = (ip, u) => [L(ip.a[0], ip.b[0], u), L(ip.a[1], ip.b[1], u) + 4 * ip.s * u * (1 - u)];
  function hale(x, y, r, col, a) { const g = c.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${col},${a})`); g.addColorStop(.4, `rgba(${col},${a * .3})`); g.addColorStop(1, `rgba(${col},0)`); c.fillStyle = g; c.fillRect(x - r, y - r, r * 2, r * 2); }
  function fener(x, y, k, col, isik, aci) { // işlemeli cam fener
    c.save(); c.translate(x, y); c.rotate(aci); c.scale(k, k); const kc = col.map(Math.round);
    if (isik > .02) { c.globalCompositeOperation = 'lighter'; hale(0, 34, 95, kc, .5 * isik); c.globalCompositeOperation = 'source-over'; }
    c.strokeStyle = '#2a1b22'; c.lineWidth = 2; c.beginPath(); c.moveTo(0, -2); c.lineTo(0, 8); c.stroke();
    c.fillStyle = '#4a3029'; c.beginPath(); c.moveTo(-11, 19); c.quadraticCurveTo(-8, 8, 0, 6); c.quadraticCurveTo(8, 8, 11, 19); c.fill();
    const g = c.createLinearGradient(0, 18, 0, 54); const ic = mix(kc.map(v => v * .32), mix(kc, [255, 244, 205], .5), isik), di = mix(kc.map(v => v * .24), kc, isik); g.addColorStop(0, rgb(di)); g.addColorStop(.55, rgb(ic)); g.addColorStop(1, rgb(di));
    c.fillStyle = g; c.beginPath(); c.moveTo(-10, 19); c.lineTo(-17, 34); c.lineTo(-9, 53); c.lineTo(9, 53); c.lineTo(17, 34); c.lineTo(10, 19); c.closePath(); c.fill();
    c.strokeStyle = '#3a2422'; c.lineWidth = 1.6; c.stroke(); c.beginPath(); c.moveTo(-17, 34); c.lineTo(17, 34); c.moveTo(-4, 19); c.lineTo(-6, 34); c.lineTo(-3, 53); c.moveTo(4, 19); c.lineTo(6, 34); c.lineTo(3, 53); c.stroke();
    c.fillStyle = '#4a3029'; c.fillRect(-10, 52, 20, 5); c.beginPath(); c.arc(0, 60, 2.6, 0, 7); c.fill(); c.restore();
  }
  function sofra(z, t) { // duvarın üstünde tepsi: hurma, su, ekmek
    const x = 1072, y = 566, isi = z.f, renk = (a) => rgb(mix(mix(a, z.d, .5), a, .25 + .75 * Math.max(isi, z.gn, .3)));
    c.fillStyle = 'rgba(0,0,0,.25)'; c.beginPath(); c.ellipse(x, y + 13, 142, 11, 0, 0, 7); c.fill();
    c.fillStyle = renk([140, 86, 48]); c.beginPath(); c.ellipse(x, y + 6, 136, 13, 0, 0, 7); c.fill(); c.fillStyle = renk([196, 134, 74]); c.beginPath(); c.ellipse(x, y + 2, 128, 10, 0, 0, 7); c.fill();
    s = 5; for (let i = 0; i < 9; i++) { c.save(); c.translate(x - 66 + (i % 5) * 16 + (i > 4 ? 8 : 0), y - 15 - (i > 4 ? 9 : 0)); c.rotate(-.5 + R()); c.fillStyle = renk([106 + R() * 30, 50, 30]); c.beginPath(); c.ellipse(0, 0, 11, 6.5, 0, 0, 7); c.fill(); c.fillStyle = 'rgba(255,215,170,.3)'; c.beginPath(); c.ellipse(-2, -2.4, 5, 1.5, 0, 0, 7); c.fill(); c.restore(); }
    c.fillStyle = renk([58, 128, 142]); c.beginPath(); c.moveTo(x - 86, y - 14); c.quadraticCurveTo(x - 72, y + 8, x - 34, y + 7); c.quadraticCurveTo(x + 6, y + 8, x + 18, y - 14); c.fill(); c.fillStyle = renk([214, 190, 140]); c.fillRect(x - 87, y - 16, 106, 3.5);
    c.fillStyle = 'rgba(200,225,240,.26)'; c.beginPath(); c.moveTo(x + 42, y - 46); c.lineTo(x + 47, y + 4); c.lineTo(x + 71, y + 4); c.lineTo(x + 76, y - 46); c.fill(); c.fillStyle = 'rgba(190,225,245,.34)'; c.beginPath(); c.moveTo(x + 44, y - 30 + Math.sin(t * .8) * .4); c.lineTo(x + 47, y + 3); c.lineTo(x + 71, y + 3); c.lineTo(x + 74, y - 30); c.fill(); c.strokeStyle = 'rgba(255,255,255,.4)'; c.lineWidth = 1.3; c.beginPath(); c.ellipse(x + 59, y - 46, 17, 3, 0, 0, 7); c.stroke();
    c.fillStyle = renk([206, 150, 88]); c.beginPath(); c.ellipse(x + 100, y - 5, 25, 9, -.1, 0, 7); c.fill(); c.fillStyle = 'rgba(255,230,180,.3)'; c.beginPath(); c.ellipse(x + 96, y - 9, 15, 3, -.1, 0, 7); c.fill();
  }
  function sar(m, en, boy) { c.font = `${boy}px ${SERIF}`; const o = []; let cur = ''; for (const w of m.split(' ')) { const d = cur ? cur + ' ' + w : w; if (c.measureText(d).width > en && cur) { o.push(cur); cur = w; } else cur = d; } if (cur) o.push(cur); return o; }

  function ciz(t) {
    if (cfg.kapak) t = cfg.thumb.t || 0;
    const z = cfg.kapak ? har(F.iftar, F.fener, .5) : faz(t); if (cfg.kapak) { z.f = 1; z.p = .9; z.h = 1; z.gn = 0; }
    let g = c.createLinearGradient(0, 0, 0, 470); g.addColorStop(0, rgb(z.g[0])); g.addColorStop(.56, rgb(z.g[1])); g.addColorStop(1, rgb(z.g[2])); c.fillStyle = g; c.fillRect(0, 0, W, H);
    if (z.y > .02) for (const [x, y, r, f, b] of YIL) { c.fillStyle = `rgba(255,246,226,${z.y * b * (.65 + .35 * Math.sin(t * .9 * b + f)) * (1 - y / 460)})`; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); }
    if (z.gn > .02) { const gy = L(430, 170, z.gn); hale(880, gy, 340, '255,226,170', .5 * Math.min(1, z.gn * 5)); c.fillStyle = `rgba(255,240,206,${.75 * Math.min(1, z.gn * 6)})`; c.beginPath(); c.arc(880, gy, 30, 0, 7); c.fill(); }
    if (z.h > .02) { const hx = cfg.kapak ? 1010 : 748, hy = cfg.kapak ? 236 : 250, r = cfg.kapak ? 62 : 36; hale(hx, hy, r * 4, '255,226,176', .3 * z.h); // hilal: iki yay arası
      c.save(); c.translate(hx, hy); c.rotate(.55); c.fillStyle = `rgba(255,241,208,${z.h})`; c.beginPath(); c.arc(0, 0, r, -1.45, 1.45); c.bezierCurveTo(r * .72, r * .62, r * .72, -r * .62, r * Math.cos(1.45), -r * Math.sin(1.45)); c.fill(); c.restore(); }
    for (const b of BUL) { const x = ((b.x + t * b.v) % 1750) - 260; const col = mix(z.g[2], [255, 240, 230], .15).map(Math.round); c.fillStyle = `rgba(${col},.13)`; for (let k = 0; k < 4; k++) { c.beginPath(); c.ellipse(x + k * b.w * .2, b.y + (k % 2) * 6, b.w * .5, b.h * (1 - k * .12), 0, 0, 7); c.fill(); } }
    KAT.forEach((K, i) => {
      g = c.createLinearGradient(0, 330 + i * 40, 0, 600); g.addColorStop(0, rgb(z.k[i])); g.addColorStop(1, rgb(mix(z.k[i], z.g[2], .32 - i * .1))); c.fillStyle = g; c.fill(K.p);
      for (const [x, y, e, f, b] of K.pen) { const a = ss(e - .08, e + .08, z.p) * (.85 + .15 * Math.sin(t * .7 + f)); if (y > 590) continue; const w = 2.1 * b, h = 3.4 * b;
        c.fillStyle = rgb(mix(z.k[i], [8, 6, 24], .3)); c.beginPath(); c.arc(x, y, w, Math.PI, 0); c.rect(x - w, y, w * 2, h); c.fill();
        if (a > .02) { c.fillStyle = `rgba(255,198,112,${a * .92})`; c.fill(); if (i === 2) hale(x, y + 2, 24, '255,180,90', .24 * a); } }
      g = c.createLinearGradient(0, 400 + i * 50, 0, 560 + i * 20); const p = z.g[2].map(Math.round); g.addColorStop(0, `rgba(${p},0)`); g.addColorStop(1, `rgba(${p},${.2 - i * .06})`); c.fillStyle = g; c.fillRect(0, 400, W, 220);
    });
    // uzak kuşlar (gündüz ve gün batımı)
    const ku = Math.max(z.gn, 0) > .05 ? Math.min(1, z.gn * 4) : 0; if (ku && !cfg.kapak) for (let i = 0; i < 6; i++) { const x = ((t * 7 + i * 34 + (i % 2) * 20) % 1500) - 100, y = 205 + (i % 3) * 16 + Math.sin(t * .3 + i) * 6, k = Math.sin(t * 5 + i * 1.7) * 4; c.strokeStyle = `rgba(50,36,60,${.5 * ku})`; c.lineWidth = 1.7; c.beginPath(); c.moveTo(x - 8, y - k); c.quadraticCurveTo(x - 3, y - 3, x, y); c.quadraticCurveTo(x + 3, y - 3, x + 8, y - k); c.stroke(); }
    // ipler + fenerler
    IP.forEach((ip, i) => { c.strokeStyle = 'rgba(24,14,28,.8)'; c.lineWidth = 1.8; c.beginPath(); for (let k = 0; k <= 30; k++) { const [x, y] = nokta(ip, k / 30); k ? c.lineTo(x, y) : c.moveTo(x, y); } c.stroke();
      for (let k = 0; k < ip.n; k++) { const u = (k + .6) / (ip.n + .2), [x, y] = nokta(ip, u), j = i * 6 + k, yan = ss(j / 14, j / 14 + .3, z.f * 1.35); fener(x, y, .74 + (j * 7 % 5) * .07, FR[j % 5], yan * (.88 + .12 * Math.sin(t * 1.7 + j * 2.1)), Math.sin(t * .55 + j * .9) * .06); } });
    // alçak duvar (metin alanı)
    g = c.createLinearGradient(0, 572, 0, H); g.addColorStop(0, rgb(mix(z.d, z.g[2], .16))); g.addColorStop(.12, rgb(z.d)); g.addColorStop(1, rgb(z.d.map(v => v * .72))); c.fillStyle = g; c.fillRect(0, 574, W, H - 574); c.fillStyle = rgb(mix(z.d, z.g[2], .38)); c.fillRect(0, 570, W, 6);
    if (z.f > .02) hale(1225, 560, 260, '255,170,84', .34 * z.f * (.93 + .07 * Math.sin(t * 2.3)));
    sofra(z, t); fener(1236, 473, 1.55, FR[0], z.f < .04 ? 0 : Math.min(1, .35 + z.f) * (.93 + .07 * Math.sin(t * 2.3)), 0);
    c.drawImage(DOKU, 0, 0);
    if (z.gn > .02) { c.fillStyle = `rgba(24,14,44,${.26 * Math.min(1, z.gn * 2)})`; c.fillRect(0, 0, W, H); } // gündüz de uykuya uygun loş
    if (cfg.kapak) { c.textAlign = 'left'; c.lineJoin = 'round'; for (const l of cfg.thumb.yazi) { c.font = `${l.k ? 'italic ' : ''}${l.w || 800} ${l.b}px ${SERIF}`; const sg = Math.min(1, (l.en || 880) / c.measureText(l.m).width); c.font = `${l.k ? 'italic ' : ''}${l.w || 800} ${l.b * sg}px ${SERIF}`; c.shadowColor = 'rgba(12,6,28,.85)'; c.shadowBlur = 22; c.fillStyle = l.renk || '#fff0cf'; c.fillText(l.m, l.x || 64, l.y); c.fillText(l.m, l.x || 64, l.y); c.shadowBlur = 0; } return; }
    const al = ALT.find(a => t >= a[0] - .3 && t < a[1] + .6);
    if (al) { c.globalAlpha = Math.max(0, Math.min(1, (t - al[0] + .3) / .8, (al[1] + .6 - t) / .8)); let boy = 27, o = sar(al[3], 830, boy); while (o.length > 3 && boy > 21) o = sar(al[3], 830, --boy); c.textAlign = 'left'; c.fillStyle = '#f8ecd6'; const y0 = 656 - (o.length - 1) * boy * .66; c.font = `${boy}px ${SERIF}`; o.forEach((l, i) => c.fillText(l, 62, y0 + i * boy * 1.32)); c.globalAlpha = 1; }
    if (t < 4) { c.fillStyle = `rgba(0,0,0,${.75 * (1 - t / 4)})`; c.fillRect(0, 0, W, H); }
    if (S - t < 6) { c.fillStyle = `rgba(0,0,0,${1 - (S - t) / 6})`; c.fillRect(0, 0, W, H); }
  }
  return { canvas: cv, ciz };
}
