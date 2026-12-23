// Mürekkep + suluboya: krem kâğıt, suluboya lekeleri, mürekkep çizgi. Her bölümün resmi kâğıda yayılarak belirir.
// Etiketler: giris/son (ney + kubbe), papagan (kafes, Hint ormanı), bakkal (raf, şişeler), karinca (kâğıt, kalem, karıncalar).
export async function kur(cfg) {
  const W = 1280, H = 720, cv = document.createElement('canvas'); cv.width = W; cv.height = H;
  const c = cv.getContext('2d'), S = cfg.sure, ALT = (cfg.tilavet && cfg.tilavet.altyazi) || [];
  let s = 21; const R = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const SERIF = '"Noto Serif", Georgia, serif', MUR = 'rgba(40,30,28,.88)';
  const ss = (a, b, x) => { const k = Math.max(0, Math.min(1, (x - a) / (b - a))); return k * k * (3 - 2 * k); };
  const yeni = () => { const k = document.createElement('canvas'); k.width = W; k.height = H; return [k, k.getContext('2d')]; };
  // kâğıt
  const [KAGIT, kg] = yeni(); kg.fillStyle = '#f1e8d4'; kg.fillRect(0, 0, W, H);
  for (let i = 0; i < 30000; i++) { kg.fillStyle = `rgba(${R() < .5 ? '255,255,250' : '120,100,70'},${R() * .05})`; kg.fillRect(R() * W, R() * H, 1 + R() * 2, 1 + R() * 2); }
  let gg = kg.createRadialGradient(W / 2, H / 2, 300, W / 2, H / 2, 800); gg.addColorStop(0, 'rgba(0,0,0,0)'); gg.addColorStop(1, 'rgba(110,80,40,.28)'); kg.fillStyle = gg; kg.fillRect(0, 0, W, H);

  function leke(g, x, y, rx, ry, renk, kat = 7) { // suluboya: üst üste düzensiz yarı saydam katmanlar, kenarda koyulaşma
    g.save(); g.globalCompositeOperation = 'multiply';
    for (let k = 0; k < kat; k++) {
      g.fillStyle = renk.replace('A', (0.05 + R() * .05).toFixed(3)); g.beginPath();
      for (let a = 0; a <= 44; a++) { const q = a / 44 * Math.PI * 2, r = 1 + (R() - .5) * .2 + .12 * Math.sin(q * 3 + k); g.lineTo(x + Math.cos(q) * rx * r * (1 - k * .05), y + Math.sin(q) * ry * r * (1 - k * .05)); }
      g.closePath(); g.fill(); g.strokeStyle = renk.replace('A', '.06'); g.lineWidth = 2; g.stroke();
    }
    g.restore();
  }
  function cizgi(g, pts, w = 2.2) { g.strokeStyle = MUR; g.lineWidth = w; g.lineCap = 'round'; g.lineJoin = 'round'; g.beginPath(); pts.forEach(([x, y], i) => { const jx = (R() - .5) * .8, jy = (R() - .5) * .8; i ? g.lineTo(x + jx, y + jy) : g.moveTo(x, y); }); g.stroke(); }
  function dal(g, x, y, a, l, d) { if (d <= 0) return; const x2 = x + Math.cos(a) * l, y2 = y + Math.sin(a) * l; cizgi(g, [[x, y], [(x + x2) / 2 + (R() - .5) * 8, (y + y2) / 2 + (R() - .5) * 8], [x2, y2]], d * .9); if (d < 3) for (let i = 0; i < 3; i++) leke(g, x2 + (R() - .5) * 30, y2 + (R() - .5) * 20, 18, 10, 'rgba(70,130,80,A)', 3); dal(g, x2, y2, a - .5 + R() * .3, l * .72, d - 1); dal(g, x2, y2, a + .4 + R() * .3, l * .7, d - 1); }
  function kafes(g, x, y, acik) { cizgi(g, [[x, y - 220], [x, y - 170]], 2); g.strokeStyle = 'rgba(160,110,40,.9)'; g.lineWidth = 2.4; g.beginPath(); g.arc(x, y - 100, 70, Math.PI, 0); g.lineTo(x + 70, y); g.lineTo(x - 70, y); g.closePath(); g.stroke();
    for (let i = -5; i <= 5; i++) { if (acik && i >= 1 && i <= 3) continue; g.beginPath(); g.moveTo(x + i * 12.5, y - 100 - Math.sqrt(4900 - (i * 12.5) ** 2)); g.lineTo(x + i * 12.5, y); g.stroke(); }
    leke(g, x, y + 6, 80, 12, 'rgba(150,100,50,A)', 4); }
  function papagan(g, x, y, k, kel) { g.save(); g.translate(x, y); g.scale(k, k); leke(g, 0, 0, 24, 36, 'rgba(60,150,70,A)', 6); leke(g, 4, -40, 16, 15, kel ? 'rgba(220,180,150,A)' : 'rgba(80,170,80,A)', 5); leke(g, -6, 30, 8, 30, 'rgba(40,110,120,A)', 4);
    cizgi(g, [[-18, -30], [-24, 0], [-14, 30], [4, 34], [18, 10], [20, -26], [10, -52], [-8, -50], [-18, -30]], 1.8); cizgi(g, [[18, -44], [30, -36], [20, -30]], 2); g.fillStyle = MUR; g.beginPath(); g.arc(10, -44, 2.4, 0, 7); g.fill(); g.restore(); }
  function sise(g, x, y, h, renk) { leke(g, x, y - h * .35, 16, h * .32, renk, 5); cizgi(g, [[x - 14, y], [x - 16, y - h * .6], [x - 6, y - h * .75], [x - 6, y - h], [x + 6, y - h], [x + 6, y - h * .75], [x + 16, y - h * .6], [x + 14, y], [x - 14, y]], 1.6); }

  // bölüm resimleri (sabit)
  const RES = {};
  function resim(e) {
    if (RES[e]) return RES[e]; const [k, g] = yeni(); s = 100 + e.length * 13;
    if (e === 'giris' || e === 'son') {
      leke(g, 640, 300, 420, 160, e === 'son' ? 'rgba(40,60,120,A)' : 'rgba(220,150,80,A)', 9);
      cizgi(g, [[330, 420], [420, 420], [420, 340], [470, 300], [520, 340], [520, 420], [600, 420], [600, 300], [640, 230], [680, 300], [680, 420], [950, 420]], 2.2); // kubbe/kümbet silueti
      leke(g, 640, 280, 40, 50, 'rgba(60,140,110,A)', 6);
      cizgi(g, [[640, 230], [640, 200]], 2); g.fillStyle = MUR; g.beginPath(); g.arc(640, 196, 4, 0, 7); g.fill();
      // ney
      g.save(); g.translate(640, 560); g.rotate(-.08); leke(g, 0, 0, 330, 14, 'rgba(190,150,80,A)', 5); cizgi(g, [[-330, -9], [330, -9]], 1.6); cizgi(g, [[-330, 9], [330, 9]], 1.6);
      for (const x of [-120, -80, -40, 0, 40, 80]) { g.fillStyle = MUR; g.beginPath(); g.ellipse(x, 0, 4, 3, 0, 0, 7); g.fill(); } for (const x of [-250, -150, 150, 250]) cizgi(g, [[x, -12], [x, 12]], 1.2); g.restore();
    } else if (e === 'papagan') {
      leke(g, 940, 300, 340, 260, 'rgba(90,150,90,A)', 9); leke(g, 1100, 200, 200, 150, 'rgba(70,120,90,A)', 6);
      dal(g, 1280, 520, -2.4, 150, 6); dal(g, 760, 700, -1.3, 130, 6);
      for (const [x, y] of [[880, 250], [1040, 190], [1160, 330]]) papagan(g, x, y, .8, false);
      leke(g, 300, 380, 200, 220, 'rgba(210,170,90,A)', 6);
    } else if (e === 'bakkal') {
      leke(g, 640, 320, 520, 250, 'rgba(170,120,70,A)', 8);
      for (const y of [200, 340, 480]) { leke(g, 640, y + 6, 430, 10, 'rgba(110,70,40,A)', 5); cizgi(g, [[210, y], [1070, y]], 2.4); }
      const R2 = ['rgba(200,80,110,A)', 'rgba(220,170,60,A)', 'rgba(90,140,200,A)', 'rgba(150,90,170,A)'];
      for (let r = 0; r < 3; r++) for (let i = 0; i < 9; i++) if (!(r === 1 && i === 6)) sise(g, 260 + i * 90 + (r % 2) * 30, [200, 340, 480][r] - 2, 70 + (i % 3) * 12, R2[(i + r) % 4]);
      leke(g, 860, 520, 150, 30, 'rgba(200,80,110,A)', 6); // dökülen gül yağı
      cizgi(g, [[810, 505], [840, 512], [880, 500]], 1.2);
    } else if (e === 'karinca') {
      g.save(); g.translate(640, 380); g.rotate(-.04); leke(g, 0, 0, 470, 270, 'rgba(230,220,190,A)', 4); g.fillStyle = 'rgba(250,245,232,.85)'; g.fillRect(-420, -250, 840, 500); cizgi(g, [[-420, -250], [420, -250], [420, 250], [-420, 250], [-420, -250]], 1.4); g.restore();
    }
    return (RES[e] = k);
  }

  const BOL = []; for (const a of ALT) if (!BOL.length || BOL[BOL.length - 1].e !== a[2]) BOL.push({ e: a[2], t0: a[0] }); BOL.forEach((b, i) => { b.t1 = BOL[i + 1] ? BOL[i + 1].t0 : S; });
  const YAZI = 'Bişnev in ney çün hikâyet mî küned'; // ilk beyit (Farsça okunuş)

  function hareket(e, p, t) {
    if (e === 'papagan') { // kafes: son üçte birde açık, kuş dala uçmuş
      const acik = p > .7; c.save(); kafes(c, 300, 520, acik); c.restore();
      if (!acik) { s = 7; papagan(c, 300 + Math.sin(t * .8) * 6, 455 + Math.abs(Math.sin(t * 1.6)) * -4, 1.25, false); }
      else { const u = ss(.7, .78, p); s = 7; papagan(c, 300 + u * 560, 455 - u * 315 + Math.sin(t * 2) * 3 * u, 1.25, false); }
    } else if (e === 'bakkal') { s = 8; const kel = p > .3; papagan(c, 880, 410 + Math.sin(t * .6) * 2, 1.4, kel); }
    else if (e === 'karinca') { // kalem yazıyor, karıncalar yürüyor
      const yz = (t * 18) % 1400, x0 = 300;
      c.save(); c.translate(640, 380); c.rotate(-.04); c.translate(-640, -380);
      c.font = `italic 40px ${SERIF}`; c.fillStyle = MUR; c.textAlign = 'left';
      const satir = cfg.kalemSatir || ['Bismillâhirrahmânirrahîm', YAZI, 'Mesnevî-i Şerîf'];
      satir.forEach((m, i) => { const bas = i * 420, n = Math.max(0, Math.min(m.length, Math.floor((yz - bas) / 12))); if (n > 0) c.fillText(m.slice(0, n), x0, 260 + i * 90); });
      const ai = Math.min(2, Math.floor(yz / 420)), am = satir[ai], an = Math.max(0, Math.min(am.length, Math.floor((yz - ai * 420) / 12))), px = x0 + c.measureText(am.slice(0, an)).width, py = 260 + ai * 90;
      c.save(); c.translate(px + 4, py - 8); c.rotate(-.7); c.fillStyle = 'rgba(120,80,40,.95)'; c.fillRect(0, -5, 190, 10); c.beginPath(); c.moveTo(0, -5); c.lineTo(-18, 0); c.lineTo(0, 5); c.fill(); c.restore();
      for (let i = 0; i < 6; i++) { const q = (t * .02 + i * .13) % 1, ax = 260 + q * 760, ay = 520 + Math.sin(q * 20 + i) * 10 - i * 4; c.save(); c.translate(ax, ay); c.scale(1.7, 1.7); c.rotate(Math.cos(q * 20 + i) * .3); c.fillStyle = MUR; for (const [dx, r] of [[-7, 3.4], [0, 2.6], [7, 3]]) { c.beginPath(); c.arc(dx, 0, r, 0, 7); c.fill(); } c.strokeStyle = MUR; c.lineWidth = 1; for (const dx of [-3, 0, 3]) for (const yy of [-1, 1]) { c.beginPath(); c.moveTo(dx, 0); c.lineTo(dx + Math.sin(t * 14 + i + dx) * 2, yy * 6); c.stroke(); } c.restore(); }
      c.restore();
    } else if (e === 'giris' || e === 'son') { // neyden yükselen nefes (ince mürekkep kıvrımları)
      c.strokeStyle = 'rgba(40,30,28,.25)'; c.lineWidth = 1.2; for (let i = 0; i < 4; i++) { const q = (t * .05 + i / 4) % 1; c.beginPath(); for (let k = 0; k <= 20; k++) { const u = k / 20; c.lineTo(970 + u * 90 + q * 60, 540 - u * 60 - q * 120 + Math.sin(u * 8 + t + i) * 8); } c.globalAlpha = 1 - q; c.stroke(); c.globalAlpha = 1; }
      if (e === 'son') { c.fillStyle = 'rgba(250,240,200,.9)'; c.beginPath(); c.arc(1000, 140, 34, 0, 7); c.fill(); c.fillStyle = 'rgba(40,60,120,.25)'; c.beginPath(); c.arc(1016, 130, 32, 0, 7); c.fill(); }
    }
  }

  function bolum(e, p, t, k) { // k: belirme (0..1) -> kâğıda yayılma maskesi
    const RS = resim(e);
    if (k < 1) { c.save(); c.beginPath(); const r = k * 900; for (let a = 0; a <= 40; a++) { const q = a / 40 * Math.PI * 2, rr = r * (1 + .12 * Math.sin(q * 5 + e.length) + .06 * Math.sin(q * 11)); c.lineTo(640 + Math.cos(q) * rr, 360 + Math.sin(q) * rr * .7); } c.clip(); }
    c.drawImage(RS, 0, 0); hareket(e, p, t);
    if (k < 1) c.restore();
  }

  function ciz(t) {
    c.drawImage(KAGIT, 0, 0);
    if (cfg.kapak) {
      const k = cfg.thumb; bolum(k.e || 'papagan', k.p ?? .5, 20, 1);
      c.textAlign = k.hiza || 'left'; c.lineJoin = 'round';
      for (const l of k.yazi) { c.font = `${l.k ? 'italic ' : ''}${l.w || 800} ${l.b}px ${SERIF}`; c.strokeStyle = '#f6eedc'; c.lineWidth = l.b * .2; c.strokeText(l.m, l.x || 640, l.y); c.fillStyle = l.renk || '#2a1e18'; c.fillText(l.m, l.x || 640, l.y); }
      return;
    }
    const i = Math.max(0, BOL.findIndex(b => t >= b.t0 && t < b.t1)), b = BOL[i] || { e: 'giris', t0: 0, t1: S }, p = (t - b.t0) / (b.t1 - b.t0);
    if (i > 0 && t - b.t0 < 6) { c.save(); c.globalAlpha = 1 - ss(2, 6, t - b.t0); bolum(BOL[i - 1].e, 1, t, 1); c.restore(); }
    bolum(b.e, p, t, ss(0, 6, t - b.t0) * (i === 0 ? 1 : 1) + (i === 0 && t < 1 ? 0 : 0));
    const bas = (cfg.basliklar || {})[b.e]; if (bas) { const k = t - b.t0, a = Math.min(1, k / 2) * Math.min(1, Math.max(0, (12 - k) / 2)); if (a > 0) { c.globalAlpha = a; c.font = `italic 600 40px ${SERIF}`; c.textAlign = 'center'; c.fillStyle = '#3a2a22'; c.fillText(bas, W / 2, 80); c.globalAlpha = 1; } }
    if (S - t < 4) { c.fillStyle = `rgba(241,232,212,${1 - (S - t) / 4})`; c.fillRect(0, 0, W, H); }
  }
  return { canvas: cv, ciz };
}
