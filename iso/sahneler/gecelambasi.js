// Gece lambası: loş çocuk odası. Komodindeki yıldız lambası duvara dönen yıldız/hilal yansıtır, dua metni duvarda ışık olarak belirir,
// yorganın altındaki çocuk yavaşça nefes alır, pencerede hilal. cfg.tilavet.altyazi. 1280x720, yumuşak büyütme.
export async function kur(cfg) {
  const W = 1280, H = 720, cv = document.createElement('canvas'); cv.width = W; cv.height = H;
  const c = cv.getContext('2d'), S = cfg.sure, ALT = (cfg.tilavet && cfg.tilavet.altyazi) || [];
  let s = 13; const R = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const SERIF = '"Noto Serif", Georgia, serif', ARAP = '"Noto Naskh Arabic", "Noto Sans Arabic", serif';
  const yeni = (w, h) => { const k = document.createElement('canvas'); k.width = w; k.height = h; return [k, k.getContext('2d')]; };
  const ZEM = 540, LX = 532, LY = 432; // zemin çizgisi, lamba merkezi
  const PX = 110, PY = 80, PW = 300, PH = 320; // pencere
  const kemer = (g, x, y, w, h) => { g.beginPath(); g.moveTo(x, y + h); g.lineTo(x, y + w * .5); g.quadraticCurveTo(x, y, x + w / 2, y - w * .12); g.quadraticCurveTo(x + w, y, x + w, y + w * .5); g.lineTo(x + w, y + h); g.closePath(); };

  // statik oda
  const [ODA, o] = yeni(W, H);
  let g = o.createLinearGradient(0, 0, 0, ZEM); g.addColorStop(0, '#141b2e'); g.addColorStop(1, '#1e2740'); o.fillStyle = g; o.fillRect(0, 0, W, ZEM);
  // duvar kâğıdı: soluk küçük motifler
  o.fillStyle = 'rgba(160,175,215,.05)'; for (let y = 20; y < ZEM; y += 46) for (let x = (y / 46 % 2) * 23; x < W; x += 46) { o.beginPath(); o.arc(x, y, 2.2, 0, 7); o.fill(); o.fillRect(x - .5, y - 7, 1, 14); o.fillRect(x - 7, y - .5, 14, 1); }
  // süpürgelik + zemin
  g = o.createLinearGradient(0, ZEM, 0, H); g.addColorStop(0, '#2a1d17'); g.addColorStop(1, '#140d0a'); o.fillStyle = g; o.fillRect(0, ZEM, W, H - ZEM);
  o.strokeStyle = 'rgba(0,0,0,.35)'; o.lineWidth = 1; for (let y = ZEM + 14, k = 1; y < H; y += 12 + k * 4, k++) { o.beginPath(); o.moveTo(0, y); o.lineTo(W, y); o.stroke(); }
  o.fillStyle = '#2b2333'; o.fillRect(0, ZEM - 14, W, 14);
  // halı (motifli)
  o.save(); o.translate(640, 640); o.scale(1, .28); o.fillStyle = '#5a2228'; o.beginPath(); o.ellipse(0, 0, 420, 260, 0, 0, 7); o.fill();
  o.strokeStyle = '#a7793a'; o.lineWidth = 10; o.beginPath(); o.ellipse(0, 0, 380, 225, 0, 0, 7); o.stroke(); o.strokeStyle = '#25304e'; o.lineWidth = 16; o.beginPath(); o.ellipse(0, 0, 330, 190, 0, 0, 7); o.stroke();
  o.fillStyle = '#a7793a'; for (let i = 0; i < 12; i++) { const a = i / 12 * 6.28; o.beginPath(); o.arc(Math.cos(a) * 250, Math.sin(a) * 140, 12, 0, 7); o.fill(); } o.fillStyle = '#25304e'; o.beginPath(); o.ellipse(0, 0, 90, 60, 0, 0, 7); o.fill(); o.restore();
  // pencere boşluğu + çerçeve
  o.save(); kemer(o, PX, PY, PW, PH); o.globalCompositeOperation = 'destination-out'; o.fill(); o.restore();
  o.strokeStyle = '#3a2c25'; o.lineWidth = 16; kemer(o, PX, PY, PW, PH); o.stroke(); o.strokeStyle = '#4e3b30'; o.lineWidth = 6; o.beginPath(); o.moveTo(PX + PW / 2, PY - 30); o.lineTo(PX + PW / 2, PY + PH); o.moveTo(PX, PY + 180); o.lineTo(PX + PW, PY + 180); o.stroke();
  o.fillStyle = '#4a372c'; o.fillRect(PX - 22, PY + PH, PW + 44, 14);
  // raf + kitaplar + levha (yatağın üstünde)
  o.fillStyle = '#3c2c22'; o.fillRect(760, 332, 330, 10);
  let bx = 772; for (let i = 0; i < 9; i++) { const w = 12 + R() * 10, h = 38 + R() * 22; o.fillStyle = ['#5b3a3a', '#2e4a5a', '#6a5a2a', '#3d3d5c', '#4a2e3e'][i % 5]; o.fillRect(bx, 332 - h, w, h); o.fillStyle = 'rgba(230,200,140,.25)'; o.fillRect(bx + 2, 332 - h + 6, w - 4, 2); bx += w + 1; }
  o.fillStyle = '#3a2c25'; o.fillRect(980, 268, 92, 64); o.fillStyle = '#1b2236'; o.fillRect(986, 274, 80, 52);
  o.font = `28px ${ARAP}`; o.textAlign = 'center'; o.fillStyle = '#c9a45a'; o.fillText('ما شاء الله', 1026, 308);
  // karyola: başlık sağda
  o.fillStyle = '#3a2a22'; o.fillRect(1176, 330, 26, 230); o.fillRect(600, 470, 28, 90); o.fillStyle = '#2c201a'; o.fillRect(600, 480, 600, 26);
  o.fillStyle = '#4a372c'; o.beginPath(); o.arc(1189, 330, 16, Math.PI, 0); o.fill();
  // şilte
  o.fillStyle = '#c9c2b4'; o.fillRect(620, 452, 556, 30);
  // yastık
  o.fillStyle = '#e2dccd'; o.beginPath(); o.ellipse(1112, 436, 62, 24, -.06, 0, 7); o.fill(); o.fillStyle = 'rgba(0,0,0,.12)'; o.beginPath(); o.ellipse(1112, 448, 56, 10, 0, 0, 7); o.fill();
  // komodin
  o.fillStyle = '#3e2e24'; o.fillRect(470, 452, 124, 88); o.fillStyle = '#4c392d'; o.fillRect(464, 446, 136, 10); o.fillStyle = '#2c2019'; o.fillRect(480, 470, 104, 26); o.fillRect(480, 504, 104, 26);
  o.fillStyle = '#a7793a'; o.beginPath(); o.arc(532, 483, 3, 0, 7); o.arc(532, 517, 3, 0, 7); o.fill();
  // küçük Kur'an mahfazası + tesbih komodinde
  o.fillStyle = '#26406a'; o.fillRect(560, 432, 30, 14); o.fillStyle = '#c9a45a'; o.fillRect(560, 437, 30, 2);

  // yorgan dokusu (yamalı)
  const [YOR, y0] = yeni(600, 120);
  const RENK = ['#7a3b33', '#2f4767', '#8a6a2c', '#4d3a5c', '#6b4a36', '#355c58'];
  for (let y = 0; y < 120; y += 24) for (let x = 0; x < 600; x += 24) { y0.fillStyle = RENK[((x / 24) * 7 + (y / 24) * 3 + ((x * y) % 5)) % 6]; y0.fillRect(x, y, 24, 24); y0.strokeStyle = 'rgba(240,220,180,.18)'; y0.setLineDash([2, 3]); y0.strokeRect(x + 2, y + 2, 20, 20); }
  y0.setLineDash([]);
  const YIL = Array.from({ length: 70 }, () => [R() * W, R() * PH, R() * 6.28, .4 + R() * .6]);
  const IZ = Array.from({ length: 64 }, (_, i) => [R() * 6.28, .15 + R() * .85, i % 5 === 0 ? 1 : 0, 4 + R() * 6]); // yansıma: açı, yükseklik, hilal mi, boy
  const yildiz = (x, y, r) => { c.beginPath(); for (let i = 0; i < 10; i++) { const a = i * Math.PI / 5 - Math.PI / 2, rr = i % 2 ? r * .45 : r; c.lineTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr); } c.fill(); };
  const hilal = (x, y, r, col, bg) => { c.fillStyle = col; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); c.fillStyle = bg; c.beginPath(); c.arc(x + r * .42, y - r * .18, r * .86, 0, 7); c.fill(); };
  function yaz(m, x, y, en, boy, yuk) {
    let sat; for (; boy >= 17; boy--) { sat = []; let cur = ''; c.font = `italic ${boy}px ${SERIF}`;
      for (const w of m.split(' ')) { const d = cur ? cur + ' ' + w : w; if (c.measureText(d).width > en && cur) { sat.push(cur); cur = w; } else cur = d; } if (cur) sat.push(cur);
      if (sat.length * boy * 1.36 <= yuk) break; }
    sat.forEach((l, i) => c.fillText(l, x, y + i * boy * 1.36));
  }

  function ciz(t) {
    if (cfg.kapak) t = cfg.thumb.t || 60;
    // pencere dışı: gece göğü, hilal, uzak minare
    g = c.createLinearGradient(0, PY - 40, 0, PY + PH); g.addColorStop(0, '#070b1c'); g.addColorStop(1, '#1d2a4e'); c.fillStyle = g; c.fillRect(PX - 10, PY - 50, PW + 20, PH + 60);
    for (const [x, y, f, b] of YIL) { const xx = PX + x % PW; c.fillStyle = `rgba(240,240,255,${b * (.6 + .4 * Math.sin(t * b * 1.4 + f))})`; c.fillRect(xx, PY + y * .7, 1.5, 1.5); }
    const ay = c.createRadialGradient(PX + 210, PY + 70, 4, PX + 210, PY + 70, 90); ay.addColorStop(0, 'rgba(255,240,200,.25)'); ay.addColorStop(1, 'rgba(255,240,200,0)'); c.fillStyle = ay; c.fillRect(PX + 110, PY - 30, 200, 200);
    hilal(PX + 210, PY + 70, 24, '#fbf0cf', '#0c1228');
    c.fillStyle = '#0a0f20'; c.beginPath(); c.moveTo(PX, PY + PH); for (let x = 0; x <= PW; x += 10) c.lineTo(PX + x, PY + 270 + Math.sin(x / 40) * 8 + (x > 60 && x < 150 ? -18 : 0)); c.lineTo(PX + PW, PY + PH); c.fill();
    c.fillRect(PX + 70, PY + 170, 7, 90); c.beginPath(); c.moveTo(PX + 68, PY + 172); c.lineTo(PX + 73.5, PY + 150); c.lineTo(PX + 79, PY + 172); c.fill(); c.fillRect(PX + 66, PY + 196, 15, 4);
    c.beginPath(); c.arc(PX + 112, PY + 252, 26, Math.PI, 0); c.fill();
    for (let i = 0; i < 6; i++) { c.fillStyle = `rgba(255,200,120,${.5 + .3 * Math.sin(t * .3 + i * 2)})`; c.fillRect(PX + 30 + i * 44, PY + 280 + (i % 2) * 8, 3, 4); }
    c.drawImage(ODA, 0, 0);
    // perdeler (hafif salınım)
    for (const [x0, yon] of [[PX - 34, 1], [PX + PW + 34, -1]]) { const sal = Math.sin(t * .35 + yon) * 6; c.fillStyle = 'rgba(150,120,150,.55)'; c.beginPath(); c.moveTo(x0, PY - 52); c.lineTo(x0 + yon * 70, PY - 52); c.quadraticCurveTo(x0 + yon * (40 + sal), PY + 160, x0 + yon * (62 + sal * 1.6), PY + PH + 10); c.lineTo(x0, PY + PH + 10); c.fill();
      c.strokeStyle = 'rgba(60,40,70,.45)'; c.lineWidth = 2; for (let k = 1; k < 4; k++) { c.beginPath(); c.moveTo(x0 + yon * k * 16, PY - 50); c.quadraticCurveTo(x0 + yon * (k * 11 + sal * .5), PY + 160, x0 + yon * (k * 14 + sal), PY + PH + 8); c.stroke(); } }
    c.fillStyle = '#4a372c'; c.fillRect(PX - 60, PY - 58, PW + 120, 7);
    // ay ışığı zeminde
    c.fillStyle = 'rgba(150,170,230,.07)'; c.beginPath(); c.moveTo(PX + 20, ZEM); c.lineTo(PX + PW - 10, ZEM); c.lineTo(PX + PW + 170, H); c.lineTo(PX + 120, H); c.fill();
    // lamba ışığı (sıcak, nefes gibi)
    const nf = .92 + .08 * Math.sin(t * .5);
    c.save(); c.globalCompositeOperation = 'lighter';
    g = c.createRadialGradient(LX, LY, 6, LX, LY, 430 * nf); g.addColorStop(0, 'rgba(255,190,110,.34)'); g.addColorStop(.35, 'rgba(255,170,90,.12)'); g.addColorStop(1, 'rgba(255,160,80,0)'); c.fillStyle = g; c.fillRect(0, 0, W, H);
    // dönen yansımalar (duvar ve tavan)
    const don = t * .022;
    for (const [a, e, hl, r] of IZ) {
      const aa = a + don, on = Math.cos(aa); if (on < .05) continue;
      const x = LX + Math.sin(aa) * 760, y = LY - 40 - e * 400; if (y > ZEM - 20) continue;
      const al = on * .5 * (y < 330 && x > 620 && x < 1180 ? .8 : 1) * nf;
      if (x > PX - 40 && x < PX + PW + 40 && y > PY - 50) continue; // pencereye düşmesin
      const col = `rgba(255,214,150,${al})`;
      c.fillStyle = `rgba(255,200,130,${al * .25})`; c.beginPath(); c.arc(x, y, r * 2.4, 0, 7); c.fill();
      if (hl) { c.fillStyle = col; c.beginPath(); c.arc(x, y, r * 1.5, 0, 7); c.arc(x + r * .7, y - r * .3, r * 1.25, 0, 7, true); c.fill('evenodd'); }
      else { c.fillStyle = col; yildiz(x, y, r); }
    }
    c.restore();
    // yıldız lambası (kubbe, delikler parlıyor)
    c.fillStyle = '#d99a4a'; c.beginPath(); c.arc(LX, LY + 8, 36, Math.PI, 0); c.fill(); c.fillStyle = '#3e2e24'; c.fillRect(LX - 30, LY + 6, 60, 10);
    g = c.createRadialGradient(LX, LY - 4, 2, LX, LY - 4, 40); g.addColorStop(0, 'rgba(255,240,200,.95)'); g.addColorStop(1, 'rgba(255,190,100,.3)'); c.fillStyle = g; c.beginPath(); c.arc(LX, LY + 8, 33, Math.PI, 0); c.fill();
    c.fillStyle = 'rgba(120,70,30,.55)'; for (let i = 0; i < 9; i++) { const a = Math.PI + (i + .5) / 9 * Math.PI + Math.sin(t * .022) * .3; c.beginPath(); c.arc(LX + Math.cos(a) * 22, LY + 8 + Math.sin(a) * 22, 2.4, 0, 7); c.fill(); }
    // uyuyan çocuk: yorgan nefesle kabarır
    const nefes = Math.sin(t * 2 * Math.PI / 4.6) * .5 + .5;
    c.fillStyle = '#2a1e18'; c.beginPath(); c.ellipse(1128, 424, 26, 21, -.3, 0, 7); c.fill(); // saç
    c.fillStyle = 'rgba(255,190,120,.12)'; c.beginPath(); c.ellipse(1118, 418, 14, 8, -.4, 0, 7); c.fill();
    c.save(); c.beginPath(); c.moveTo(626, 482); c.lineTo(626, 450);
    c.bezierCurveTo(700, 430, 760, 412 - nefes * 3, 860, 404 - nefes * 5); c.bezierCurveTo(960, 396 - nefes * 6, 1040, 400 - nefes * 4, 1100, 420); c.quadraticCurveTo(1122, 432, 1118, 446); c.lineTo(1176, 456); c.lineTo(1176, 498); c.lineTo(626, 498); c.closePath();
    c.clip(); c.drawImage(YOR, 600, 392, 600, 120);
    g = c.createLinearGradient(0, 400, 0, 500); g.addColorStop(0, 'rgba(255,200,140,.12)'); g.addColorStop(1, 'rgba(0,0,0,.45)'); c.fillStyle = g; c.fillRect(600, 390, 600, 120);
    g = c.createLinearGradient(626, 0, 1176, 0); g.addColorStop(0, 'rgba(255,170,90,.18)'); g.addColorStop(1, 'rgba(0,0,0,.2)'); c.fillStyle = g; c.fillRect(600, 390, 600, 120); c.restore();
    c.fillStyle = '#e8e1d0'; c.beginPath(); c.moveTo(1100, 421); c.quadraticCurveTo(1124, 432, 1118, 448); c.lineTo(1108, 448); c.quadraticCurveTo(1112, 432, 1092, 424); c.fill(); // yorgan kenarı
    // genel karartma + köşe gölgesi
    g = c.createRadialGradient(LX + 200, 360, 200, LX + 200, 360, 900); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,.55)'); c.fillStyle = g; c.fillRect(0, 0, W, H);
    if (cfg.kapak) {
      c.textAlign = 'left'; c.lineJoin = 'round';
      for (const l of cfg.thumb.yazi) { c.font = `${l.k ? 'italic ' : ''}${l.w || 800} ${l.b}px ${SERIF}`; c.strokeStyle = 'rgba(8,8,20,.92)'; c.lineWidth = l.b * .16; c.strokeText(l.m, l.x || 470, l.y); c.fillStyle = l.renk || '#ffe2a8'; c.fillText(l.m, l.x || 470, l.y); }
      return;
    }
    // duvara yansıyan dua
    const al = ALT.find(a => t >= a[0] - .3 && t < a[1] + .6);
    if (al) { const fa = Math.min(1, (t - al[0] + .3) / 1, (al[1] + .6 - t) / 1); c.globalAlpha = fa * .92; c.textAlign = 'center'; c.shadowColor = 'rgba(255,170,80,.75)'; c.shadowBlur = 16; c.fillStyle = '#ffe6bd';
      c.font = `600 15px ${SERIF}`; c.fillText(al[2].toLocaleUpperCase('tr').split('').join('\u200a'), 850, 66); yaz(al[3], 850, 112, 700, 27, 160); c.shadowBlur = 0; c.globalAlpha = 1; }
    if (t < 4) { c.fillStyle = `rgba(0,0,0,${1 - t / 4})`; c.fillRect(0, 0, W, H); }
    if (S - t < 5) { c.fillStyle = `rgba(0,0,0,${1 - (S - t) / 5})`; c.fillRect(0, 0, W, H); }
  }
  return { canvas: cv, ciz };
}
