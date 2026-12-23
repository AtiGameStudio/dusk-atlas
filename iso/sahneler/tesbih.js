// Tesbihat: gece masasında 3B kehribar tesbih; her zikirde bir tane kayar (gerçek sayım), sağda Arapça + okunuş + anlam + sayaç.
// İnsan yok. cfg.tilavet.altyazi: etiket z1..z5 = sayılan zikirler, diğerleri anlatım (sahnede yazı olarak). 1280x720, yumuşak büyütme.
export async function kur(cfg) {
  const W = 1280, H = 720, cv = document.createElement('canvas'); cv.width = W; cv.height = H;
  const c = cv.getContext('2d'), S = cfg.sure, ALT = (cfg.tilavet && cfg.tilavet.altyazi) || [];
  let sd = 19; const R = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
  const SERIF = '"Noto Serif", Georgia, serif', AR = '"Noto Naskh Arabic", "Noto Sans Arabic", "Traditional Arabic", serif';
  const ss = (a, b, x) => { const k = Math.max(0, Math.min(1, (x - a) / (b - a))); return k * k * (3 - 2 * k); };
  const Z = {
    z1: ['سبحان الله', 'Sübhânallah', "Allah'ı her türlü eksiklikten tenzih ederim", 33, "Hz. Fâtıma'nın Tesbihi"],
    z2: ['الحمد لله', 'Elhamdülillah', "Hamd, yalnızca Allah'a mahsustur", 33, "Hz. Fâtıma'nın Tesbihi"],
    z3: ['الله أكبر', 'Allâhu ekber', 'Allah en büyüktür', 34, "Hz. Fâtıma'nın Tesbihi"],
    z4: ['سبحان الله وبحمده', 'Sübhânallahi ve bihamdihî', "Allah'ı hamdiyle tenzih ederim", 100, 'Günde Yüz Kere'],
    z5: ['أستغفر الله', 'Estağfirullah', "Allah'ım, beni bağışla", 100, 'İstiğfar'],
  };
  const BAS = { giris: 'Yatmadan Önce Tesbihat', hadis: 'Hadis-i Şerif', ara: 'Sıradaki Tesbih', son: 'Uyku Duası' };
  // sayım olayları
  const EV = ALT.filter(a => Z[a[2]]).map(a => a[0] + .25);
  const say = t => { let lo = 0, hi = EV.length; while (lo < hi) { const m = (lo + hi) >> 1; if (EV[m] <= t) lo = m + 1; else hi = m; } return lo; };
  const konum = t => { const n = say(t); if (!n) return 0; const u = Math.min(1, (t - EV[n - 1]) / .75); return n - 1 + u * u * (3 - 2 * u); };

  // arka plan (statik): gece odası, masa, kandil ışığı
  const [BG, b] = (() => { const k = document.createElement('canvas'); k.width = W; k.height = H; return [k, k.getContext('2d')]; })();
  let g = b.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#0a1020'); g.addColorStop(.55, '#121a2e'); g.addColorStop(.56, '#24160c'); g.addColorStop(1, '#120a05'); b.fillStyle = g; b.fillRect(0, 0, W, H);
  for (let i = 0; i < 260; i++) { const y = 400 + R() * 320; b.strokeStyle = `rgba(${90 + R() * 40},${50 + R() * 25},20,${.05 + R() * .08})`; b.lineWidth = 1 + R() * 2; b.beginPath(); b.moveTo(0, y); for (let x = 0; x <= W; x += 80) b.lineTo(x, y + Math.sin(x / 200 + i) * 3); b.stroke(); }
  // pencere: kemerli, hilal ve yıldız
  b.save(); b.translate(140, 70); b.fillStyle = '#081024'; b.beginPath(); b.moveTo(0, 300); b.lineTo(0, 90); b.quadraticCurveTo(0, 0, 90, 0); b.quadraticCurveTo(180, 0, 180, 90); b.lineTo(180, 300); b.closePath(); b.fill();
  b.clip(); for (let i = 0; i < 70; i++) { b.fillStyle = `rgba(230,235,255,${.2 + R() * .6})`; b.fillRect(R() * 180, R() * 300, R() < .15 ? 2 : 1, R() < .15 ? 2 : 1); }
  b.fillStyle = '#f3dc9a'; b.beginPath(); b.arc(120, 70, 22, 0, 7); b.fill(); b.fillStyle = '#081024'; b.beginPath(); b.arc(131, 63, 20, 0, 7); b.fill(); b.restore();
  b.strokeStyle = '#3a2a1c'; b.lineWidth = 10; b.beginPath(); b.moveTo(140, 370); b.lineTo(140, 160); b.quadraticCurveTo(140, 70, 230, 70); b.quadraticCurveTo(320, 70, 320, 160); b.lineTo(320, 370); b.stroke(); b.lineWidth = 6; b.beginPath(); b.moveTo(230, 72); b.lineTo(230, 370); b.moveTo(140, 220); b.lineTo(320, 220); b.stroke();
  g = b.createRadialGradient(1090, 300, 10, 1090, 300, 700); g.addColorStop(0, 'rgba(255,190,110,.28)'); g.addColorStop(1, 'rgba(255,190,110,0)'); b.fillStyle = g; b.fillRect(0, 0, W, H);
  g = b.createRadialGradient(W / 2, H / 2, 300, W / 2, H / 2, 820); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(0,0,0,.6)'); b.fillStyle = g; b.fillRect(0, 0, W, H);
  // kandil (sağ üst, masada)
  const kandil = t => { const a = .85 + .08 * Math.sin(t * 2.3) + .05 * Math.sin(t * 5.1), x = 1150, y = 668;
    c.save(); c.globalCompositeOperation = 'lighter'; const gr = c.createRadialGradient(x, y - 40, 2, x, y - 40, 260); gr.addColorStop(0, `rgba(255,200,120,${.35 * a})`); gr.addColorStop(1, 'rgba(255,200,120,0)'); c.fillStyle = gr; c.fillRect(x - 260, y - 300, 520, 520); c.restore();
    c.fillStyle = '#6a3c18'; c.beginPath(); c.ellipse(x, y, 48, 14, 0, 0, 7); c.fill(); c.fillStyle = '#8a5424'; c.beginPath(); c.ellipse(x, y - 6, 40, 12, 0, 0, 7); c.fill(); c.fillStyle = '#4a2810'; c.beginPath(); c.moveTo(x + 36, y - 8); c.quadraticCurveTo(x + 70, y - 14, x + 64, y - 22); c.lineTo(x + 30, y - 14); c.fill();
    c.save(); c.translate(x + 64, y - 24); const sw = Math.sin(t * 1.7) * .08 + Math.sin(t * 4.3) * .03; c.rotate(sw); const fg = c.createRadialGradient(0, -10, 1, 0, -8, 18); fg.addColorStop(0, '#fff6d8'); fg.addColorStop(.4, '#ffc060'); fg.addColorStop(1, 'rgba(255,120,30,0)'); c.fillStyle = fg; c.beginPath(); c.moveTo(0, 2); c.quadraticCurveTo(9 * a, -10, 0, -30 * a); c.quadraticCurveTo(-9 * a, -10, 0, 2); c.fill(); c.restore(); };
  const TOZ = Array.from({ length: 50 }, () => [R() * W, R() * H, R() * 6.28, .3 + R() * .7]);

  // tesbih: 99 tane + 2 durak + imame
  const N = 101, DUR = new Set([33, 67]);
  const tane = (x, y, r, parla, buyuk) => {
    const gr = c.createRadialGradient(x + r * .35, y - r * .4, r * .1, x, y, r * 1.05);
    gr.addColorStop(0, buyuk ? '#f3d29a' : '#ffe2a0'); gr.addColorStop(.35, buyuk ? '#a8621e' : '#e0902a'); gr.addColorStop(.8, buyuk ? '#4a2208' : '#8a3c0a'); gr.addColorStop(1, '#2a0e02');
    c.fillStyle = gr; c.beginPath(); if (buyuk) c.ellipse(x, y, r * 1.15, r * .8, 0, 0, 7); else c.arc(x, y, r, 0, 7); c.fill();
    c.fillStyle = 'rgba(255,250,230,.55)'; c.beginPath(); c.ellipse(x + r * .38, y - r * .45, r * .22, r * .13, -.6, 0, 7); c.fill();
    if (parla > .01) { c.save(); c.globalCompositeOperation = 'lighter'; const gg = c.createRadialGradient(x, y, 0, x, y, r * 3); gg.addColorStop(0, `rgba(255,210,120,${.55 * parla})`); gg.addColorStop(1, 'rgba(255,210,120,0)'); c.fillStyle = gg; c.fillRect(x - r * 3, y - r * 3, r * 6, r * 6); c.restore(); }
  };
  function tesbih(t, pos, cx, cy, olc, yaz) {
    const don = Math.sin(t * .045) * .35 + .15, egim = .62 + Math.sin(t * .03) * .04, P = [];
    for (let i = 0; i < N; i++) {
      const s = ((i - pos) % N + N) % N, th = Math.PI / 2 + 2 * Math.PI * s / N;
      let x = Math.cos(th) * 310, z = Math.sin(th) * 230, y = Math.sin(th * 2) * 14 + (1 - Math.sin(th)) * -6; // hafif dalga
      const x2 = x * Math.cos(don) - z * Math.sin(don), z2 = x * Math.sin(don) + z * Math.cos(don);
      const y3 = y * Math.cos(egim) - z2 * Math.sin(egim), z3 = y * Math.sin(egim) + z2 * Math.cos(egim);
      const k = 900 / (900 - z3 * .9) * olc; P.push({ i, s, x: cx + x2 * k, y: cy - y3 * k, z: z3, k });
    }
    // gölge
    c.fillStyle = 'rgba(0,0,0,.35)'; c.beginPath(); c.ellipse(cx + 14, cy + 22 * olc, 340 * olc, 135 * olc, 0, 0, 7); c.fill();
    // ip
    c.strokeStyle = 'rgba(60,30,12,.9)'; c.lineWidth = 2 * olc; c.beginPath(); const sir = [...P].sort((a, b) => a.s - b.s); sir.forEach((p, j) => j ? c.lineTo(p.x, p.y) : c.moveTo(p.x, p.y)); c.closePath(); c.stroke();
    // imame: s=N-0.5 ile 0 arası (sayma noktasının hemen sağı) değil; dizideki 100 ile 0 arasında sabit
    const im0 = P[N - 1], im1 = P[0], ix = (im0.x + im1.x) / 2, iy = (im0.y + im1.y) / 2, iz = (im0.z + im1.z) / 2, ik = (im0.k + im1.k) / 2;
    const ciz = [...P.map(p => ({ ...p, tur: DUR.has(p.i) ? 'd' : 't' })), { x: ix, y: iy, z: iz + .1, k: ik, tur: 'i' }].sort((a, b) => a.z - b.z);
    for (const p of ciz) {
      if (p.tur === 'i') { // imame + püskül
        let dx = p.x - cx, dy = (p.y - cy) * 1.6; const L0 = Math.hypot(dx, dy) || 1; dx /= L0; dy /= L0; dy *= .55; const nx = -dy, ny = dx, sal = Math.sin(t * .9) * .06;
        const Q = d => [p.x + (dx + nx * sal * d / 60) * d * p.k, p.y + (dy + ny * sal * d / 60) * d * p.k];
        c.strokeStyle = '#7a4a1a'; c.lineWidth = 2 * p.k; c.beginPath(); c.moveTo(p.x, p.y); c.lineTo(...Q(60)); c.stroke();
        tane(...Q(22), 11 * p.k, 0, true); tane(...Q(46), 9 * p.k, 0, false);
        const [ax, ay] = Q(58); for (let j = -6; j <= 6; j++) { const [ex, ey] = Q(100); c.strokeStyle = j % 2 ? '#b8862a' : '#d8a640'; c.lineWidth = 1.5 * p.k; c.beginPath(); c.moveTo(ax, ay); c.lineTo(ex + nx * j * 3 * p.k, ey + ny * j * 3 * p.k); c.stroke(); }
        continue;
      }
      const sayilan = yaz && p.s > N - 1.2 ? 1 : 0, yak = Math.max(0, 1 - Math.min(p.s, N - p.s) / 1.2);
      tane(p.x, p.y, (p.tur === 'd' ? 13 : 11) * p.k, yaz ? Math.max(yak * yaz, sayilan * 0) : 0, p.tur === 'd');
    }
  }
  const sar = (m, en, font) => { c.font = font; const sat = []; let cur = ''; for (const w of m.split(' ')) { const d = cur ? cur + ' ' + w : w; if (c.measureText(d).width > en && cur) { sat.push(cur); cur = w; } else cur = d; } if (cur) sat.push(cur); return sat; };
  const golge = (bl = 8) => { c.shadowColor = 'rgba(0,0,0,.75)'; c.shadowBlur = bl; };

  function panel(t) {
    const X = 1000; c.textAlign = 'center';
    let a = null; for (const x of ALT) { if (x[0] <= t) a = x; else break; }
    if (!a) { c.save(); c.globalAlpha = ss(1, 3, t); golge(); c.fillStyle = '#f2d9a0'; c.font = `italic 30px ${SERIF}`; c.fillText('Nur Gecesi', X, 330); c.restore(); return; }
    const z = Z[a[2]];
    if (z) { // sayaç
      const ilk = ALT.find(x => x[2] === a[2]), son = [...ALT].reverse().find(x => x[2] === a[2]);
      const al = ss(ilk[0] - .5, ilk[0] + 1, t) * (1 - ss(son[1] + 3, son[1] + 5, t)); if (al <= 0) return;
      const n = ALT.filter(x => x[2] === a[2] && x[0] + .25 <= t).length, puls = Math.exp(-(t - a[0] - .25) * 3) * (t > a[0] + .25 ? 1 : 0);
      c.save(); c.globalAlpha = al; golge(10);
      c.fillStyle = 'rgba(242,217,160,.75)'; c.font = `italic 24px ${SERIF}`; c.fillText(z[4], X, 120);
      c.fillStyle = '#ffd98a'; c.font = `${z[0].length > 12 ? 58 : 74}px ${AR}`; c.fillText(z[0], X, 235);
      c.fillStyle = '#f6ecd6'; c.font = `italic 700 ${z[1].length > 16 ? 34 : 42}px ${SERIF}`; c.fillText(z[1], X, 305);
      c.fillStyle = 'rgba(246,236,214,.7)'; c.font = `22px ${SERIF}`; c.fillText(z[2], X, 345);
      c.fillStyle = `rgb(255,${220 + puls * 30},${150 + puls * 80})`; c.font = `700 ${96 + puls * 8}px ${SERIF}`; c.textAlign = 'right'; c.fillText(String(n), X + 8, 490);
      c.fillStyle = 'rgba(246,236,214,.6)'; c.font = `40px ${SERIF}`; c.textAlign = 'left'; c.fillText('/ ' + z[3], X + 16, 490); c.textAlign = 'center';
      c.shadowBlur = 0; const M = z[3] > 34 ? 50 : z[3], adim = 2 * Math.PI / M, birim = z[3] / M; // ilerleme halkası
      for (let j = 0; j < M; j++) { const on = (j + 1) * birim <= n + .001, an = -Math.PI / 2 + j * adim; c.fillStyle = on ? '#ffcf70' : 'rgba(246,236,214,.18)'; c.beginPath(); c.arc(X + Math.cos(an) * 62, 600 + Math.sin(an) * 62, on ? 3.4 : 2.6, 0, 7); c.fill(); }
      c.restore(); return;
    }
    const al = ss(a[0], a[0] + .7, t) * (1 - ss(a[1] + 2.5, a[1] + 4, t)); if (al <= 0) return;
    c.save(); c.globalAlpha = al; golge(10);
    c.fillStyle = 'rgba(242,217,160,.8)'; c.font = `italic 26px ${SERIF}`; c.fillText(BAS[a[2]] || '', X, 150);
    c.strokeStyle = 'rgba(242,217,160,.5)'; c.lineWidth = 1; c.beginPath(); c.moveTo(X - 70, 172); c.lineTo(X + 70, 172); c.stroke();
    const f = `${a[2] === 'hadis' ? 'italic ' : ''}30px ${SERIF}`, L = sar(a[3], 430, f); c.font = f; c.fillStyle = a[2] === 'hadis' ? '#ffe2a8' : '#f6ecd6';
    const y0 = 360 - (L.length - 1) * 22; L.forEach((l, j) => c.fillText(l, X, y0 + j * 44));
    c.restore();
  }

  function ciz(t) {
    if (cfg.kapak) t = cfg.thumb.t || 200;
    c.drawImage(BG, 0, 0); kandil(t);
    const pos = konum(t), n = say(t), yaz = n ? Math.exp(-(t - EV[n - 1]) * 1.2) : 0;
    tesbih(t, pos, cfg.kapak ? 540 : 450, cfg.kapak ? 450 : 440, cfg.kapak ? 1.12 : 1, yaz);
    c.save(); c.globalCompositeOperation = 'lighter'; for (const [x, y, f, a] of TOZ) { const xx = (x + t * 4 * a) % W, yy = (y - t * 2.5 * a + H * 4) % H; c.fillStyle = `rgba(255,220,160,${.12 * a * (.6 + .4 * Math.sin(t * .8 + f))})`; c.fillRect(xx, yy, 2, 2); } c.restore();
    if (cfg.kapak) {
      c.textAlign = 'center'; c.lineJoin = 'round';
      for (const l of cfg.thumb.yazi) { c.font = `${l.k ? 'italic ' : ''}${l.w || 800} ${l.b}px ${SERIF}`; c.strokeStyle = 'rgba(10,8,20,.9)'; c.lineWidth = l.b * .2; c.strokeText(l.m, l.x || 960, l.y); c.fillStyle = l.renk || '#ffe7b0'; c.fillText(l.m, l.x || 960, l.y); }
      return;
    }
    panel(t);
    if (t < 3) { c.fillStyle = `rgba(0,0,0,${1 - t / 3})`; c.fillRect(0, 0, W, H); }
    if (t > S - 6) { c.fillStyle = `rgba(0,0,0,${ss(S - 6, S - .5, t)})`; c.fillRect(0, 0, W, H); }
  }
  return { canvas: cv, ciz };
}
