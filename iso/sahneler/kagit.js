// Kâğıt kesik (papercraft) kıssa sahnesi: katmanlı kesik kâğıt, katman gölgeleri, kâğıt dokusu.
// Bölüm etiketleri (cfg.tilavet.altyazi): giris, ayet, sehir, uyku, uyanis, ders, kuslar, son. İnsan figürü yok.
export async function kur(cfg) {
  const W = 1280, H = 720, cv = document.createElement('canvas'); cv.width = W; cv.height = H;
  const c = cv.getContext('2d'), S = cfg.sure, ALT = (cfg.tilavet && cfg.tilavet.altyazi) || [];
  let s = 3; const R = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const SERIF = '"Noto Serif", Georgia, serif';
  const ss = (a, b, x) => { const k = Math.max(0, Math.min(1, (x - a) / (b - a))); return k * k * (3 - 2 * k); };
  const mix = (a, b, k) => a.map((v, i) => Math.round(v + (b[i] - v) * k)), rgb = a => `rgb(${a})`;
  const yeni = (w, h) => { const k = document.createElement('canvas'); k.width = w; k.height = h; return [k, k.getContext('2d')]; };
  const [DOKU, dk] = yeni(W, H); for (let i = 0; i < 22000; i++) { dk.fillStyle = `rgba(${R() < .5 ? '255,255,255' : '0,0,0'},${R() * .045})`; dk.fillRect(R() * W, R() * H, 1 + R() * 2, 1); }
  for (let i = 0; i < 90; i++) { dk.strokeStyle = `rgba(255,255,255,${R() * .03})`; dk.lineWidth = 1; dk.beginPath(); const x = R() * W, y = R() * H; dk.moveTo(x, y); dk.lineTo(x + 30 + R() * 80, y + (R() - .5) * 10); dk.stroke(); }

  // kâğıt katmanı: gölgeli düz renk dolgu
  function kat(renk, f, d = 1) { c.save(); c.shadowColor = 'rgba(10,5,0,.38)'; c.shadowBlur = 6 + d * 4; c.shadowOffsetY = 2 + d * 2; c.shadowOffsetX = d; c.fillStyle = renk; c.beginPath(); f(); c.fill(); c.restore(); }
  const tepe = (y0, gen, frek, faz) => () => { c.moveTo(-40, H + 10); for (let x = -40; x <= W + 40; x += 16) c.lineTo(x, y0 + Math.sin(x / frek + faz) * gen + Math.sin(x / (frek * .37) + faz * 2) * gen * .25); c.lineTo(W + 40, H + 10); };
  // yıkık / kurulmuş şehir (q: 0 yıkık → 1 yeniden kurulmuş)
  const EV = Array.from({ length: 13 }, (_, i) => ({ x: 560 + i * 56 + (R() - .5) * 20, w: 52 + R() * 50, h: 80 + R() * 110, kubbe: R() < .25, kir: .25 + R() * .55, sira: R() }));
  function sehir(q, renk, isik, t) {
    kat(renk, () => { for (const e of EV) { const yik = q < e.sira ? e.kir : 0, h = e.h * (1 - yik), x = e.x, y = 500;
      c.moveTo(x, y); c.lineTo(x, y - h * (yik ? .6 + .4 * ((e.x * 7) % 1) : 1)); if (yik) { for (let k = 1; k <= 4; k++) c.lineTo(x + e.w * k / 4, y - h * (.5 + ((k * 37 + e.x) % 10) / 20)); } else { c.lineTo(x + e.w, y - h); } c.lineTo(x + e.w, y); c.closePath();
      if (e.kubbe && !yik) { c.moveTo(x + e.w * .1, y - h); c.arc(x + e.w / 2, y - h, e.w * .4, Math.PI, 0); } } }, 2);
    if (isik > 0) for (const e of EV) if (q >= e.sira) { const a = isik * (.75 + .25 * Math.sin(t * 1.3 + e.x)); c.fillStyle = `rgba(255,200,110,${a})`; c.beginPath(); c.arc(e.x + e.w * .35, 500 - e.h * .55, 5, Math.PI, 0); c.rect(e.x + e.w * .35 - 5, 500 - e.h * .55, 10, 13); c.fill(); }
  }
  function agac(x, y, yaprakRenk, yog, t, dokulen) {
    kat('#3b2a1e', () => { c.moveTo(x - 18, y); c.quadraticCurveTo(x - 8, y - 120, x - 30, y - 210); c.lineTo(x - 18, y - 214); c.quadraticCurveTo(x + 4, y - 150, x + 30, y - 220); c.lineTo(x + 40, y - 212); c.quadraticCurveTo(x + 12, y - 120, x + 18, y); }, 3);
    if (yog > 0) { s = 77; kat(yaprakRenk, () => { for (let i = 0; i < 16; i++) { const a = R() * 6.28, r = R() * 110 * Math.sqrt(yog); const xx = x + Math.cos(a) * r * 1.4 + Math.sin(t * .5 + i) * 2, yy = y - 250 + Math.sin(a) * r * .6; c.moveTo(xx + 50 * yog, yy); c.arc(xx, yy, (34 + R() * 26) * Math.max(.3, yog), 0, 7); } }, 3); }
    if (dokulen) for (let i = 0; i < 8; i++) { const q = ((t * .07 + i / 8) % 1), xx = x - 120 + i * 30 + Math.sin(t + i) * 20, yy = y - 260 + q * 280; c.fillStyle = dokulen; c.save(); c.translate(xx, yy); c.rotate(t + i); c.fillRect(-6, -3, 12, 6); c.restore(); }
  }
  // eşek: kesik kâğıt parçaları (birlesme: 0 dağınık → 1 bütün)
  const ESEK = [ // [parça yolu fonksiyonu, dağınık konum dx,dy,açı]
    [() => c.ellipse(0, -62, 58, 31, 0, 0, 7), -160, 40, 1.2],
    [() => { c.moveTo(38, -72); c.lineTo(78, -112); c.lineTo(96, -100); c.lineTo(58, -58); }, 120, 50, -1.5],
    [() => c.ellipse(96, -106, 22, 12, .5, 0, 7), 200, 30, 2.4],
    [() => { c.moveTo(90, -118); c.lineTo(84, -150); c.lineTo(96, -122); c.moveTo(100, -118); c.lineTo(104, -150); c.lineTo(108, -120); }, 240, -60, .8],
    [() => c.rect(-42, -44, 13, 46), -90, 60, 2],
    [() => c.rect(-24, -44, 13, 46), -40, 70, -1],
    [() => c.rect(22, -44, 13, 46), 60, 70, 1.4],
    [() => c.rect(40, -44, 13, 46), 110, 65, -2.2],
    [() => { c.moveTo(-50, -66); c.quadraticCurveTo(-70, -50, -64, -24); c.lineTo(-60, -24); c.quadraticCurveTo(-64, -50, -46, -60); }, -200, 30, -.6],
  ];
  function esek(x, y, birles, renk, t) {
    for (const [f, dx, dy, a] of ESEK) { const k = 1 - birles, ek = k * k; c.save(); c.translate(x + dx * ek, y + dy * ek + Math.sin(t * 2 + dx) * 6 * k * (1 - k) * 4); c.rotate(a * ek);
      kat(renk, f, 1); c.restore(); }
  }
  function sepet(x, y, taze) {
    kat('#a6743c', () => { c.moveTo(x - 34, y - 24); c.lineTo(x + 34, y - 24); c.lineTo(x + 26, y); c.lineTo(x - 26, y); }, 1);
    for (let i = 0; i < 5; i++) kat(taze ? '#7a3a5a' : '#5a3a3a', () => c.arc(x - 22 + i * 11, y - 28 - (i % 2) * 6, 8, 0, 7), 1);
    kat('#c9a46a', () => { c.moveTo(x + 44, y); c.lineTo(x + 48, y - 40); c.lineTo(x + 70, y - 40); c.lineTo(x + 74, y); }, 1);
    if (taze) { const g = c.createRadialGradient(x, y - 30, 2, x, y - 30, 90); g.addColorStop(0, `rgba(255,230,160,${.3 * taze})`); g.addColorStop(1, 'rgba(255,230,160,0)'); c.fillStyle = g; c.fillRect(x - 100, y - 120, 200, 200); }
  }
  // kuş: 6 parça, birleşme + kanat
  function kus(x, y, birles, renk, t, kaynak) {
    const k = 1 - birles, ek = k * k, kan = Math.sin(t * 7 + x) * (birles > .95 ? .7 : .2);
    const P = [[() => c.ellipse(0, 0, 22, 12, 0, 0, 7)], [() => c.arc(20, -10, 9, 0, 7)], [() => { c.moveTo(27, -12); c.lineTo(38, -9); c.lineTo(27, -6); }],
      [() => { c.moveTo(-18, -2); c.lineTo(-44, -14); c.lineTo(-40, 6); }], [() => { c.moveTo(-6, -4); c.lineTo(-20, -40 * (.5 + kan)); c.lineTo(10, -6); }], [() => { c.moveTo(-4, 2); c.lineTo(-14, 30 * (.5 - kan * .5)); c.lineTo(8, 4); }]];
    P.forEach(([f], i) => { c.save(); c.translate(x + (kaynak[0] - x + i * 14) * ek, y + (kaynak[1] - y - i * 9) * ek); c.rotate(ek * (i + 1) * 1.3); kat(i === 2 ? '#d9a040' : renk, f, 1); c.restore(); });
  }

  const BULUT = [[100, 120, 1, 4], [600, 80, 1.3, 3], [1000, 170, .8, 5], [1400, 110, 1.1, 3.5]];
  const OT = Array.from({ length: 26 }, () => [R() * W, 640 + R() * 40, .6 + R() * .8]);
  const BOL = []; for (const a of ALT) if (!BOL.length || BOL[BOL.length - 1].e !== a[2]) BOL.push({ e: a[2], t0: a[0] });
  BOL.forEach((b, i) => { b.t1 = BOL[i + 1] ? BOL[i + 1].t0 : S; });
  const GOK = { gun: [[240, 190, 140], [250, 220, 170]], aksam: [[70, 90, 130], [240, 150, 100]], gece: [[18, 26, 52], [52, 60, 98]], kis: [[150, 170, 190], [220, 225, 230]], bahar: [[140, 190, 210], [230, 235, 200]] };

  function sahne(e, p, t) {
    let gok = GOK.aksam, sehirQ = 0, isik = 0, yaprak = '#4f6a3a', yog = 1, birles = 1, taze = 0, kar = 0, dok = null, esekA = 1, kusSahne = false, ayPos = null, gunes = null;
    if (e === 'giris') { gok = GOK.aksam; }
    else if (e === 'ayet' || e === 'son') { gok = GOK.gece; isik = e === 'son' ? 1 : 0; sehirQ = e === 'son' ? 1 : 0; ayPos = [980, 150]; }
    else if (e === 'sehir') { gok = GOK.aksam; }
    else if (e === 'uyku') { // mevsim döngüsü: p boyunca ~6 yıl hızlı döner (sembolik yüz yıl)
      const yil = p * 6, m = yil % 1; const M = [GOK.bahar, GOK.gun, GOK.aksam, GOK.kis];
      const mi = Math.floor(m * 4), mk = (m * 4) % 1; gok = [0, 1].map(j => mix(M[mi][j], M[(mi + 1) % 4][j], ss(.6, 1, mk)));
      yaprak = rgb([[110, 150, 70], [70, 110, 50], [190, 110, 40], [150, 140, 130]][mi].map((v, j) => v)); yog = mi === 3 ? .15 : mi === 2 ? .7 : 1; kar = mi === 3 ? 1 : 0; dok = mi === 2 ? '#c06a2a' : null;
      sehirQ = ss(.3, .95, p); esekA = 1 - ss(.05, .3, p); birles = 1 - ss(.05, .35, p); gunes = (t / 6) % 1;
    } else if (e === 'uyanis') { gok = GOK.aksam; sehirQ = 1; isik = .6; birles = ss(.42, .78, p); esekA = ss(.3, .45, p); taze = ss(.25, .4, p); }
    else if (e === 'ders') { gok = mix(GOK.aksam[0], GOK.gece[0], .5) ? [mix(GOK.aksam[0], GOK.gece[0], .6), mix(GOK.aksam[1], GOK.gece[1], .5)] : GOK.aksam; sehirQ = 1; isik = 1; taze = .6; }
    else if (e === 'kuslar') { kusSahne = true; gok = GOK.gun; }
    const g = c.createLinearGradient(0, 0, 0, 520); g.addColorStop(0, rgb(gok[0])); g.addColorStop(1, rgb(gok[1])); c.fillStyle = g; c.fillRect(0, 0, W, H);
    const sw = d => Math.sin(t / 37) * d * 5;
    if (gunes !== null) { const a = gunes * Math.PI; kat('#fff2c8', () => c.arc(140 + gunes * 1000, 420 - Math.sin(a) * 300, 34, 0, 7), 1); }
    if (ayPos) { c.save(); kat('#f4e6c0', () => c.arc(ayPos[0], ayPos[1], 40, 0, 7), 1); c.fillStyle = rgb(gok[0]); c.beginPath(); c.arc(ayPos[0] + 18, ayPos[1] - 10, 36, 0, 7); c.fill(); c.restore();
      s = 9; for (let i = 0; i < 40; i++) { const x = R() * W, y = R() * 330, r = 2 + R() * 3, a = .5 + .5 * Math.sin(t * (1 + R()) + i); c.fillStyle = `rgba(250,240,210,${a})`; c.save(); c.translate(x, y); c.rotate(.6); c.fillRect(-r / 2, -r / 2, r, r); c.restore(); } }
    if (!kusSahne) {
      BULUT.forEach(([x, y, k, h], i) => { const xx = ((x + t * h) % (W + 400)) - 200; kat(rgb(mix(gok[1], [255, 255, 255], .45)), () => { for (let j = 0; j < 4; j++) { c.moveTo(xx + j * 40 * k + 30 * k, y); c.arc(xx + j * 40 * k, y - (j % 2) * 14 * k, (26 + (j % 2) * 10) * k, 0, 7); } c.rect(xx - 20 * k, y, 140 * k, 18 * k); }, 1); });
      c.save(); c.translate(sw(.5), 0); kat(rgb(mix(gok[1], [90, 80, 100], .25)), tepe(380, 28, 210, 4), 1); c.restore();
      c.save(); c.translate(sw(1), 0); kat(rgb(mix(gok[1], [60, 50, 60], .4)), tepe(430, 22, 170, 1), 1); c.restore();
      c.save(); c.translate(sw(2), 0); sehir(sehirQ, rgb(mix(gok[1], [50, 40, 45], .55)), isik, t); c.restore();
      c.save(); c.translate(sw(3), 0); kat(rgb(mix([196, 160, 110], gok[1], .25)), tepe(475, 10, 120, 3), 3);
      if (kar) kat('#f4f4f2', tepe(472, 9, 120, 3), 1);
      c.save(); c.translate(230, 660); c.scale(1.55, 1.55); agac(0, 0, yaprak, yog, t, dok); c.restore();
      if (kar) { c.fillStyle = 'rgba(255,255,255,.9)'; for (let i = 0; i < 70; i++) { const x = (i * 97 + t * 15 + Math.sin(t + i) * 20) % W, y = (i * 53 + t * 40) % H; c.fillRect(x, y, 3, 3); } }
      kat(rgb(mix([150, 110, 70], gok[0], .3)), tepe(640, 8, 90, 5), 4);
      c.save(); c.translate(560, 668); c.scale(1.7, 1.7); c.globalAlpha = esekA; esek(0, 0, birles, '#8a7a6a', t); c.globalAlpha = 1; c.restore();
      c.save(); c.translate(390, 676); c.scale(1.7, 1.7); sepet(0, 0, taze); c.restore();
      for (const [x, y, k] of OT) kat(rgb(mix([90, 100, 50], gok[0], .35)), () => { for (let j = -2; j <= 2; j++) { c.moveTo(x + j * 5 * k, y); c.lineTo(x + j * 9 * k + Math.sin(t + x) * 2, y - (22 - Math.abs(j) * 5) * k); c.lineTo(x + j * 5 * k + 4 * k, y); } }, 2);
      c.restore();
    } else { // dört dağ, dört kuş
      const tep = [[220, 300], [500, 230], [800, 260], [1080, 310]];
      kat('#d7c8a8', tepe(460, 30, 140, 2), 1);
      tep.forEach(([x, y], i) => kat(['#b98a6a', '#a88a7a', '#c0987a', '#9a7a6a'][i], () => { c.moveTo(x - 160, 640); c.lineTo(x - 20, y); c.lineTo(x + 20, y + 6); c.lineTo(x + 170, 640); }, 2));
      kat('#8a6a50', tepe(600, 10, 100, 4), 3);
      const dongu = (p * 3) % 1, b = ss(.2, .6, dongu) * (1 - ss(.92, 1, dongu));
      const renk = ['#8a3a2a', '#2a6a8a', '#d8d4cc', '#2a2a2e'];
      kat('#fff0c8', () => c.arc(640, 170, 60, 0, 7), 1);
      tep.forEach(([x, y], i) => { c.save(); c.translate(640 + (i - 1.5) * 170, 400 + Math.sin(t * 1.5 + i) * 10 * b); c.scale(2.3, 2.3); kus(0, 0, b, renk[i], t, [(x - 640 - (i - 1.5) * 170) / 2.3, (y - 420) / 2.3]); c.restore(); });
    }
  }

  function ciz(t) {
    if (cfg.kapak) {
      const k = cfg.thumb; sahne(k.e || 'uyanis', k.p ?? .9, 30); c.drawImage(DOKU, 0, 0);
      c.textAlign = 'left'; c.lineJoin = 'round';
      for (const l of k.yazi) { c.font = `${l.w || 800} ${l.b}px ${SERIF}`; c.strokeStyle = 'rgba(30,20,15,.9)'; c.lineWidth = l.b * .18; c.strokeText(l.m, l.x || 640, l.y); c.fillStyle = l.renk || '#fff6e6'; c.fillText(l.m, l.x || 640, l.y); }
      return;
    }
    const i = Math.max(0, BOL.findIndex(b => t >= b.t0 && t < b.t1)), b = BOL[i] || { e: 'giris', t0: 0, t1: S };
    sahne(b.e, (t - b.t0) / (b.t1 - b.t0), t);
    if (i > 0 && t - b.t0 < 3) { c.save(); c.globalAlpha = 1 - (t - b.t0) / 3; sahne(BOL[i - 1].e, 1, t); c.restore(); }
    c.drawImage(DOKU, 0, 0);
    const g = c.createRadialGradient(W / 2, H / 2, 400, W / 2, H / 2, 800); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(20,10,0,.45)'); c.fillStyle = g; c.fillRect(0, 0, W, H);
    const bas = (cfg.basliklar || {})[b.e]; if (bas) { const k = t - b.t0, a = Math.min(1, k / 1.5) * Math.min(1, Math.max(0, (10 - k) / 2)); if (a > 0) { c.globalAlpha = a; c.font = `italic 600 38px ${SERIF}`; c.textAlign = 'center'; c.fillStyle = '#fff4dc'; c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 10; c.fillText(bas, W / 2, 90); c.shadowBlur = 0; c.globalAlpha = 1; } }
    if (t < 3) { c.fillStyle = `rgba(0,0,0,${1 - t / 3})`; c.fillRect(0, 0, W, H); }
    if (S - t < 4) { c.fillStyle = `rgba(0,0,0,${1 - (S - t) / 4})`; c.fillRect(0, 0, W, H); }
  }
  return { canvas: cv, ciz };
}
