// Miraç: Kudüs gecesi (Kubbetü's-Sahra, Mescid-i Aksâ) → kamera yavaşça yükselir, yedi kat gök (her biri kendi renginde perde), sonda Sidretü'l-Müntehâ'nın ışığı.
// Kimse tasvir edilmez. 1280x720, yumuşak büyütme.
export async function kur(cfg) {
  const W = 1280, H = 720, cv = document.createElement('canvas'); cv.width = W; cv.height = H;
  const c = cv.getContext('2d'), S = cfg.sure;
  let s = 29; const R = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const SERIF = '"Noto Serif", Georgia, serif';
  const ss = (a, b, x) => { const k = Math.max(0, Math.min(1, (x - a) / (b - a))); return k * k * (3 - 2 * k); };
  const KAT = [['Birinci Gök', [80, 200, 210]], ['İkinci Gök', [70, 190, 130]], ['Üçüncü Gök', [90, 130, 230]], ['Dördüncü Gök', [230, 190, 90]], ['Beşinci Gök', [230, 120, 150]], ['Altıncı Gök', [160, 110, 230]], ['Yedinci Gök', [235, 235, 255]]];
  const YUK = H * 1.05; // gök katları arası
  const yeni = (w, h) => { const k = document.createElement('canvas'); k.width = w; k.height = h; return [k, k.getContext('2d')]; };

  // Kudüs (sabit katman)
  const [KUD, k] = yeni(W, 420);
  const gr = k.createLinearGradient(0, 0, 0, 420); gr.addColorStop(0, 'rgba(0,0,0,0)'); gr.addColorStop(1, 'rgba(8,10,24,1)');
  // tepeler
  k.fillStyle = '#141a34'; k.beginPath(); k.moveTo(0, 420); for (let x = 0; x <= W; x += 20) k.lineTo(x, 250 + Math.sin(x / 210) * 24 + Math.sin(x / 61) * 6); k.lineTo(W, 420); k.fill();
  k.fillStyle = '#1b2244'; k.beginPath(); k.moveTo(0, 420); for (let x = 0; x <= W; x += 20) k.lineTo(x, 300 + Math.sin(x / 150 + 2) * 14); k.lineTo(W, 420); k.fill();
  // sur
  k.fillStyle = '#2a2f52'; k.fillRect(0, 330, W, 90); for (let x = 0; x < W; x += 24) k.fillRect(x, 320, 14, 12);
  // evler (pencereler sonra canlı)
  const EVLER = []; for (let i = 0; i < 26; i++) { const x = i * 50 + R() * 20, w = 36 + R() * 30, h = 30 + R() * 40; k.fillStyle = ['#252a4a', '#2c3256', '#222744'][i % 3]; k.fillRect(x, 330 - h, w, h); if (R() < .3) { k.beginPath(); k.arc(x + w / 2, 330 - h, w * .3, Math.PI, 0); k.fill(); } EVLER.push([x + w * .3, 330 - h * .6, R() * 9]); }
  // Kubbetü's-Sahra: sekizgen gövde + altın kubbe
  const SX = 640;
  k.fillStyle = '#26508a'; k.fillRect(SX - 110, 220, 220, 100); k.fillStyle = '#1d3f72'; k.fillRect(SX - 110, 220, 40, 100); k.fillRect(SX + 70, 220, 40, 100);
  for (let i = 0; i < 9; i++) { k.fillStyle = '#0f2346'; k.beginPath(); k.moveTo(SX - 96 + i * 24, 300); k.lineTo(SX - 96 + i * 24, 252); k.arc(SX - 90 + i * 24, 252, 6, Math.PI, 0); k.lineTo(SX - 84 + i * 24, 300); k.fill(); }
  k.fillStyle = '#e8eef8'; k.fillRect(SX - 110, 214, 220, 8); k.fillStyle = '#2a5a98'; k.fillRect(SX - 56, 178, 112, 38);
  const kg = k.createLinearGradient(SX - 70, 0, SX + 70, 0); kg.addColorStop(0, '#a87818'); kg.addColorStop(.45, '#ffe08a'); kg.addColorStop(1, '#8a5e10');
  k.fillStyle = kg; k.beginPath(); k.moveTo(SX - 62, 180); k.bezierCurveTo(SX - 66, 110, SX + 66, 110, SX + 62, 180); k.fill();
  k.fillStyle = '#ffe08a'; k.fillRect(SX - 2, 108, 4, 16); k.beginPath(); k.arc(SX, 104, 5, 0, 7); k.fill();
  // Mescid-i Aksâ (gri kubbe)
  const AX = 1010; k.fillStyle = '#2e3458'; k.fillRect(AX - 120, 260, 240, 70); for (let i = 0; i < 7; i++) { k.fillStyle = '#151a36'; k.beginPath(); k.moveTo(AX - 100 + i * 32, 330); k.lineTo(AX - 100 + i * 32, 290); k.arc(AX - 92 + i * 32, 290, 8, Math.PI, 0); k.lineTo(AX - 84 + i * 32, 330); k.fill(); }
  k.fillStyle = '#7d8aa8'; k.beginPath(); k.moveTo(AX - 40, 262); k.bezierCurveTo(AX - 42, 214, AX + 42, 214, AX + 40, 262); k.fill();
  // servi ve zeytin
  for (const x of [440, 490, 800, 840, 1160, 1200, 230]) { k.fillStyle = '#0c1226'; k.beginPath(); k.ellipse(x, 290, 10, 46, 0, 0, 7); k.fill(); }
  for (const x of [250, 1010, 1220]) { k.fillStyle = '#121a30'; k.beginPath(); k.arc(x, 300, 28, 0, 7); k.arc(x + 22, 306, 22, 0, 7); k.fill(); }
  k.fillStyle = gr; k.fillRect(0, 0, W, 420);

  // yıldızlar (çok katmanlı, uzun dikey alan)
  const BULUTSU = KAT.map(() => Array.from({ length: 3 }, () => [R() * W, (R() - .5) * 300, 250 + R() * 250]));
  const NUR = Array.from({ length: 70 }, () => [R(), R(), .5 + R()]);
  const YIL = Array.from({ length: 2600 }, () => [R() * W, R() * (YUK * 8.5), R() * 6.28, .3 + R() * .7, R() < .04]);
  const PERDE = KAT.map((_, i) => Array.from({ length: 4 }, () => [R() * 6.28, .5 + R(), 60 + R() * 90]));

  function ciz(t) {
    const u = cfg.kapak ? 0.08 : t / S;
    const yuksel = ss(.12, .86, u) * YUK * 7 + ss(.86, .97, u) * YUK * 1.2; // kamera yüksekliği
    // gök rengi: yükseldikçe derinleşir, sonda ışık
    const nur = ss(.86, .99, u);
    let g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, `rgb(${6 + nur * 40},${8 + nur * 40},${22 + nur * 50})`); g.addColorStop(1, `rgb(${16 + nur * 70},${20 + nur * 60},${46 + nur * 60})`); c.fillStyle = g; c.fillRect(0, 0, W, H);
    for (const [x, y, f, b, iri] of YIL) { const yy = H - (y - yuksel * .8) ; if (yy < -4 || yy > H + 4) continue; const a = Math.min(1, b * 1.3) * (.55 + .45 * Math.sin(t * (.6 + b) + f)); c.fillStyle = `rgba(255,248,230,${a})`; c.fillRect(x, yy, iri ? 2.2 : 1.2, iri ? 2.2 : 1.2); }
    // yükselen ışık yolu (merkezde ince nur sütunu)
    const yol = ss(.08, .14, u) * (1 - ss(.95, 1, u));
    if (yol > 0) { g = c.createLinearGradient(W / 2 - 90, 0, W / 2 + 90, 0); g.addColorStop(0, 'rgba(255,240,200,0)'); g.addColorStop(.5, `rgba(255,240,200,${.13 * yol})`); g.addColorStop(1, 'rgba(255,240,200,0)'); c.fillStyle = g; c.fillRect(W / 2 - 90, 0, 180, H); }
    if (yol > 0) for (const [x0, f, h] of NUR) { const yy = H - ((f * H * 1.3 + t * 22 * h + yuksel * .3) % (H * 1.3)), xx = W / 2 + (x0 - .5) * 120 + Math.sin(t * h + f * 9) * 10; c.fillStyle = `rgba(255,240,200,${.5 * yol * (.5 + .5 * Math.sin(t * 2 + f * 7))})`; c.beginPath(); c.arc(xx, yy, 1.6 + h, 0, 7); c.fill(); }
    // gök katları: perde (ışık şeritleri)
    KAT.forEach(([ad, col], i) => {
      const yc = H * .5 - (YUK * (i + 1) - yuksel); if (yc < -H * 1.2 || yc > 2.2 * H) return;
      c.save(); c.globalCompositeOperation = 'lighter';
      for (const [bx, by, br] of BULUTSU[i]) { const bg = c.createRadialGradient(bx, yc + by, 10, bx, yc + by, br); bg.addColorStop(0, `rgba(${col},.09)`); bg.addColorStop(1, `rgba(${col},0)`); c.fillStyle = bg; c.fillRect(bx - br, yc + by - br, br * 2, br * 2); }
      for (const [f, hz, gen] of PERDE[i]) { c.beginPath(); for (let x = -20; x <= W + 20; x += 20) { const y = yc + Math.sin(x / 190 + f + t * .05 * hz) * gen * .4 + Math.sin(x / 70 + t * .1 + f) * 8; x < 0 ? c.moveTo(x, y) : c.lineTo(x, y); }
        for (let x = W + 20; x >= -20; x -= 20) c.lineTo(x, yc + gen + Math.sin(x / 160 + f * 2 + t * .04) * gen * .3);
        const pg = c.createLinearGradient(0, yc - gen, 0, yc + gen * 1.4); pg.addColorStop(0, `rgba(${col},0)`); pg.addColorStop(.5, `rgba(${col},.16)`); pg.addColorStop(1, `rgba(${col},0)`); c.fillStyle = pg; c.fill(); }
      c.restore();
      // kat adı: perdenin üzerinden geçerken
      const a = Math.max(0, 1 - Math.abs(yc - H * .45) / 260); if (a > 0 && !cfg.kapak) { c.globalAlpha = a * .9; c.font = `italic 34px ${SERIF}`; c.textAlign = 'center'; c.fillStyle = `rgb(${col.map(v => Math.min(255, v + 50))})`; c.fillText(ad, W / 2, yc - 40); c.globalAlpha = 1; }
    });
    // Sidretü'l-Müntehâ: ışıktan ağaç
    const sy = H * .78 - (YUK * 8.2 - yuksel);
    if (sy < H * 2) {
      c.save(); c.globalCompositeOperation = 'lighter';
      g = c.createRadialGradient(W / 2, sy - 160, 10, W / 2, sy - 160, 520); g.addColorStop(0, `rgba(255,250,230,${.55})`); g.addColorStop(.4, 'rgba(255,230,180,.18)'); g.addColorStop(1, 'rgba(255,230,180,0)'); c.fillStyle = g; c.fillRect(0, sy - 700, W, 1100);
      c.strokeStyle = 'rgba(255,240,210,.55)'; c.lineCap = 'round';
      const dal = (x, y, a, l, d) => { if (d <= 0) return; const x2 = x + Math.cos(a) * l, y2 = y + Math.sin(a) * l; c.lineWidth = d * 1.6; c.beginPath(); c.moveTo(x, y); c.lineTo(x2, y2); c.stroke(); if (d <= 2) { c.fillStyle = `rgba(255,245,215,${.35 + .25 * Math.sin(t * 1.5 + x2)})`; c.beginPath(); c.arc(x2, y2, 5, 0, 7); c.fill(); } dal(x2, y2, a - .42, l * .76, d - 1); dal(x2, y2, a + .42, l * .76, d - 1); };
      dal(W / 2, sy + 120, -Math.PI / 2, 120, 8);
      c.restore();
    }
    // Kudüs (en altta; yükseldikçe aşağı kayar)
    const ky = H - 420 + yuksel * .9;
    if (ky < H) { c.save(); c.translate(SX, ky + 420); c.scale(1.5, 1.5); c.translate(-SX, -420); c.drawImage(KUD, 0, 0);
      for (const [x, y, f] of EVLER) { const a = .55 + .35 * Math.sin(t * 1.1 + f); c.fillStyle = `rgba(255,200,120,${a})`; c.fillRect(x, y, 4, 6); }
      c.restore();
      const ga = .25 + .08 * Math.sin(t * .7); g = c.createRadialGradient(SX, ky + 200, 10, SX, ky + 200, 300); g.addColorStop(0, `rgba(255,220,130,${ga})`); g.addColorStop(1, 'rgba(255,220,130,0)'); c.globalCompositeOperation = 'lighter'; c.fillStyle = g; c.fillRect(SX - 300, ky - 100, 600, 600); c.globalCompositeOperation = 'source-over'; }
    if (cfg.kapak) {
      c.textAlign = 'left'; c.lineJoin = 'round';
      for (const l of cfg.thumb.yazi) { c.font = `${l.k ? 'italic ' : ''}${l.w || 800} ${l.b}px ${SERIF}`; c.strokeStyle = 'rgba(6,8,22,.9)'; c.lineWidth = l.b * .16; c.strokeText(l.m, l.x || 60, l.y); c.fillStyle = l.renk || '#ffe9b0'; c.fillText(l.m, l.x || 60, l.y); }
      return;
    }
    if (t < 4) { c.fillStyle = `rgba(0,0,0,${1 - t / 4})`; c.fillRect(0, 0, W, H); }
    if (S - t < 5) { c.fillStyle = `rgba(0,0,0,${1 - (S - t) / 5})`; c.fillRect(0, 0, W, H); }
  }
  return { canvas: cv, ciz };
}
