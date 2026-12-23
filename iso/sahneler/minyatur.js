// Osmanlı minyatürü üslubunda siyer anlatımı. İnsan figürü YOK: mekân, nesne, hayvan, ışık.
// cfg.tilavet.altyazi etiketleri sahneyi seçer; cfg.levhalar {etiket: {tur, baslik}}. 1280x720, yumuşak büyütme.
export async function kur(cfg) {
  const W = 1280, H = 720, cv = document.createElement('canvas'); cv.width = W; cv.height = H;
  const c = cv.getContext('2d'), S = cfg.sure, ALT = (cfg.tilavet && cfg.tilavet.altyazi) || [];
  let s = 5; const R = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const SERIF = '"Noto Serif", Georgia, serif';
  const K = { lac: '#1d347a', lac2: '#2a4a9a', alt: '#d6a743', alt2: '#f0cf78', kir: '#b8392a', yes: '#5b7f3c', yes2: '#3f6230', pem: '#e2b3a0', pem2: '#c98f86', kre: '#f2e4c2', tur: '#3a9c98', kah: '#7a4a2a', mor: '#8a6aa0', bey: '#f6efe0', kum: '#e7c98a' };
  const yeni = (w, h) => { const k = document.createElement('canvas'); k.width = w; k.height = h; return [k, k.getContext('2d')]; };
  const IW = 1160, IH = 600, IX = 60, IY = 60, PW = 1700;

  // ---- çizim parçaları ----
  function gok(g, ust, alt_) { const gr = g.createLinearGradient(0, 0, 0, IH); gr.addColorStop(0, ust); gr.addColorStop(1, alt_); g.fillStyle = gr; g.fillRect(0, 0, PW, IH); }
  function bulut(g, x, y, k, renk) { g.strokeStyle = renk; g.lineWidth = 3; g.fillStyle = 'rgba(255,255,255,.18)'; g.beginPath(); for (let i = 0; i < 4; i++) g.arc(x + i * 18 * k, y + Math.sin(i) * 4 * k, 14 * k, Math.PI, 0); g.fill(); g.stroke(); g.beginPath(); g.arc(x + 70 * k, y - 4 * k, 9 * k, 0, Math.PI * 1.5); g.stroke(); }
  function kaya(g, x, y, sk) { // süngerimsi pembe-mor minyatür kayaları
    for (let i = 0; i < 9; i++) { const r = (22 + R() * 26) * sk, xx = x + (R() - .5) * 120 * sk, yy = y - i * 12 * sk - R() * 20 * sk;
      g.fillStyle = [K.pem, K.pem2, K.mor, '#d7a2b6'][i % 4]; g.beginPath(); g.moveTo(xx - r, yy + r * .6);
      for (let a = 0; a <= 8; a++) { const q = Math.PI + a / 8 * Math.PI; g.lineTo(xx + Math.cos(q) * r * (1 + (a % 2) * .15), yy + Math.sin(q) * r * .9); } g.closePath(); g.fill();
      g.strokeStyle = 'rgba(80,40,60,.35)'; g.lineWidth = 1.5; g.stroke(); }
  }
  function zemin(g, y, renk, cicek) { g.fillStyle = renk; g.fillRect(0, y, PW, IH - y); if (cicek) for (let i = 0; i < 260; i++) { const x = R() * PW, yy = y + 10 + R() * (IH - y - 14); g.fillStyle = [K.kir, K.bey, K.alt2, '#e07a9a'][i % 4]; for (let k = 0; k < 5; k++) { g.beginPath(); g.arc(x + Math.cos(k * 1.26) * 3, yy + Math.sin(k * 1.26) * 3, 1.8, 0, 7); g.fill(); } g.strokeStyle = K.yes2; g.lineWidth = 1; g.beginPath(); g.moveTo(x, yy + 3); g.lineTo(x, yy + 10); g.stroke(); } }
  function ev(g, x, y, w, h, renk, kubbe) {
    g.fillStyle = renk; g.fillRect(x, y - h, w, h); g.strokeStyle = 'rgba(60,30,20,.55)'; g.lineWidth = 1.5; g.strokeRect(x, y - h, w, h);
    g.fillStyle = K.tur; for (let i = 0; i < w / 12; i++) g.fillRect(x + i * 12 + 2, y - h + 4, 8, 5); // çini şerit
    g.fillStyle = '#3a2418'; g.beginPath(); const dw = Math.min(26, w * .3); g.moveTo(x + w / 2 - dw / 2, y); g.lineTo(x + w / 2 - dw / 2, y - h * .45); g.arc(x + w / 2, y - h * .45, dw / 2, Math.PI, 0); g.lineTo(x + w / 2 + dw / 2, y); g.fill();
    if (w > 70) for (const xx of [x + w * .18, x + w * .82]) { g.fillStyle = '#2a1a30'; g.beginPath(); g.moveTo(xx - 6, y - h * .5); g.lineTo(xx - 6, y - h * .72); g.arc(xx, y - h * .72, 6, Math.PI, 0); g.lineTo(xx + 6, y - h * .5); g.fill(); }
    if (kubbe) { g.fillStyle = K.lac2; g.beginPath(); g.arc(x + w / 2, y - h, w * .3, Math.PI, 0); g.fill(); g.strokeStyle = K.alt; g.lineWidth = 2; g.stroke(); g.fillStyle = K.alt; g.fillRect(x + w / 2 - 1.5, y - h - w * .3 - 14, 3, 14); }
  }
  function hurma(g, x, y, h, egim) {
    g.strokeStyle = '#6a4426'; g.lineWidth = 9; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + egim, y - h * .5, x + egim * 1.3, y - h); g.stroke();
    g.strokeStyle = '#4a2e18'; g.lineWidth = 1.2; for (let i = 0; i < h / 8; i++) { const q = i * 8 / h, xx = x + egim * 1.3 * q * q + egim * .3 * q, yy = y - h * q; g.beginPath(); g.moveTo(xx - 4, yy); g.lineTo(xx + 4, yy - 3); g.stroke(); }
    return [x + egim * 1.3, y - h];
  }
  function yaprak(g, x, y, t, sal) { // hurma yaprakları (hareketli, her karede)
    for (let i = 0; i < 9; i++) { const a = -Math.PI / 2 + (i - 4) * .42 + Math.sin(t * .8 + i + x) * .04 * sal, L = 62 + (i % 3) * 10;
      g.strokeStyle = i % 2 ? K.yes : K.yes2; g.lineWidth = 3; g.beginPath(); g.moveTo(x, y);
      const ex = x + Math.cos(a) * L, ey = y + Math.sin(a) * L + L * .45; g.quadraticCurveTo(x + Math.cos(a) * L * .6, y + Math.sin(a) * L * .6 - 10, ex, ey); g.stroke();
      g.lineWidth = 1.4; for (let k = 2; k < 10; k++) { const q = k / 10, px = x + (ex - x) * q, py = y + (ey - y) * q - Math.sin(q * Math.PI) * 10; g.beginPath(); g.moveTo(px, py); g.lineTo(px + 6, py + 9); g.moveTo(px, py); g.lineTo(px - 6, py + 9); g.stroke(); } }
    g.fillStyle = '#c2702a'; for (let k = 0; k < 6; k++) { g.beginPath(); g.arc(x - 8 + k * 3, y + 10 + (k % 2) * 4, 3.2, 0, 7); g.fill(); }
  }
  function deve(g, x, y, k, t) {
    g.fillStyle = '#c99a5e'; g.strokeStyle = '#6a4426'; g.lineWidth = 1.5;
    g.beginPath(); g.ellipse(x, y - 52 * k, 42 * k, 20 * k, 0, 0, 7); g.fill(); g.stroke();
    g.beginPath(); g.ellipse(x - 4 * k, y - 70 * k, 18 * k, 14 * k, 0, Math.PI, 0); g.fill(); g.stroke(); // hörgüç
    const bas = Math.sin(t * .6) * 3 * k;
    g.beginPath(); g.moveTo(x + 32 * k, y - 60 * k); g.quadraticCurveTo(x + 62 * k, y - 70 * k, x + 58 * k, y - 100 * k + bas); g.lineWidth = 9 * k; g.strokeStyle = '#c99a5e'; g.stroke();
    g.fillStyle = '#c99a5e'; g.beginPath(); g.ellipse(x + 66 * k, y - 100 * k + bas, 13 * k, 7 * k, .2, 0, 7); g.fill();
    g.strokeStyle = '#a77c48'; g.lineWidth = 6 * k; for (const dx of [-28, -16, 18, 30]) { g.beginPath(); g.moveTo(x + dx * k, y - 40 * k); g.lineTo(x + dx * k + 2, y); g.stroke(); }
    g.fillStyle = K.kir; g.fillRect(x - 30 * k, y - 66 * k, 56 * k, 8 * k); g.fillStyle = K.alt; for (let i = 0; i < 6; i++) g.fillRect(x - 28 * k + i * 9 * k, y - 58 * k, 4 * k, 8 * k);
  }
  function cadir(g, x, y) { g.fillStyle = '#3b2a22'; g.beginPath(); g.moveTo(x - 90, y); g.lineTo(x - 70, y - 70); g.lineTo(x + 70, y - 76); g.lineTo(x + 95, y); g.fill(); g.fillStyle = K.kir; for (let i = 0; i < 5; i++) g.fillRect(x - 66 + i * 30, y - 66, 12, 3); g.fillStyle = '#120a08'; g.fillRect(x - 15, y - 48, 30, 48); }
  function tezgah(g, x, y, renk, mal) {
    g.fillStyle = '#7a4a2a'; g.fillRect(x, y - 50, 130, 50); g.fillRect(x + 4, y - 120, 5, 70); g.fillRect(x + 121, y - 120, 5, 70);
    g.fillStyle = renk; g.beginPath(); g.moveTo(x - 10, y - 110); g.lineTo(x + 140, y - 110); g.lineTo(x + 130, y - 130); g.lineTo(x, y - 130); g.fill();
    for (let i = 0; i < 7; i++) { g.fillStyle = i % 2 ? K.bey : renk; g.beginPath(); g.moveTo(x - 10 + i * 21.4, y - 110); g.lineTo(x + 11 + i * 21.4, y - 110); g.lineTo(x + .7 + i * 21.4, y - 98); g.fill(); }
    for (let i = 0; i < 4; i++) { const xx = x + 16 + i * 30; if (mal === 'kup') { g.fillStyle = '#b5652e'; g.beginPath(); g.ellipse(xx, y - 64, 11, 15, 0, 0, 7); g.fill(); g.fillRect(xx - 5, y - 82, 10, 6); }
      else if (mal === 'sepet') { g.fillStyle = '#c7963e'; g.beginPath(); g.ellipse(xx, y - 58, 13, 9, 0, 0, 7); g.fill(); g.fillStyle = ['#7a2a3a', K.alt, '#4a7a2a', '#c86a2a'][i]; g.beginPath(); g.arc(xx, y - 64, 9, Math.PI, 0); g.fill(); }
      else { g.fillStyle = [K.kir, K.tur, K.alt, K.lac2][i]; g.fillRect(xx - 12, y - 90, 24, 40); g.fillStyle = 'rgba(255,255,255,.3)'; g.fillRect(xx - 12, y - 80, 24, 3); } }
  }
  function sutun(g, x, y0, y1) { const gr = g.createLinearGradient(x - 14, 0, x + 14, 0); gr.addColorStop(0, '#5a3a20'); gr.addColorStop(.5, '#8a5e36'); gr.addColorStop(1, '#4a2e18'); g.fillStyle = gr; g.fillRect(x - 14, y0, 28, y1 - y0); g.strokeStyle = 'rgba(40,20,10,.5)'; g.lineWidth = 1; for (let yy = y0 + 8; yy < y1; yy += 14) { g.beginPath(); g.moveTo(x - 14, yy); g.lineTo(x + 14, yy - 4); g.stroke(); } }

  // ---- levhalar (önceden çizilir, PW x IH) ----
  function levha(tur) {
    const [k, g] = yeni(PW, IH); s = 31 + tur.length * 7;
    const OL = (x, y, k, f) => { g.save(); g.translate(x, y); g.scale(k, k); f(); g.restore(); };
    if (tur === 'medine' || tur === 'gece') {
      const gece = tur === 'gece';
      gok(g, gece ? '#0d1a4a' : K.alt2, gece ? K.lac : '#e2a94a');
      if (gece) for (let i = 0; i < 160; i++) { g.fillStyle = K.alt2; const x = R() * PW, y = R() * 170; g.beginPath(); for (let a = 0; a < 10; a++) { const r = a % 2 ? 1.5 : 4; g.lineTo(x + Math.cos(a * .628) * r, y + Math.sin(a * .628) * r); } g.fill(); }
      else for (let i = 0; i < 6; i++) bulut(g, 80 + i * 280, 50 + (i % 2) * 40, 1.2, 'rgba(170,110,40,.7)');
      for (const [x, k] of [[90, 1.5], [560, 1.1], [1150, 1.3], [1620, 1.6]]) OL(x, 215, k, () => kaya(g, 0, 0, 1));
      zemin(g, 205, gece ? '#2d4a2a' : K.yes, true);
      for (let i = 0; i < 16; i++) OL(40 + i * 105, 250, .7, () => ev(g, 0, 0, 120, 90 + (i * 37 % 50), [K.kre, '#e8c9a8', '#ead6b8'][i % 3], i % 5 === 2));
      g.fillStyle = gece ? '#6e5a48' : '#c9a77a'; g.strokeStyle = 'rgba(80,50,30,.5)'; g.lineWidth = 1.5; g.fillRect(0, 250, PW, 46); g.strokeRect(-2, 250, PW + 4, 46); for (let x = 0; x < PW; x += 30) { g.fillRect(x, 236, 18, 16); g.strokeRect(x, 236, 18, 16); }
      zemin(g, 470, gece ? '#26402a' : '#55763a', true);
      for (const x of [60, 470, 820, 1330, 1640]) OL(x, 470, 1.35, () => hurma(g, 0, 0, 200, (x % 2 ? 1 : -1) * 14));
      const R2 = [[130, 170, K.kre], [330, 130, '#e8c9a8'], [520, 200, K.kre, 1], [760, 150, '#ead6b8'], [960, 190, '#e2c39b'], [1180, 140, K.kre], [1380, 180, '#e8c9a8'], [1560, 120, K.kre]];
      for (const [x, w, r, kb] of R2) OL(x, 480, 1.2, () => ev(g, 0, 0, w, 130 + (x % 7) * 9, r, !!kb));
    } else if (tur === 'col') {
      gok(g, K.alt2, '#e9b864'); for (let i = 0; i < 4; i++) bulut(g, 200 + i * 380, 50 + (i % 2) * 30, 1.1, 'rgba(170,110,40,.6)');
      g.fillStyle = K.kum; g.beginPath(); g.moveTo(0, IH); for (let x = 0; x <= PW; x += 20) g.lineTo(x, 215 + Math.sin(x / 160) * 22); g.lineTo(PW, IH); g.fill();
      for (const [x, k] of [[60, 1.2], [700, .8]]) OL(x, 225, k, () => kaya(g, 0, 0, 1));
      g.fillStyle = '#d9b06a'; g.beginPath(); g.moveTo(0, IH); for (let x = 0; x <= PW; x += 20) g.lineTo(x, 330 + Math.sin(x / 120 + 2) * 20); g.lineTo(PW, IH); g.fill();
      OL(250, 400, 1.9, () => cadir(g, 0, 0)); OL(620, 330, 1.2, () => hurma(g, 0, 0, 150, 10));
      for (let i = 0; i < 70; i++) { g.fillStyle = 'rgba(160,110,50,.35)'; g.beginPath(); g.ellipse(R() * 760, 360 + R() * 240, 6 + R() * 10, 2, 0, 0, 7); g.fill(); }
      g.fillStyle = '#c9a46a'; g.fillRect(820, 300, PW - 820, IH - 300);
      for (let i = 0; i < 8; i++) OL(830 + i * 112, 330, .85, () => ev(g, 0, 0, 120, 120 + (i * 29 % 60), [K.kre, '#e8c9a8', '#ead6b8'][i % 3], i === 5));
      for (let i = 0; i < 5; i++) OL(860 + i * 170, 450, 1.05, () => tezgah(g, 0, 0, [K.tur, K.kir, K.lac2, '#8a5a9a', K.yes][i], ['kumas', 'sepet', 'kup', 'kumas', 'sepet'][i]));
      for (let i = 0; i < 4; i++) OL(900 + i * 210, 600, 1.45, () => tezgah(g, 0, 0, [K.kir, K.lac2, K.tur, K.alt][i], ['kup', 'sepet', 'kumas', 'kup'][i]));
      OL(1660, 600, 1.3, () => hurma(g, 0, 0, 260, -12));
    } else if (tur === 'kum') { // akşam çölü: yedi taş, mızrak gibi uzanan gölgeler, ufukta kızıllık
      gok(g, '#e8a060', '#f4d49a'); for (let i = 0; i < 4; i++) bulut(g, 150 + i * 420, 60 + (i % 2) * 30, 1.2, 'rgba(160,80,50,.6)');
      g.fillStyle = '#c0703a'; g.beginPath(); g.arc(1200, 200, 46, 0, 7); g.fill();
      g.fillStyle = '#d9a868'; g.beginPath(); g.moveTo(0, IH); for (let x = 0; x <= PW; x += 20) g.lineTo(x, 230 + Math.sin(x / 140) * 26); g.lineTo(PW, IH); g.fill();
      for (const [x, k] of [[80, 1.3], [1500, 1.5]]) OL(x, 240, k, () => kaya(g, 0, 0, 1));
      g.fillStyle = '#c89050'; g.beginPath(); g.moveTo(0, IH); for (let x = 0; x <= PW; x += 20) g.lineTo(x, 380 + Math.sin(x / 100 + 1) * 18); g.lineTo(PW, IH); g.fill();
      for (let i = 0; i < 7; i++) { const x = 520 + i * 130, y = 480 + (i % 2) * 30; g.fillStyle = 'rgba(90,50,30,.35)'; g.beginPath(); g.ellipse(x - 60, y + 8, 80, 9, 0, 0, 7); g.fill(); g.fillStyle = ['#8a7a6a', '#9a8a78', '#7a6a5a'][i % 3]; g.beginPath(); g.ellipse(x, y - 14, 36, 28, 0, Math.PI, 0); g.lineTo(x + 36, y); g.lineTo(x - 36, y); g.fill(); g.strokeStyle = 'rgba(60,40,30,.5)'; g.lineWidth = 1.5; g.stroke(); }
      g.fillStyle = '#f0e4c4'; g.beginPath(); g.ellipse(400, 540, 60, 20, 0, 0, 7); g.fill(); g.strokeStyle = K.alt; g.lineWidth = 2; g.stroke(); // tek ak taş: şehidin yeri
      for (let i = 0; i < 40; i++) { g.fillStyle = 'rgba(140,90,40,.4)'; g.fillRect(R() * PW, 400 + R() * 200, 8, 2); }
      OL(300, 560, 1.4, () => { const [hx, hy] = hurma(g, 0, 0, 220, 12); yaprak(g, hx, hy, 0, 0); }); OL(1400, 560, 1.2, () => { const [hx, hy] = hurma(g, 0, 0, 200, -10); yaprak(g, hx, hy, 0, 0); });
    } else if (tur === 'kabristan') { // Bakî, gece: sade taşlar, hurmalar, ay
      gok(g, '#0d1a4a', '#2a3a7a');
      for (let i = 0; i < 160; i++) { g.fillStyle = K.alt2; const x = R() * PW, y = R() * 200; g.beginPath(); for (let a = 0; a < 10; a++) { const r = a % 2 ? 1.4 : 3.6; g.lineTo(x + Math.cos(a * .628) * r, y + Math.sin(a * .628) * r); } g.fill(); }
      g.fillStyle = K.alt2; g.beginPath(); g.arc(1300, 110, 34, 0, 7); g.fill(); g.fillStyle = '#0f1d50'; g.beginPath(); g.arc(1316, 100, 32, 0, 7); g.fill();
      zemin(g, 240, '#3a4a3a', false);
      g.fillStyle = '#6a5a4a'; g.fillRect(0, 250, PW, 34); for (let x = 0; x < PW; x += 30) g.fillRect(x, 238, 18, 14);
      for (let i = 0; i < 20; i++) OL(40 + i * 85, 300, .55, () => ev(g, 0, 0, 120, 80 + (i * 29 % 40), '#3a4060', i % 6 === 3));
      for (let r = 0; r < 4; r++) for (let i = 0; i < 16; i++) { const x = 60 + i * 105 + (r % 2) * 50, y = 380 + r * 60; g.fillStyle = 'rgba(0,0,0,.25)'; g.beginPath(); g.ellipse(x + 4, y + 4, 26, 7, 0, 0, 7); g.fill(); g.fillStyle = '#8a8070'; g.beginPath(); g.ellipse(x, y, 24, 6, 0, 0, 7); g.fill(); g.fillStyle = '#b0a690'; g.fillRect(x - 3, y - 18, 6, 18); }
      for (const x of [200, 700, 1250, 1600]) OL(x, 600, 1.3, () => { const [hx, hy] = hurma(g, 0, 0, 230, x % 2 ? 12 : -12); yaprak(g, hx, hy, 0, 0); });
    } else if (tur === 'bahce') { // Ensar'ın hurma bahçesi
      gok(g, K.alt2, '#e8c070'); for (let i = 0; i < 5; i++) bulut(g, 100 + i * 340, 50 + (i % 2) * 30, 1.1, 'rgba(170,110,40,.6)');
      zemin(g, 190, K.yes, true);
      g.fillStyle = '#c9a77a'; g.fillRect(0, 200, PW, 30); for (let x = 0; x < PW; x += 30) g.fillRect(x, 190, 18, 12);
      for (let r = 0; r < 3; r++) for (let i = 0; i < 9; i++) OL(60 + i * 200 + r * 70, 330 + r * 110, .9 + r * .25, () => { const [hx, hy] = hurma(g, 0, 0, 180, (i + r) % 2 ? 14 : -14); yaprak(g, hx, hy, 0, 0); });
      g.fillStyle = K.tur; g.fillRect(1180, 560, 220, 26); g.strokeStyle = K.alt; g.lineWidth = 3; g.strokeRect(1180, 560, 220, 26); // su arkı
      g.fillStyle = '#7a4a2a'; g.fillRect(680, 470, 10, 110); // bağlama direği
    } else if (tur === 'avlu') {

      gok(g, K.lac2, '#6a8ac0'); bulut(g, 200, 60, 1, 'rgba(255,255,255,.5)'); bulut(g, 1200, 90, 1.2, 'rgba(255,255,255,.5)');
      g.fillStyle = K.kre; g.fillRect(0, 150, PW, 260); g.fillStyle = K.tur; for (let x = 0; x < PW; x += 40) g.fillRect(x + 4, 156, 30, 10);
      for (let x = 120; x < PW; x += 220) { g.fillStyle = '#3a2418'; g.beginPath(); g.moveTo(x, 410); g.lineTo(x, 270); g.arc(x + 40, 270, 40, Math.PI, 0); g.lineTo(x + 80, 410); g.fill(); g.strokeStyle = K.alt; g.lineWidth = 3; g.stroke(); }
      for (let y = 410; y < IH; y += 30) for (let x = (y / 30 % 2) * 30; x < PW; x += 60) { g.fillStyle = (x + y) % 120 ? '#e6d2a8' : '#c8a678'; g.fillRect(x, y, 60, 30); g.fillStyle = K.tur; g.beginPath(); g.arc(x + 30, y + 15, 5, 0, 7); g.fill(); }
      // nar ağacı
      g.strokeStyle = '#5a3a20'; g.lineWidth = 12; g.beginPath(); g.moveTo(820, 560); g.quadraticCurveTo(800, 400, 850, 260); g.stroke();
      for (let i = 0; i < 40; i++) { g.fillStyle = i % 5 ? (i % 2 ? K.yes : K.yes2) : K.kir; const a = R() * 6.28, r = R() * 150; g.beginPath(); g.ellipse(850 + Math.cos(a) * r * 1.3, 240 + Math.sin(a) * r * .7, i % 5 ? 22 : 9, i % 5 ? 12 : 9, a, 0, 7); g.fill(); }
      // havuz
      g.fillStyle = K.tur; g.beginPath(); g.ellipse(1300, 600, 160, 40, 0, 0, 7); g.fill(); g.strokeStyle = K.alt; g.lineWidth = 4; g.stroke();
    } else if (tur === 'mescid') {
      g.fillStyle = '#2a1a10'; g.fillRect(0, 0, PW, IH);
      g.fillStyle = '#8a6a3a'; g.fillRect(0, 0, PW, 70); for (let x = 0; x < PW; x += 18) { g.strokeStyle = '#5a4020'; g.lineWidth = 3; g.beginPath(); g.moveTo(x, 0); g.lineTo(x + 10, 70); g.stroke(); }
      g.fillStyle = '#c9a67a'; g.fillRect(0, 70, PW, 380); g.fillStyle = '#b38d60'; for (let y = 90; y < 450; y += 22) for (let x = (y / 22 % 2) * 20; x < PW; x += 40) g.fillRect(x, y, 38, 20); // kerpiç
      g.fillStyle = K.kum; g.fillRect(0, 450, PW, 150); for (let i = 0; i < 2500; i++) { g.fillStyle = ['#b89a70', '#d8c4a0', '#a08060', '#efe0c0'][i % 4]; g.beginPath(); g.ellipse(R() * PW, 452 + R() * 148, 2 + R() * 3, 1.5 + R() * 2, R() * 3, 0, 7); g.fill(); }
      for (const x of [150, 560, 1250]) { g.fillStyle = '#b8955a'; g.beginPath(); g.moveTo(x, 520); g.lineTo(x + 260, 520); g.lineTo(x + 290, 585); g.lineTo(x - 30, 585); g.fill(); g.strokeStyle = 'rgba(110,80,40,.6)'; g.lineWidth = 1.2; for (let k = 0; k < 14; k++) { g.beginPath(); g.moveTo(x + k * 19, 520); g.lineTo(x - 30 + k * 23, 585); g.stroke(); } }
      for (let x = 80; x < PW; x += 210) if (Math.abs(x - 710) > 40) sutun(g, x, 60, 480 + (x % 3) * 6);
      // minber: 3 basamak
      g.save(); g.translate(1000, 500); g.scale(1.6, 1.6); g.fillStyle = '#8a5a30'; g.strokeStyle = '#4a2e18'; g.lineWidth = 1.5;
      for (let i = 0; i < 3; i++) { g.fillRect(i * 30, -(i + 1) * 30, 30, (i + 1) * 30); g.strokeRect(i * 30, -(i + 1) * 30, 30, (i + 1) * 30); }
      g.fillStyle = '#6a4020'; g.fillRect(86, -130, 6, 40); g.beginPath(); g.moveTo(0, -60); g.lineTo(90, -128); g.lineTo(92, -122); g.lineTo(2, -54); g.fill(); g.restore();
    }
    return k;
  }
  const [DOKU, dk] = yeni(W, H); for (let i = 0; i < 14000; i++) { dk.fillStyle = `rgba(${R() < .5 ? '255,245,220' : '60,40,20'},${R() * .05})`; dk.fillRect(R() * W, R() * H, 1 + R() * 2, 1 + R() * 2); }
  const LEV = {}; const lv = t => LEV[t] || (LEV[t] = levha(t));
  const PL = 21;
  const SAH = cfg.levhalar || { giris: { tur: 'medine' }, son: { tur: 'gece' } };

  // bölümler: etiket değişim zamanları
  const BOL = []; for (const a of ALT) if (!BOL.length || BOL[BOL.length - 1].e !== a[2]) BOL.push({ e: a[2], t0: a[0] }); else BOL[BOL.length - 1].t1 = a[1];
  BOL.forEach((b, i) => { b.t1 = BOL[i + 1] ? BOL[i + 1].t0 : S; });
  if (BOL.length) BOL[0].t0 = 0; // ilk altyazı 0'dan sonra başlıyorsa negatif kadraj olmasın

  function cerceve() {
    c.fillStyle = K.lac; c.fillRect(0, 0, W, IY); c.fillRect(0, H - IY, W, IY); c.fillRect(0, 0, IX, H); c.fillRect(W - IX, 0, IX, H);
    c.fillStyle = K.alt; for (let x = 20; x < W; x += 40) for (const y of [30, H - 30]) { c.beginPath(); for (let a = 0; a < 8; a++) { const r = a % 2 ? 5 : 11; c.lineTo(x + Math.cos(a * .785) * r, y + Math.sin(a * .785) * r); } c.fill(); }
    for (let y = 70; y < H - 60; y += 40) for (const x of [30, W - 30]) { c.beginPath(); for (let a = 0; a < 8; a++) { const r = a % 2 ? 5 : 11; c.lineTo(x + Math.cos(a * .785) * r, y + Math.sin(a * .785) * r); } c.fill(); }
    c.strokeStyle = K.alt; c.lineWidth = 5; c.strokeRect(IX - 4, IY - 4, IW + 8, IH + 8); c.strokeStyle = K.kir; c.lineWidth = 1.5; c.strokeRect(IX - 9, IY - 9, IW + 18, IH + 18);
  }
  function kartus(m, a, alt_) { // başlık kartuşu
    c.save(); c.globalAlpha = a; c.font = `italic 700 34px ${SERIF}`; const w = Math.max(360, c.measureText(m).width + 90);
    c.fillStyle = K.lac; c.strokeStyle = K.alt; c.lineWidth = 3; c.beginPath(); c.moveTo(W / 2 - w / 2, 110); c.lineTo(W / 2 + w / 2, 110); c.lineTo(W / 2 + w / 2 + 22, 142); c.lineTo(W / 2 + w / 2, 174); c.lineTo(W / 2 - w / 2, 174); c.lineTo(W / 2 - w / 2 - 22, 142); c.closePath(); c.fill(); c.stroke();
    c.fillStyle = K.alt2; c.textAlign = 'center'; c.fillText(m, W / 2, 154);
    if (alt_) { c.font = `italic 22px ${SERIF}`; c.fillStyle = K.kre; c.shadowColor = 'rgba(0,0,0,.7)'; c.shadowBlur = 6; c.fillText(alt_, W / 2, 210); }
    c.restore();
  }

  function sahne(tur, p, t, cam) { // p: bölüm içi ilerleme 0..1 ; levha + hareketli parçalar
    const L = lv(tur), ox = -(PW - IW) * (tur === 'col' ? .08 + .84 * Math.min(1, p * 1.25) : .5 + .45 * Math.sin(p * Math.PI * 1.3 - .7));
    c.save(); c.beginPath(); c.rect(IX, IY, IW, IH); c.clip();
    if (cam) { c.translate(IX + IW / 2, IY + IH / 2); c.scale(cam.z, cam.z); c.translate(-IW / 2 - cam.fx + ox, -IH / 2 - cam.fy); } else c.translate(IX + ox, IY);
    c.drawImage(L, 0, 0);
    if (tur === 'medine' || tur === 'gece' || tur === 'col') { // hurma yaprakları + kuşlar
      const PALM = tur === 'col' ? [[620, 330, 1.2, 10, 150], [1660, 600, 1.3, -12, 260]] : [60, 470, 820, 1330, 1640].map(x => [x, 470, 1.35, -14, 200]);
      for (const [x, y, k, e, h] of PALM) { c.save(); c.translate(x + e * 1.3 * k, y - h * k); c.scale(k, k); yaprak(c, 0, 0, t, 1); c.restore(); }
      if (tur !== 'gece') for (let i = 0; i < 5; i++) { const bx = ((t * 18 + i * 330) % (PW + 200)) - 100, by = 120 + i * 22 + Math.sin(t + i) * 8, kn = Math.sin(t * 6 + i) * 6; c.strokeStyle = '#3a2418'; c.lineWidth = 2; c.beginPath(); c.moveTo(bx - 10, by - kn); c.quadraticCurveTo(bx - 4, by - 4, bx, by); c.quadraticCurveTo(bx + 4, by - 4, bx + 10, by - kn); c.stroke(); }
      if (tur === 'gece') { c.fillStyle = K.alt2; c.beginPath(); c.arc(1300, 110, 34, 0, 7); c.fill(); c.fillStyle = '#0f1d50'; c.beginPath(); c.arc(1316, 100, 32, 0, 7); c.fill();
        for (const [x, y] of [[260, 420], [430, 430], [600, 410], [790, 440], [1050, 420], [1230, 440], [1400, 410]]) { const a = .7 + .3 * Math.sin(t * 2 + x); c.fillStyle = `rgba(255,200,100,${a})`; c.fillRect(x, y, 10, 14); } }
    }
    if (tur === 'col') deve(c, 520 + Math.sin(t * .2) * 6, 590, 2.1, t);
    if (tur === 'kum') { deve(c, 1380, 470, .9, t); deve(c, 1500, 480, .8, t + 3); for (let i = 0; i < 4; i++) { const bx = ((t * 14 + i * 420) % (PW + 200)) - 100, by = 110 + i * 26, kn = Math.sin(t * 6 + i) * 6; c.strokeStyle = '#4a2a18'; c.lineWidth = 2; c.beginPath(); c.moveTo(bx - 10, by - kn); c.quadraticCurveTo(bx - 4, by - 4, bx, by); c.quadraticCurveTo(bx + 4, by - 4, bx + 10, by - kn); c.stroke(); } }
    if (tur === 'bahce') { deve(c, 790, 600, 2.0, t); if (p > .15 && p < .45) { c.fillStyle = 'rgba(160,210,240,.85)'; const q = (t * .4) % 1; c.beginPath(); c.ellipse(925, 395 + q * 30, 3, 5, 0, 0, 7); c.fill(); } }
    if (tur === 'avlu') { // kafes ve kuş: ikinci yarıda kafes boş, tüy süzülür
      c.save(); c.translate(1000, 300); c.scale(1.7, 1.7); c.translate(-1000, -300); const kx = 1000, ky = 300 + Math.sin(t * .7) * 3; c.strokeStyle = '#3a2418'; c.lineWidth = 2; c.beginPath(); c.moveTo(kx, 180); c.lineTo(kx, ky - 50); c.stroke();
      c.strokeStyle = K.alt; c.lineWidth = 2.2; c.beginPath(); c.arc(kx, ky - 10, 40, Math.PI, 0); c.lineTo(kx + 40, ky + 40); c.lineTo(kx - 40, ky + 40); c.closePath(); c.stroke();
      for (let i = -3; i <= 3; i++) { c.beginPath(); c.moveTo(kx + i * 11, ky - 10 - Math.sqrt(1600 - (i * 11) ** 2)); c.lineTo(kx + i * 11, ky + 40); c.stroke(); }
      c.fillStyle = '#7a4a2a'; c.fillRect(kx - 44, ky + 38, 88, 7);
      if (p < .5) { const hop = Math.abs(Math.sin(t * 2.2)) * 8, kb = Math.sin(t * .9) > 0 ? 1 : -1;
        c.save(); c.translate(kx + Math.sin(t * .5) * 12, ky + 28 - hop); c.scale(kb, 1);
        c.fillStyle = '#8a6a48'; c.beginPath(); c.ellipse(0, 0, 13, 9, -.2, 0, 7); c.fill(); c.fillStyle = '#6a4a30'; c.beginPath(); c.ellipse(-4, -1, 9, 5, -.3, 0, 7); c.fill();
        c.fillStyle = '#8a6a48'; c.beginPath(); c.arc(10, -7, 6.5, 0, 7); c.fill(); c.fillStyle = '#d83a2a'; c.beginPath(); c.moveTo(15, -8); c.lineTo(22, -6); c.lineTo(15, -4); c.fill();
        c.fillStyle = '#111'; c.beginPath(); c.arc(12, -8.5, 1.3, 0, 7); c.fill(); c.fillStyle = '#5a3a20'; c.fillRect(-20, -2, 9, 3); c.restore(); }
      else { const q = ((t * .03) % 1); c.save(); c.translate(kx - 60 + Math.sin(t * .6) * 40, 200 + q * 200); c.rotate(Math.sin(t * .9) * .6); c.fillStyle = 'rgba(140,110,80,.85)'; c.beginPath(); c.ellipse(0, 0, 3, 10, 0, 0, 7); c.fill(); c.restore(); }
      c.restore();
    }
    if (tur === 'mescid') { // ışık hüzmeleri + ağlayan kütüğün nabzı
      c.globalCompositeOperation = 'lighter';
      for (let i = 0; i < 7; i++) { const x = 150 + i * 230 + Math.sin(t * .1 + i) * 10, a = .05 + .03 * Math.sin(t * .4 + i); const gr = c.createLinearGradient(x, 70, x + 120, 600); gr.addColorStop(0, `rgba(255,220,150,${a * 2})`); gr.addColorStop(1, 'rgba(255,220,150,0)'); c.fillStyle = gr; c.beginPath(); c.moveTo(x, 70); c.lineTo(x + 14, 70); c.lineTo(x + 140, 600); c.lineTo(x + 100, 600); c.fill(); }
      const nab = p > .4 && p < .78 ? (.5 + .5 * Math.sin(t * 2.4)) * Math.sin((p - .4) / .38 * Math.PI) : 0;
      const gr = c.createRadialGradient(710, 300, 10, 710, 300, 220); gr.addColorStop(0, `rgba(255,230,170,${.12 + .25 * nab})`); gr.addColorStop(1, 'rgba(255,230,170,0)'); c.fillStyle = gr; c.fillRect(490, 60, 440, 520);
      c.globalCompositeOperation = 'source-over'; sutun(c, 710, 60, 486);
      for (let i = 0; i < 30; i++) { const x = (i * 97 + t * 6) % PW, y = 120 + ((i * 53 + t * 4) % 420); c.fillStyle = `rgba(255,230,180,${.25 + .2 * Math.sin(t + i)})`; c.fillRect(x, y, 2, 2); }
    }
    c.restore();
  }

  function ciz(t) {
    c.fillStyle = K.lac; c.fillRect(0, 0, W, H);
    if (cfg.kapak) {
      const k = cfg.thumb; sahne(k.levha || 'col', k.p ?? .6, 40); cerceve();
      c.textAlign = 'center'; c.lineJoin = 'round';
      for (const l of k.yazi) { c.font = `${l.k ? 'italic ' : ''}${l.w || 800} ${l.b}px ${SERIF}`; c.strokeStyle = K.lac; c.lineWidth = l.b * .22; c.strokeText(l.m, W / 2, l.y); c.fillStyle = l.renk || K.bey; c.fillText(l.m, W / 2, l.y); }
      return;
    }
    const i = BOL.findIndex(b => t >= b.t0 - .01 && t < b.t1); const b = BOL[Math.max(0, i)] || { e: 'giris', t0: 0, t1: S };
    const sh = SAH[b.e] || { tur: 'medine' }, p = (t - b.t0) / (b.t1 - b.t0);
    // çekimler: her PL saniyede yeni kadraj (yakınlaş/kay), bölüm içinde levhalar dönüşümlü
    const TL = sh.turler || [sh.tur], yer = t - b.t0, si = Math.floor(yer / PL), q = yer - si * PL;
    const kam = (j, n) => { let r = ((j + 1) * 7919 + (n + 3) * 104729) % 2147483647; const R2 = () => (r = (r * 16807) % 2147483647) / 2147483647;
      const z = n === 0 ? 1.0 : 1.12 + R2() * .38, mx = IW / 2 * (1 - 1 / z), my = IH / 2 * (1 - 1 / z); return { z, fx: (R2() * 2 - 1) * mx * .9, fy: (R2() * .9 - .2) * my }; };
    const k0 = kam(i, Math.max(0, si - 1)), k1 = kam(i, si), u = si === 0 ? 1 : (x => x * x * (3 - 2 * x))(Math.min(1, q / 7));
    const cam = { z: (k0.z + (k1.z - k0.z) * u) * (1 + .0025 * q), fx: k0.fx + (k1.fx - k0.fx) * u, fy: k0.fy + (k1.fy - k0.fy) * u };
    const turA = TL[si % TL.length];
    sahne(turA, p, t, cam);
    if (si > 0 && q < 2.5 && TL[(si - 1) % TL.length] !== turA) { c.save(); c.globalAlpha = 1 - q / 2.5; sahne(TL[(si - 1) % TL.length], p, t, cam); c.restore(); }
    const gecis = 2.5; // bölüm başında önceki levhadan çözülme
    if (i > 0 && t - b.t0 < gecis) { const o = BOL[i - 1], so = SAH[o.e] || { tur: 'medine' }; c.save(); c.globalAlpha = 1 - (t - b.t0) / gecis; sahne((so.turler || [so.tur])[0], 1, t); c.restore(); }
    if (t < 3 && i <= 0) { c.fillStyle = `rgba(29,52,122,${1 - t / 3})`; c.fillRect(0, 0, W, H); }
    if (S - t < 4) { c.fillStyle = `rgba(29,52,122,${1 - (S - t) / 4})`; c.fillRect(0, 0, W, H); }
    c.drawImage(DOKU, 0, 0); cerceve();
    if (sh.baslik) { const k = t - b.t0, a = Math.min(1, k / 1.5) * Math.min(1, Math.max(0, (12 - k) / 2)); if (a > 0) kartus(sh.baslik, a, sh.alt); }
  }
  return { canvas: cv, ciz };
}
