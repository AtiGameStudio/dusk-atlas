// Yıldız atlası: çöl gecesi, her bölümde gökte o kıssanın takımyıldızı çizilir (Âdem → ağaç, Yûnus → balık, Süleymân → karınca...).
// Kimse tasvir edilmez. Metin gökyüzü atlası gibi sahnenin içinde. cfg.bolumler [[t,ad]], cfg.tilavet.altyazi. 1280x720, yumuşak büyütme.
export async function kur(cfg) {
  const W = 1280, H = 720, cv = document.createElement('canvas'); cv.width = W; cv.height = H;
  const c = cv.getContext('2d'), S = cfg.sure, ALT = (cfg.tilavet && cfg.tilavet.altyazi) || [];
  let s = 71; const R = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const SERIF = '"Noto Serif", Georgia, serif';
  const ss = (a, b, x) => { const k = Math.max(0, Math.min(1, (x - a) / (b - a))); return k * k * (3 - 2 * k); };
  const yeni = (w, h) => { const k = document.createElement('canvas'); k.width = w; k.height = h; return [k, k.getContext('2d')]; };
  const P = (...a) => { const r = []; for (let i = 0; i < a.length; i += 2) r.push([a[i], a[i + 1]]); return r; };
  // takımyıldızlar: [ad, alt ad, çizgiler]
  const TY = {
    adem: ['HZ. ÂDEM', 'Cennet Ağacı', [P(0, 1, 0, .1, 0, -.15), P(0, .1, -.6, -.3), P(0, .1, .6, -.35), P(0, -.15, -.2, -.8), P(0, -.15, .25, -.75), P(-.6, -.3, -.75, -.62, -.2, -.8, .25, -.75, .72, -.62, .6, -.35)]],
    yunus: ['HZ. YÛNUS', 'Balık', [P(-1, 0, -.6, -.35, 0, -.45, .55, -.3, .8, -.05, 1.05, -.4), P(.8, -.05, 1.05, .25), P(.8, -.05, .5, .25, -.2, .35, -.7, .25, -1, 0), P(-.62, -.12), P(-.45, -.42, -.52, -.8), P(-.45, -.42, -.3, -.78)]],
    eyyub: ['HZ. EYYÛB', 'Şifa Pınarı', [P(-1, .6, 1, .6), P(0, .6, 0, -.25), P(0, -.25, -.4, -.65, -.72, -.25, -.82, .3), P(0, -.25, .4, -.65, .72, -.25, .82, .3), P(0, -.25, -.12, -.85), P(0, -.25, .12, -.85)]],
    musa: ['HZ. MÛSÂ', 'Asâ ve Deniz', [P(-.15, 1, .1, -.85, .3, -.95, .38, -.75), P(-1.1, .25, -.82, .05, -.55, .25, -.32, .05), P(.32, .05, .55, .25, .82, .05, 1.1, .25), P(-1.1, .6, -.8, .42, -.5, .6), P(.5, .6, .8, .42, 1.1, .6)]],
    ibrahim: ['HZ. İBRÂHİM', 'Kâbe', [P(-.55, -.2, .3, -.2, .3, .7, -.55, .7, -.55, -.2), P(-.55, -.2, -.22, -.52, .62, -.52, .3, -.2), P(.62, -.52, .62, .4, .3, .7), P(-.55, .06, .3, .06, .62, -.24)]],
    suleyman: ['HZ. SÜLEYMÂN', 'Karınca', [P(-.95, -.05, -.72, -.22, -.55, -.05, -.72, .12, -.95, -.05), P(-.55, -.05, -.38, -.16, -.15, -.05, -.38, .08, -.55, -.05), P(-.15, -.05, .22, -.26, .72, -.15, .88, .05, .5, .26, .05, .16, -.15, -.05), P(-.4, .04, -.62, .5, -.78, .58), P(-.3, .06, -.22, .55, -.3, .7), P(-.2, .04, .12, .48, .2, .66), P(-.88, -.18, -1.05, -.52, -1.25, -.58), P(-.8, -.2, -.85, -.6, -.7, -.78)]],
    kandil: ['RABBENÂ ÂTİNÂ', 'Kandil', [P(0, -1, 0, -.58), P(-.52, -.3, 0, -.58, .52, -.3, .36, .3, 0, .52, -.36, .3, -.52, -.3), P(0, .08, -.09, -.13, 0, -.32, .09, -.13, 0, .08), P(0, .52, 0, .85)]]
  };
  if (cfg.tyAd) for (const k in cfg.tyAd) if (TY[k]) { TY[k][0] = cfg.tyAd[k][0]; TY[k][1] = cfg.tyAd[k][1]; }
  const SIRA = ['adem', 'yunus', 'eyyub', 'musa', 'ibrahim', 'suleyman', 'kandil'];
  const YER = {}; SIRA.forEach((k, i) => YER[k] = [700 + i * 640, 265 + (i % 2 ? 25 : -10), i % 2 ? 170 : 185]);
  const DW = 700 + SIRA.length * 640 + 700;
  const BOL = (cfg.bolumler || [[0, 'giris']]).slice().sort((a, b) => a[0] - b[0]);
  const bolum = t => { let r = BOL[0], j = 0; BOL.forEach((b, i) => { if (t >= b[0]) { r = b; j = i; } }); return [r, BOL[j + 1] ? BOL[j + 1][0] : S]; };
  const basla = k => { const b = BOL.find(b => b[1] === k); return b ? b[0] : Infinity; };

  // statik gök: yıldız tozu + samanyolu (geniş)
  const [GOK, g0] = yeni(DW, 520);
  for (let i = 0; i < 9000; i++) { const x = R() * DW, y = R() * 520, a = .12 + R() * .45; g0.fillStyle = `rgba(230,235,255,${a})`; g0.fillRect(x, y, R() < .1 ? 1.6 : 1, R() < .1 ? 1.6 : 1); }
  for (let i = 0; i < 26000; i++) { const u = R(), x = u * DW, y = 420 - u * 300 + (R() + R() + R() - 1.5) * 90 + Math.sin(u * 9) * 30; g0.fillStyle = `rgba(${200 + R() * 55},${200 + R() * 40},255,${.05 + R() * .22})`; g0.fillRect(x, y, 1, 1); }
  g0.globalCompositeOperation = 'lighter';
  for (let i = 0; i < 90; i++) { const u = R(), x = u * DW, y = 420 - u * 300 + (R() - .5) * 80, r = 60 + R() * 120, gr = g0.createRadialGradient(x, y, 0, x, y, r); const col = R() < .3 ? '170,140,220' : '120,150,230'; gr.addColorStop(0, `rgba(${col},.06)`); gr.addColorStop(1, `rgba(${col},0)`); g0.fillStyle = gr; g0.fillRect(x - r, y - r, r * 2, r * 2); }
  const PARLAK = Array.from({ length: 260 }, () => [R() * DW, R() * 470, R() * 6.28, .5 + R() * .5, ['255,244,220', '210,225,255', '255,220,190'][(R() * 3) | 0]]);
  // takımyıldız yıldızları (köşe noktaları, tekrarsız)
  const NOK = {}; for (const k of SIRA) { const set = new Map(); for (const l of TY[k][2]) for (const [x, y] of l) set.set(x + ',' + y, [x, y, .6 + R() * .7, R() * 6.28]); NOK[k] = [...set.values()]; }

  // kum tepeleri (3 katman, paralaks)
  const tepe = (x, k) => [485 + Math.sin(x / 340 + k) * 26 + Math.sin(x / 113 + k * 3) * 9, 540 + Math.sin(x / 260 + k * 2) * 26 + Math.sin(x / 90 + k) * 6, 610 + Math.sin(x / 420 + k) * 30 + Math.sin(x / 150) * 9][k];
  const KAT = [['#141a33', .18], ['#10152a', .3], ['#0a0e1d', .45]];
  const CADIR = 1050; // en ön katmanda dünya x'i
  const DUMAN = Array.from({ length: 16 }, () => [R(), R()]);

  function cizgi(k, ox, oy, sc, ilerleme, a) {
    const ls = TY[k][2]; let top = 0; ls.forEach(l => { for (let i = 1; i < l.length; i++) top += Math.hypot(l[i][0] - l[i - 1][0], l[i][1] - l[i - 1][1]); });
    let kalan = ilerleme * top; c.strokeStyle = `rgba(205,220,255,${.62 * a})`; c.lineWidth = 1.8;
    for (const l of ls) for (let i = 1; i < l.length && kalan > 0; i++) {
      const [x1, y1] = l[i - 1], [x2, y2] = l[i], d = Math.hypot(x2 - x1, y2 - y1), f = Math.min(1, kalan / d); kalan -= d;
      c.beginPath(); c.moveTo(ox + x1 * sc, oy + y1 * sc); c.lineTo(ox + (x1 + (x2 - x1) * f) * sc, oy + (y1 + (y2 - y1) * f) * sc); c.stroke();
    }
  }
  function yaz(m, x, y, en, boy) {
    const kel = m.split(' '), sat = []; let cur = ''; c.font = `italic ${boy}px ${SERIF}`;
    for (const w of kel) { const d = cur ? cur + ' ' + w : w; if (c.measureText(d).width > en && cur) { sat.push(cur); cur = w; } else cur = d; } if (cur) sat.push(cur);
    const y0 = y - (sat.length - 1) * boy * 1.32; sat.forEach((l, i) => c.fillText(l, x, y0 + i * boy * 1.32)); return y0;
  }

  function ciz(t) {
    if (cfg.kapak) t = cfg.thumb.t || 150;
    const [[b0, ad], b1] = bolum(t);
    // kamera: etkin takımyıldızına yavaşça kayar; sonda atlas boyunca geri gezinir
    const hedef = k => YER[k] ? YER[k][0] : 380;
    let kx; const son = BOL.find(b => b[1] === 'son');
    if (son && t >= son[0]) { const u = ss(son[0], S - 20, t); kx = hedef('kandil') + (hedef('adem') - hedef('kandil')) * u; }
    else { let onc = 380, sonr = 380; BOL.forEach(b => { if (b[0] <= t) { onc = sonr; sonr = hedef(b[1]); } }); const bb = BOL.filter(b => b[0] <= t).pop(); kx = onc + (sonr - onc) * ss(bb[0], bb[0] + 14, t); }
    kx += Math.sin(t / 37) * 14; const sol = kx - W / 2;
    // gök
    let g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#05070f'); g.addColorStop(.55, '#0c1330'); g.addColorStop(.8, '#1d2347'); g.addColorStop(1, '#2a2a4a'); c.fillStyle = g; c.fillRect(0, 0, W, H);
    c.drawImage(GOK, -sol, 0);
    for (const [x, y, f, b, col] of PARLAK) { const xx = x - sol; if (xx < -4 || xx > W + 4) continue; const a = b * (.6 + .4 * Math.sin(t * (.5 + b) + f)); c.fillStyle = `rgba(${col},${a})`; c.fillRect(xx - .8, y - .8, 1.8, 1.8); }
    // ufuk ışığı
    g = c.createLinearGradient(0, 380, 0, 520); g.addColorStop(0, 'rgba(90,70,120,0)'); g.addColorStop(1, 'rgba(120,90,130,.25)'); c.fillStyle = g; c.fillRect(0, 380, W, 140);
    // kayan yıldız (nadir, yumuşak)
    const kp = 53, ki = Math.floor(t / kp), kf = (t - ki * kp) / 1.6; if (kf < 1 && !cfg.kapak) { s = 1000 + ki * 7; R(); const x0 = R() * W, y0 = 40 + R() * 160; c.strokeStyle = `rgba(255,250,235,${.5 * Math.sin(kf * Math.PI)})`; c.lineWidth = 1.2; c.beginPath(); c.moveTo(x0 + kf * 220, y0 + kf * 90); c.lineTo(x0 + kf * 220 - 60, y0 + kf * 90 - 25); c.stroke(); }
    // takımyıldızları
    for (const k of SIRA) {
      const [wx, wy, sc] = YER[k], ox = wx - sol; if (ox < -300 || ox > W + 300) continue;
      const bs = basla(k); const il = cfg.kapak ? 1 : ss(bs + 2, bs + 40, t); const aktif = ad === k || cfg.kapak;
      const a = il <= 0 ? 0 : aktif ? 1 : .55;
      // yıldızlar (hep görünür, aktifken daha parlak)
      for (const [x, y, b, f] of NOK[k]) { const parl = (.35 + .65 * il * (aktif ? 1 : .7)) * (.75 + .25 * Math.sin(t * 1.3 * b + f)); const xx = ox + x * sc, yy = wy + y * sc;
        g = c.createRadialGradient(xx, yy, 0, xx, yy, 9); g.addColorStop(0, `rgba(255,246,225,${.5 * parl})`); g.addColorStop(1, 'rgba(255,246,225,0)'); c.fillStyle = g; c.fillRect(xx - 9, yy - 9, 18, 18);
        c.fillStyle = `rgba(255,250,240,${parl})`; c.beginPath(); c.arc(xx, yy, 1.4 + b, 0, 7); c.fill(); }
      if (a > 0) { cizgi(k, ox, wy, sc, il, a);
        c.globalAlpha = cfg.kapak ? 0 : a * il; c.textAlign = 'center'; c.fillStyle = '#e9d6a0'; c.font = `600 19px ${SERIF}`; c.fillText(TY[k][0].split('').join('\u200a'), ox, wy - sc * 1.05 - 30); c.font = `italic 16px ${SERIF}`; c.fillStyle = 'rgba(200,210,240,.8)'; c.fillText(TY[k][1], ox, wy - sc * 1.05 - 10); c.globalAlpha = 1; }
    }
    // kum tepeleri + çadır
    KAT.forEach(([col, p], k) => {
      const o = kx * p; c.fillStyle = col; c.beginPath(); c.moveTo(0, H); for (let x = 0; x <= W; x += 16) c.lineTo(x, tepe(x + o, k)); c.lineTo(W, H); c.fill();
      c.strokeStyle = `rgba(150,160,210,${.1 + k * .03})`; c.lineWidth = 1.2; c.beginPath(); for (let x = 0; x <= W; x += 16) { const y = tepe(x + o, k); x ? c.lineTo(x, y) : c.moveTo(x, y); } c.stroke();
      if (k === 2) {
        const cx = CADIR - o; if (cx > -200 && cx < W + 200) { const cy = tepe(CADIR, 2) + 4;
          // ateş ışığı
          const ates = cfg.fener ? .8 : .75 + .15 * Math.sin(t * 7) + .1 * Math.sin(t * 13.3);
          g = c.createRadialGradient(cx + 95, cy - 6, 2, cx + 95, cy - 6, 150 * ates); g.addColorStop(0, 'rgba(255,170,80,.42)'); g.addColorStop(1, 'rgba(255,140,60,0)'); c.fillStyle = g; c.fillRect(cx - 80, cy - 160, 340, 260);
          c.fillStyle = '#05070f'; c.beginPath(); c.moveTo(cx - 70, cy); c.lineTo(cx - 20, cy - 58); c.lineTo(cx + 40, cy - 62); c.lineTo(cx + 70, cy); c.fill();
          c.fillStyle = `rgba(255,170,90,${.55 * ates})`; c.beginPath(); c.moveTo(cx - 6, cy); c.lineTo(cx + 6, cy - 34); c.lineTo(cx + 22, cy); c.fill();
          if (cfg.fener) { c.fillStyle = '#05070f'; c.fillRect(cx + 88, cy - 20, 14, 20); c.fillRect(cx + 91, cy - 25, 8, 5); c.fillStyle = 'rgba(255,205,120,.95)'; c.fillRect(cx + 91, cy - 16, 8, 11); return; } // ateş yerine fener
          c.fillStyle = `rgba(255,${180 + 40 * Math.sin(t * 9)},90,.95)`; c.beginPath(); c.moveTo(cx + 88, cy); c.quadraticCurveTo(cx + 95 + Math.sin(t * 6) * 3, cy - 22 * ates, cx + 102, cy); c.fill();
          c.fillStyle = '#05070f'; c.fillRect(cx + 82, cy - 2, 26, 4);
          for (const [f, v] of DUMAN) { const u = (t * .05 * (.6 + v) + f) % 1; c.fillStyle = `rgba(150,150,170,${.12 * (1 - u)})`; c.beginPath(); c.arc(cx + 95 + Math.sin(u * 6 + f * 9) * 14 * u + u * 30, cy - 20 - u * 120, 4 + u * 14, 0, 7); c.fill(); }
        }
      }
    });
    if (cfg.kapak) {
      c.textAlign = 'left'; c.lineJoin = 'round';
      for (const l of cfg.thumb.yazi) { c.font = `${l.k ? 'italic ' : ''}${l.w || 800} ${l.b}px ${SERIF}`; c.strokeStyle = 'rgba(4,6,16,.92)'; c.lineWidth = l.b * .16; c.strokeText(l.m, l.x || 60, l.y); c.fillStyle = l.renk || '#ffe9b0'; c.fillText(l.m, l.x || 60, l.y); }
      return;
    }
    // atlas yazısı: o anki satır, kum tepesinin üstünde
    const al = ALT.find(a => t >= a[0] - .3 && t < a[1] + .6);
    if (al) { const fa = Math.min(1, (t - al[0] + .3) / .8, (al[1] + .6 - t) / .8); c.globalAlpha = fa; c.textAlign = 'center'; c.shadowColor = 'rgba(0,0,0,.9)'; c.shadowBlur = 10; c.fillStyle = '#f3ead2'; const yu = yaz(al[3], W / 2, H - 46, 980, 27);
      c.font = `600 15px ${SERIF}`; c.fillStyle = '#c9b27a'; c.shadowBlur = 0; c.fillText(al[2].toLocaleUpperCase('tr').split('').join('\u200a'), W / 2, yu - 38); c.globalAlpha = 1; }
    if (t < 4) { c.fillStyle = `rgba(0,0,0,${1 - t / 4})`; c.fillRect(0, 0, W, H); }
    if (S - t < 5) { c.fillStyle = `rgba(0,0,0,${1 - (S - t) / 5})`; c.fillRect(0, 0, W, H); }
  }
  return { canvas: cv, ciz };
}
