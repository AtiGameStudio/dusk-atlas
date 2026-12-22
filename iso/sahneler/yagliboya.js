// Yağlı boya tablolar: önce kaba kompozisyon, sonra binlerce yönlü fırça darbesiyle "boyanır". Ken Burns kamera, yumuşak geçiş.
// Tablolar: sofra, kapi, selvi, ocak. cfg.tablolar {etiket parçası: tablo}; eşleşmeyen bölümde sırayla döner. İnsan yok.
export async function kur(cfg) {
  const W = 1280, H = 720, cv = document.createElement('canvas'); cv.width = W; cv.height = H;
  const c = cv.getContext('2d'), S = cfg.sure, ALT = (cfg.tilavet && cfg.tilavet.altyazi) || [];
  let s = 41; const R = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const SERIF = '"Noto Serif", Georgia, serif';
  const ss = (a, b, x) => { const k = Math.max(0, Math.min(1, (x - a) / (b - a))); return k * k * (3 - 2 * k); };
  const yeni = (w, h) => { const k = document.createElement('canvas'); k.width = w; k.height = h; return [k, k.getContext('2d', { willReadFrequently: true })]; };
  const BW = 640, BH = 360, TW = 1440, TH = 810; // taban kompozisyon, boyanmış tablo (kamera payı)

  function taban(ad) {
    const [k, g] = yeni(BW, BH); const lin = (y0, y1, a, b) => { const q = g.createLinearGradient(0, y0, 0, y1); q.addColorStop(0, a); q.addColorStop(1, b); return q; };
    if (ad === 'sofra') {
      g.fillStyle = lin(0, 360, '#5a3a24', '#2a1a10'); g.fillRect(0, 0, BW, BH);
      g.fillStyle = '#7a5a3a'; g.fillRect(360, 40, 200, 170); g.fillStyle = lin(50, 200, '#f0a860', '#9a5a40'); g.fillRect(372, 52, 176, 146); // pencere, akşam
      g.fillStyle = '#5a3a24'; g.fillRect(455, 52, 8, 146); g.fillRect(372, 120, 176, 7);
      g.fillStyle = '#3a6a8a'; g.fillRect(372, 52, 30, 146); g.fillStyle = '#b84a3a'; g.fillRect(520, 52, 28, 146); // perdeler
      g.fillStyle = '#8a3a2a'; g.fillRect(0, 250, BW, 110); // kilim
      for (let x = 0; x < BW; x += 40) { g.fillStyle = (x / 40) % 2 ? '#c8a050' : '#2a4a6a'; g.beginPath(); g.moveTo(x, 300); g.lineTo(x + 20, 280); g.lineTo(x + 40, 300); g.lineTo(x + 20, 320); g.fill(); }
      g.fillStyle = 'rgba(20,10,5,.5)'; g.beginPath(); g.ellipse(250, 300, 200, 40, 0, 0, 7); g.fill();
      g.fillStyle = '#c0a070'; g.beginPath(); g.ellipse(240, 280, 190, 50, 0, 0, 7); g.fill(); g.fillStyle = '#b08a50'; g.beginPath(); g.ellipse(240, 275, 190, 45, 0, 0, 7); g.fill(); g.strokeStyle = '#e0c080'; g.lineWidth = 3; g.stroke(); // sini
      g.fillStyle = '#e8e0d0'; g.beginPath(); g.ellipse(170, 238, 36, 30, 0, 0, 7); g.fill(); g.beginPath(); g.ellipse(170, 196, 24, 18, 0, 0, 7); g.fill(); g.fillStyle = '#d0c8b8'; g.fillRect(162, 172, 16, 8); g.fillStyle = '#c84a3a'; g.beginPath(); g.ellipse(170, 240, 26, 8, 0, 0, 7); g.fill(); g.strokeStyle = '#d8d0c0'; g.lineWidth = 5; g.beginPath(); g.moveTo(205, 230); g.quadraticCurveTo(225, 215, 222, 200); g.stroke(); // çift demlik
      for (const x of [260, 310]) { g.fillStyle = 'rgba(180,60,20,.95)'; g.beginPath(); g.moveTo(x - 13, 222); g.quadraticCurveTo(x - 6, 240, x - 12, 262); g.lineTo(x + 12, 262); g.quadraticCurveTo(x + 6, 240, x + 13, 222); g.fill(); g.fillStyle = 'rgba(255,230,200,.5)'; g.fillRect(x - 10, 224, 4, 30); g.fillStyle = '#e8e0c8'; g.beginPath(); g.ellipse(x, 266, 20, 6, 0, 0, 7); g.fill(); }
      g.strokeStyle = '#2a2020'; g.lineWidth = 3; g.beginPath(); g.ellipse(360, 280, 14, 10, 0, 0, 7); g.moveTo(402, 280); g.ellipse(388, 280, 14, 10, 0, 0, 7); g.moveTo(374, 278); g.lineTo(374, 278); g.stroke(); // gözlük
      g.fillStyle = '#4a2a5a'; for (let i = 0; i < 20; i++) { g.beginPath(); g.arc(120 + Math.cos(i / 3.2) * 22, 285 + Math.sin(i / 3.2) * 8, 3, 0, 7); g.fill(); } // tesbih
      g.fillStyle = '#6a2a2a'; g.fillRect(40, 140, 90, 110); g.fillStyle = '#c8a050'; g.fillRect(50, 150, 70, 90); g.fillStyle = '#6a2a2a'; g.beginPath(); g.moveTo(60, 230); g.lineTo(60, 175); g.arc(85, 175, 25, Math.PI, 0); g.lineTo(110, 230); g.fill(); // duvarda seccade
    } else if (ad === 'kapi') {
      g.fillStyle = lin(0, 200, '#e8a070', '#f6d0a0'); g.fillRect(0, 0, BW, BH);
      g.fillStyle = '#e8dcc0'; g.fillRect(120, 40, 400, 280); g.fillStyle = '#d8c8a8'; g.fillRect(120, 40, 400, 20);
      g.fillStyle = '#2a5a8a'; g.fillRect(260, 110, 120, 200); g.fillStyle = '#1e4a78'; g.fillRect(270, 120, 48, 85); g.fillRect(322, 120, 48, 85); g.fillRect(270, 212, 48, 90); g.fillRect(322, 212, 48, 90);
      g.fillStyle = '#c8a040'; g.beginPath(); g.arc(360, 210, 5, 0, 7); g.fill();
      g.fillStyle = '#9a8a70'; g.fillRect(230, 308, 180, 20); g.fillStyle = '#8a7a60'; g.fillRect(0, 326, BW, 40);
      for (const [x, a] of [[285, -.15], [335, .1]]) { g.fillStyle = 'rgba(20,10,5,.4)'; g.beginPath(); g.ellipse(x + 4, 326, 26, 9, a, 0, 7); g.fill(); g.fillStyle = '#3a2a20'; g.beginPath(); g.ellipse(x, 320, 24, 9, a, 0, 7); g.fill(); g.fillStyle = '#8a3a2a'; g.beginPath(); g.ellipse(x - 6, 317, 13, 7, a, 0, 7); g.fill(); } // bir çift eski terlik
      g.fillStyle = '#4a6a2a'; for (let i = 0; i < 60; i++) { g.beginPath(); g.ellipse(120 + R() * 400, 30 + R() * 60, 14, 9, R() * 3, 0, 7); g.fill(); } // asma
      g.strokeStyle = '#5a3a20'; g.lineWidth = 4; g.beginPath(); g.moveTo(130, 330); g.quadraticCurveTo(110, 200, 160, 60); g.stroke();
      g.fillStyle = '#6a3a7a'; for (let i = 0; i < 18; i++) { g.beginPath(); g.arc(470 + (i % 3) * 7, 90 + Math.floor(i / 3) * 7, 4, 0, 7); g.fill(); } // üzüm
      g.fillStyle = '#c86a3a'; g.fillRect(150, 250, 40, 60); g.fillStyle = '#5a8a3a'; g.beginPath(); g.arc(170, 245, 22, 0, 7); g.fill(); g.fillStyle = '#e04a5a'; for (let i = 0; i < 6; i++) { g.beginPath(); g.arc(156 + i * 6, 238 + (i % 2) * 8, 4, 0, 7); g.fill(); } // sardunya
    } else if (ad === 'selvi') {
      g.fillStyle = lin(0, 260, '#3a4a7a', '#f0b070'); g.fillRect(0, 0, BW, BH);
      g.fillStyle = '#ffd890'; g.beginPath(); g.arc(470, 225, 30, 0, 7); g.fill();
      g.fillStyle = '#5a5a4a'; g.beginPath(); g.moveTo(0, 360); for (let x = 0; x <= BW; x += 20) g.lineTo(x, 250 + Math.sin(x / 90) * 10); g.lineTo(BW, 360); g.fill();
      g.fillStyle = '#4a5a3a'; g.fillRect(0, 280, BW, 80);
      for (const [x, h] of [[90, 200], [150, 240], [560, 220], [610, 180], [380, 150]]) { g.fillStyle = '#1e2a1e'; g.beginPath(); g.moveTo(x - 18, 290); g.quadraticCurveTo(x - 20, 290 - h * .6, x, 290 - h); g.quadraticCurveTo(x + 20, 290 - h * .6, x + 18, 290); g.fill(); }
      for (const [x, y] of [[230, 300], [290, 310], [350, 300], [420, 315], [480, 300]]) { g.fillStyle = '#d8d0c0'; g.fillRect(x - 6, y - 34, 12, 34); g.beginPath(); g.ellipse(x, y - 36, 9, 7, 0, 0, 7); g.fill(); g.fillStyle = '#8a8070'; g.fillRect(x - 6, y - 4, 12, 4); }
      g.fillStyle = '#6a8a3a'; for (let i = 0; i < 80; i++) { g.fillRect(R() * BW, 290 + R() * 70, 2, 6); }
    } else if (ad === 'ocak') {
      g.fillStyle = lin(0, 360, '#4a3a30', '#1e1612'); g.fillRect(0, 0, BW, BH);
      g.fillStyle = '#2a2a2e'; g.fillRect(250, 150, 110, 150); g.fillStyle = '#3a3a40'; g.fillRect(244, 140, 122, 16); g.fillRect(292, 20, 26, 122); // soba + boru
      g.fillStyle = '#ff9a3a'; g.fillRect(275, 220, 60, 34); g.fillStyle = '#ffd070'; g.fillRect(285, 228, 40, 18);
      g.fillStyle = '#c8c8c8'; g.beginPath(); g.ellipse(305, 128, 30, 20, 0, 0, 7); g.fill(); g.fillStyle = '#a8a8a8'; g.fillRect(290, 100, 30, 12); // çaydanlık
      g.fillStyle = '#8a6a3a'; g.beginPath(); g.ellipse(470, 300, 50, 22, 0, 0, 7); g.fill(); g.fillStyle = '#c83a4a'; g.beginPath(); g.arc(455, 288, 16, 0, 7); g.fill(); g.fillStyle = '#3a6ac8'; g.beginPath(); g.arc(482, 290, 14, 0, 7); g.fill(); // örgü sepeti
      g.strokeStyle = '#d8c8a0'; g.lineWidth = 2; g.beginPath(); g.moveTo(470, 280); g.lineTo(500, 240); g.moveTo(476, 282); g.lineTo(512, 248); g.stroke();
      g.fillStyle = '#5a3a24'; g.fillRect(60, 150, 110, 80); g.fillStyle = '#c8b080'; g.fillRect(70, 160, 90, 60); g.fillStyle = '#3a2a1a'; g.fillRect(72, 162, 40, 56); g.fillRect(116, 162, 42, 56); // çerçeveli eski foto (yüzsüz)
      g.fillStyle = '#6a4a30'; g.fillRect(420, 120, 90, 50); g.fillStyle = '#c8a070'; g.beginPath(); g.arc(445, 145, 15, 0, 7); g.fill(); g.fillStyle = '#2a1a10'; g.fillRect(470, 132, 30, 26); // eski radyo
      g.fillStyle = '#7a2a2a'; g.fillRect(0, 300, BW, 60);
    }
    // ışık/gölge: çarpma + ekleme katmanları
    g.save(); g.globalCompositeOperation = 'multiply';
    const L = { sofra: [460, 120], kapi: [560, 40], selvi: [470, 225], ocak: [305, 235] }[ad];
    let q = g.createRadialGradient(L[0], L[1], 30, L[0], L[1], 520); q.addColorStop(0, '#ffffff'); q.addColorStop(.5, '#b8a090'); q.addColorStop(1, '#4a3a40'); g.fillStyle = q; g.fillRect(0, 0, BW, BH);
    if (ad === 'kapi') { g.fillStyle = 'rgba(70,60,100,.55)'; g.beginPath(); g.moveTo(120, 40); g.lineTo(330, 40); g.lineTo(200, 330); g.lineTo(120, 330); g.fill(); }
    g.globalCompositeOperation = 'screen';
    if (ad === 'sofra') { g.filter = 'blur(10px)'; g.fillStyle = 'rgba(255,190,120,.32)'; g.beginPath(); g.moveTo(380, 196); g.lineTo(545, 196); g.lineTo(420, 345); g.lineTo(90, 345); g.fill(); g.filter = 'none'; }
    if (ad === 'ocak') { q = g.createRadialGradient(305, 240, 5, 305, 240, 260); q.addColorStop(0, 'rgba(255,150,60,.55)'); q.addColorStop(1, 'rgba(255,150,60,0)'); g.fillStyle = q; g.fillRect(0, 0, BW, BH); }
    g.restore();
    return g;
  }
  function boya(ad) { // taban -> fırça darbeleri
    const g0 = taban(ad), D = g0.getImageData(0, 0, BW, BH).data, [k, g] = yeni(TW, TH);
    const renk = (x, y) => { x = Math.max(0, Math.min(BW - 1, x | 0)); y = Math.max(0, Math.min(BH - 1, y | 0)); const i = (y * BW + x) * 4; return [D[i], D[i + 1], D[i + 2]]; };
    g.drawImage(g0.canvas, 0, 0, TW, TH); g.lineCap = 'round';
    for (const [n, L, w] of [[26000, 22, 7], [30000, 12, 4], [16000, 6, 2.2]]) for (let i = 0; i < n; i++) {
      const x = R() * BW, y = R() * BH, [r, gg, b] = renk(x, y), [r2, g2, b2] = renk(x + 2, y), [r3, g3, b3] = renk(x, y + 2);
      const gx = (r2 + g2 + b2) - (r + gg + b), gy = (r3 + g3 + b3) - (r + gg + b), a = Math.atan2(gy, gx) + Math.PI / 2 + (R() - .5) * .5;
      const j = (R() - .5) * 26, l = L * (.6 + R() * .8) * (Math.abs(gx) + Math.abs(gy) > 30 ? .5 : 1);
      g.strokeStyle = `rgba(${r + j | 0},${gg + j | 0},${b + j | 0},.85)`; g.lineWidth = w * (.7 + R() * .6);
      const X = x / BW * TW, Y = y / BH * TH; g.beginPath(); g.moveTo(X - Math.cos(a) * l / 2, Y - Math.sin(a) * l / 2); g.quadraticCurveTo(X + (R() - .5) * 3, Y + (R() - .5) * 3, X + Math.cos(a) * l / 2, Y + Math.sin(a) * l / 2); g.stroke();
    }
    for (let y = 0; y < TH; y += 3) { g.fillStyle = `rgba(0,0,0,${.03 + (y % 6 ? 0 : .02)})`; g.fillRect(0, y, TW, 1); } // tuval dokusu
    for (let x = 0; x < TW; x += 3) { g.fillStyle = 'rgba(255,255,255,.02)'; g.fillRect(x, 0, 1, TH); }
    return k;
  }
  const TAB = {}; const tab = ad => TAB[ad] || (TAB[ad] = boya(ad));
  const SIRA = cfg.sira || ['sofra', 'kapi', 'ocak', 'selvi'];
  const ESLE = cfg.tablolar || {};
  // bölümler: etiket değişimleri -> tablo
  const BOL = []; let dongu = 0;
  for (const a of ALT) { const ad = Object.keys(ESLE).find(k => a[2].includes(k)); const tb = ad ? ESLE[ad] : null;
    if (!BOL.length || BOL[BOL.length - 1].e !== a[2]) BOL.push({ e: a[2], t0: a[0], tb }); }
  // ardışık aynı tablo birleşir; eşleşmeyenler sırayla, en az 150 sn
  const PL = []; for (const b of BOL) { const tb = b.tb || (PL.length && b.t0 - PL[PL.length - 1].t0 < 150 ? PL[PL.length - 1].tb : SIRA[(dongu++) % SIRA.length]); if (!PL.length || PL[PL.length - 1].tb !== tb) PL.push({ t0: b.t0, tb }); }
  if (!PL.length) PL.push({ t0: 0, tb: SIRA[0] }); PL[0].t0 = 0; PL.forEach((p, i) => p.t1 = PL[i + 1] ? PL[i + 1].t0 : S);

  function goster(tb, t, t0, t1, a) {
    const p = (t - t0) / Math.max(1, t1 - t0), z = 1 + .12 * p, cx = TW / 2 + Math.sin(t0 + 1) * 70 * (p - .5), cy = TH / 2 + Math.cos(t0 + 1) * 40 * (p - .5);
    const vw = TW / 1.125 / z, vh = TH / 1.125 / z; c.globalAlpha = a;
    c.drawImage(tab(tb), cx - vw / 2, cy - vh / 2, vw, vh, 0, 0, W, H);
    c.globalAlpha = 1;
    if (tb === 'sofra' || tb === 'ocak') { for (let i = 0; i < 7; i++) { const q = (t * .06 + i / 7) % 1; c.fillStyle = `rgba(240,235,225,${.08 * Math.sin(q * Math.PI) * a})`; c.beginPath(); c.arc((tb === 'sofra' ? 345 : 690) + Math.sin(q * 5 + t * .3 + i) * 14, (tb === 'sofra' ? 330 : 230) - q * 180, 10 + q * 26, 0, 7); c.fill(); } }
  }

  function ciz(t) {
    c.fillStyle = '#100c08'; c.fillRect(0, 0, W, H);
    if (cfg.kapak) {
      goster(cfg.thumb.tablo || 'kapi', 0, 0, 100, 1);
      c.textAlign = 'left'; c.lineJoin = 'round';
      for (const l of cfg.thumb.yazi) { c.font = `${l.k ? 'italic ' : ''}${l.w || 800} ${l.b}px ${SERIF}`; c.strokeStyle = 'rgba(30,18,10,.92)'; c.lineWidth = l.b * .18; c.strokeText(l.m, l.x || 60, l.y); c.fillStyle = l.renk || '#fff3dc'; c.fillText(l.m, l.x || 60, l.y); }
      return;
    }
    const i = Math.max(0, PL.findIndex(p => t >= p.t0 && t < p.t1)), P = PL[i];
    goster(P.tb, t, P.t0, P.t1, 1);
    if (i > 0 && t - P.t0 < 5) goster(PL[i - 1].tb, t, PL[i - 1].t0, PL[i - 1].t1, 1 - ss(0, 5, t - P.t0));
    const g = c.createRadialGradient(W / 2, H / 2, 380, W / 2, H / 2, 820); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(10,6,2,.55)'); c.fillStyle = g; c.fillRect(0, 0, W, H);
    const a = ALT.filter(x => x[0] <= t + .3).pop(); // bölüm adı (değişince, küçük)
    if (a) { const ilk = ALT.find(x => x[2] === a[2]); const k = t - ilk[0], al = Math.min(1, k / 2) * Math.min(1, Math.max(0, (9 - k) / 2)); if (al > 0 && !a[2].includes('·')) { c.globalAlpha = al; c.font = `italic 34px ${SERIF}`; c.textAlign = 'center'; c.fillStyle = '#fff3dc'; c.shadowColor = 'rgba(0,0,0,.8)'; c.shadowBlur = 12; c.fillText(a[2], W / 2, H - 60); c.shadowBlur = 0; c.globalAlpha = 1; } }
    if (t < 3) { c.fillStyle = `rgba(0,0,0,${1 - t / 3})`; c.fillRect(0, 0, W, H); }
    if (S - t < 4) { c.fillStyle = `rgba(0,0,0,${1 - (S - t) / 4})`; c.fillRect(0, 0, W, H); }
  }
  return { canvas: cv, ciz };
}
