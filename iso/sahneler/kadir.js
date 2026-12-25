// Kadir gecesi: loş bir odadan kemerli pencereye bakış; dışarıda dağ, mağarada küçük bir ışık, durgun su ve gökten ağır ağır inen ışık taneleri.
// Pervazda kandil, kıpırdayan tül. Sonda ışınsız, yumuşak bir güneş doğar. Kimse tasvir edilmez. cfg.safak [t0,t1], cfg.magara [t0,t1]. 1280x720, yumuşak büyütme.
export async function kur(cfg) {
  const W = 1280, H = 720, cv = document.createElement('canvas'); cv.width = W; cv.height = H;
  const c = cv.getContext('2d'), S = cfg.sure, ALT = (cfg.tilavet && cfg.tilavet.altyazi) || [];
  let s = 41; const R = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const SERIF = '"EB Garamond", Georgia, "Noto Serif", serif';
  const ss = (a, b, x) => { const k = Math.max(0, Math.min(1, (x - a) / (b - a))); return k * k * (3 - 2 * k); };
  const mix = (a, b, k) => a.map((v, i) => Math.round(v + (b[i] - v) * k)), rgb = a => `rgb(${a})`;
  const yeni = (w, h) => { const k = document.createElement('canvas'); k.width = w; k.height = h; return [k, k.getContext('2d')]; };
  const hale = (x, y, r, col, a, k = c) => { const g = k.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(${col},${a})`); g.addColorStop(.35, `rgba(${col},${a * .36})`); g.addColorStop(1, `rgba(${col},0)`); k.fillStyle = g; k.fillRect(x - r, y - r, r * 2, r * 2); };
  // pencere: x 640..1180, sivri kemer
  const PX = 650, PW = 520, PT = 62, PB = 596, OM = 268, MX = PX + PW / 2, SU = 470;
  const kemer = (k, d = 0) => { k.moveTo(PX - d, PB + d); k.lineTo(PX - d, OM); k.bezierCurveTo(PX - d, 170 - d * .6, MX - 120, 112 - d, MX, PT - d * 1.2); k.bezierCurveTo(MX + 120, 112 - d, PX + PW + d, 170 - d * .6, PX + PW + d, OM); k.lineTo(PX + PW + d, PB + d); k.closePath(); };

  // oda duvarı (statik): kaba sıva + kemer çevresinde kabartma süsleme
  const [DUV, d] = yeni(W, H); { let g = d.createLinearGradient(0, 0, W, 0); g.addColorStop(0, '#15131f'); g.addColorStop(.5, '#1f1b2a'); g.addColorStop(1, '#17141f'); d.fillStyle = g; d.fillRect(0, 0, W, H);
    for (let i = 0; i < 1300; i++) { d.fillStyle = `rgba(${R() < .5 ? '255,235,210' : '0,0,10'},${R() * .013})`; d.beginPath(); d.ellipse(R() * W, R() * H, 12 + R() * 70, 4 + R() * 22, R() * 3, 0, 7); d.fill(); }
    for (let i = 0; i < 24000; i++) { d.fillStyle = `rgba(${R() < .5 ? '255,255,255' : '0,0,0'},${R() * .055})`; d.fillRect(R() * W, R() * H, 1, 1); }
    const cz = (dd, col, lw) => { d.strokeStyle = col; d.lineWidth = lw; d.beginPath(); kemer(d, dd); d.stroke(); };
    cz(30, '#2c2536', 34); cz(47, '#463a49', 2); cz(13, '#463a49', 2);
    // bordür: kemer boyunca küçük sekiz köşeli yıldızlar
    const N = []; for (let y = PB; y > OM; y -= 31) N.push([PX - 30, y], [PX + PW + 30, y]);
    const bz = (u, x0, y0, x1, y1, x2, y2, x3, y3) => { const v = 1 - u; return [v * v * v * x0 + 3 * v * v * u * x1 + 3 * v * u * u * x2 + u * u * u * x3, v * v * v * y0 + 3 * v * v * u * y1 + 3 * v * u * u * y2 + u * u * u * y3]; };
    for (let i = 0; i <= 11; i++) { const [x, y] = bz(i / 11, PX - 30, OM - 6, PX - 30, 152, MX - 120, 82, MX, PT - 36); N.push([x, y]); if (i < 11) N.push([2 * MX - x, y]); }
    for (const [x, y] of N) { d.save(); d.translate(x, y); d.strokeStyle = 'rgba(206,166,100,.5)'; d.lineWidth = 1.2; for (let k = 0; k < 2; k++) { d.rotate(Math.PI / 4); d.strokeRect(-6, -6, 12, 12); } d.restore(); }
    // kemer içini boşalt
    d.globalCompositeOperation = 'destination-out'; d.fillStyle = '#000'; d.beginPath(); kemer(d); d.fill(); d.globalCompositeOperation = 'source-over'; }

  // gök + dağ (statik parçalar)
  const YIL = Array.from({ length: 420 }, () => [PX - 20 + R() * (PW + 40), PT + R() ** 1.25 * 390, .35 + R() * 1.05, R() * 6.28, .25 + R() * .75, R() < .25]);
  const DAG = (tab, yuk, pay, faz) => { const p = []; for (let x = PX - 20; x <= PX + PW + 20; x += 5) { const u = (x - pay) / 210; p.push([x, tab - yuk * Math.exp(-u * u * 1.5) - 14 * Math.sin(x / 61 + faz) - 7 * Math.sin(x / 23 + faz * 2) - 3 * Math.sin(x / 9 + faz)]); } return p; };
  const DAGLAR = [DAG(446, 40, 720, 1), DAG(452, 172, 962, 2.4), DAG(466, 34, 700, 4)], MAG = [934, 340];
  const TANE = Array.from({ length: 120 }, () => ({ x: PX + R() * PW, f: R(), v: .55 + R() * .8, r: .6 + R() * 1.9, a: R() * 6.28, b: .4 + R() * .6 }));
  const ODA = Array.from({ length: 26 }, () => [R(), R(), R() * 6.28, .3 + R() * .7]);
  function sar(m, en, boy) { c.font = `${boy}px ${SERIF}`; const o = []; let cur = ''; for (const w of m.split(' ')) { const q = cur ? cur + ' ' + w : w; if (c.measureText(q).width > en && cur) { o.push(cur); cur = w; } else cur = q; } if (cur) o.push(cur); return o; }

  function ciz(t) {
    if (cfg.kapak) t = cfg.thumb.t || 0;
    const [s0, s1] = cfg.safak || [S * .88, S - 10], [m0, m1] = cfg.magara || [S * .2, S * .32];
    const q = cfg.kapak ? 0 : ss(s0, s1, t), mg = cfg.kapak ? .8 : .22 + .78 * ss(m0, m0 + 12, t) * (1 - .8 * ss(m1, m1 + 25, t)), al0 = cfg.kapak ? 1 : ss(10, 90, t) * (1 - ss(s0, s0 + (s1 - s0) * .8, t));
    c.save(); c.beginPath(); kemer(c); c.clip();
    let g = c.createLinearGradient(0, PT, 0, SU); g.addColorStop(0, rgb(mix([7, 10, 34], [66, 88, 138], q))); g.addColorStop(.55, rgb(mix([18, 28, 78], [158, 152, 184], q))); g.addColorStop(1, rgb(mix([58, 74, 130], [246, 198, 168], q))); c.fillStyle = g; c.fillRect(PX, PT - 5, PW, H);
    for (const [x, y, r, f, b, sr] of YIL) { c.fillStyle = `rgba(${sr ? '255,226,170' : '226,234,255'},${(1 - q) * b * (.62 + .38 * Math.sin(t * .8 * b + f))})`; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill(); }
    hale(MX, PT + 40, 330, '150,160,235', .2 * (1 - q) * (.85 + .15 * Math.sin(t * .21)));
    // ışınsız, solgun güneş
    if (q > .3) { const gy = 446 - 118 * ss(.3, 1, q), gx = 752; hale(gx, gy, 120, '255,226,200', .22 * q); c.fillStyle = `rgba(255,236,214,${.9 * ss(.3, .6, q)})`; c.beginPath(); c.arc(gx, gy, 25, 0, 7); c.fill(); }
    const DR = [[[38, 48, 98], [168, 150, 180]], [[17, 21, 52], [104, 92, 132]], [[11, 14, 36], [66, 58, 94]]];
    DAGLAR.forEach((p, i) => { c.fillStyle = rgb(mix(DR[i][0], DR[i][1], q)); c.beginPath(); c.moveTo(p[0][0], SU + 6); for (const [x, y] of p) c.lineTo(x, y); c.lineTo(PX + PW + 20, SU + 6); c.fill();
      if (i < 2) { c.strokeStyle = `rgba(${mix([140, 156, 226], [255, 226, 206], q)},${.2 + .14 * i})`; c.lineWidth = 1.3; c.beginPath(); p.forEach(([x, y], k) => k ? c.lineTo(x, y) : c.moveTo(x, y)); c.stroke(); }
      if (i === 1) { const k = mg * (1 - q) * (.92 + .08 * Math.sin(t * 1.9)); hale(MAG[0], MAG[1], 70, '255,190,110', .6 * k); c.fillStyle = `rgba(${mix([26, 24, 46], [255, 214, 142], k)},1)`; c.beginPath(); c.moveTo(MAG[0] - 9, MAG[1] + 7); c.quadraticCurveTo(MAG[0] - 9, MAG[1] - 11, MAG[0] + 1, MAG[1] - 11); c.quadraticCurveTo(MAG[0] + 10, MAG[1] - 9, MAG[0] + 9, MAG[1] + 7); c.fill(); } });
    // durgun su: gök rengi + dağın ters gölgesi + ışık çizgileri
    g = c.createLinearGradient(0, SU, 0, PB); g.addColorStop(0, rgb(mix([42, 54, 104], [226, 182, 166], q))); g.addColorStop(1, rgb(mix([10, 14, 42], [92, 100, 142], q))); c.fillStyle = g; c.fillRect(PX, SU, PW, PB - SU + 4);
    c.save(); c.globalAlpha = .5; c.fillStyle = rgb(mix([14, 18, 46], [116, 98, 134], q)); c.beginPath(); c.moveTo(PX, SU); for (const [x, y] of DAGLAR[1]) c.lineTo(x + Math.sin(y * .3 + t * .9) * 2, SU + (466 - y) * .56); c.lineTo(PX + PW, SU); c.fill(); c.restore();
    for (let i = 0; i < 34; i++) { const y = SU + 3 + (i / 34) ** 1.3 * (PB - SU), w = 14 + i * 2.4, x = PX + ((i * 197.3) % PW) + Math.sin(t * .16 + i) * 10; c.fillStyle = `rgba(${mix([150, 168, 236], [255, 232, 216], q)},${.05 + .06 * (.5 + .5 * Math.sin(t * .6 + i * 1.9))})`; c.fillRect(x - w, y, w * 2, 1.4); }
    const yk = mg * (1 - q); for (let i = 0; i < 12; i++) { const y = SU + 40 + i * 6, w = 4 + i * .9; c.fillStyle = `rgba(255,200,120,${.26 * yk * (.5 + .5 * Math.sin(t * 1.3 + i * 2.2))})`; c.fillRect(MAG[0] - w + Math.sin(t * .8 + i) * 4, y, w * 2, 1.6); }
    // inen ışık taneleri (çok yavaş); suda yansıması
    c.globalCompositeOperation = 'lighter'; for (const p of TANE) { const u = (p.f + t * .0085 * p.v) % 1, y = PT + u * (SU - PT + 60), x = p.x + Math.sin(t * .14 * p.v + p.a) * 16, a = al0 * p.b * Math.sin(u * Math.PI) ** .7 * (.75 + .25 * Math.sin(t * .9 + p.a)); if (a < .01) continue; hale(x, y, p.r * 7, '255,214,140', .5 * a); c.fillStyle = `rgba(255,240,205,${.9 * a})`; c.beginPath(); c.arc(x, y, p.r, 0, 7); c.fill(); if (y > SU - 130) { c.fillStyle = `rgba(255,214,140,${.2 * a})`; c.fillRect(x - p.r * 2.4, 2 * SU - y + 8, p.r * 5, 1.5); } }
    c.globalCompositeOperation = 'source-over';
    // tül perde: iki yanda, hafif esinti
    for (const yon of [-1, 1]) { const kx = yon < 0 ? PX : PX + PW; for (let k = 0; k < 5; k++) { const w = 74 - k * 13, sal = Math.sin(t * .42 + k * .7 + yon) * 9; c.fillStyle = `rgba(${mix([206, 204, 232], [255, 234, 220], q)},.05)`; c.beginPath(); c.moveTo(kx, 80); c.bezierCurveTo(kx - yon * w * .5, 230, kx - yon * (w * .6 + sal), 420, kx - yon * (w + sal * 1.7), PB + 4); c.lineTo(kx, PB + 4); c.fill(); } }
    c.restore();
    c.drawImage(DUV, 0, 0);
    // kemer iç kenar ışığı + pervaz
    c.strokeStyle = `rgba(${mix([120, 134, 206], [255, 214, 190], q)},.4)`; c.lineWidth = 2; c.beginPath(); kemer(c, 1); c.stroke();
    g = c.createLinearGradient(0, PB, 0, PB + 40); g.addColorStop(0, rgb(mix([92, 78, 88], [156, 126, 124], q))); g.addColorStop(1, '#2a2230'); c.fillStyle = g; c.fillRect(PX - 66, PB - 2, PW + 132, 30); c.fillStyle = 'rgba(0,0,0,.4)'; c.fillRect(PX - 60, PB + 28, PW + 120, 9);
    hale(MX, 640, 420, mix([70, 84, 170], [255, 190, 160], q).join(), .12 + .14 * q);
    // pirinç kandil
    const kx = 706, ky = PB - 2, al = (.9 + .06 * Math.sin(t * 3.1) + .04 * Math.sin(t * 7.3)) * (1 - .55 * q);
    c.globalCompositeOperation = 'lighter'; hale(kx, ky - 40, 400, '255,150,70', .26 * al); hale(kx, ky - 42, 74, '255,205,120', .5 * al); c.globalCompositeOperation = 'source-over';
    c.fillStyle = '#6d4a24'; c.beginPath(); c.ellipse(kx, ky + 1, 25, 5, 0, 0, 7); c.fill(); c.fillRect(kx - 4, ky - 13, 8, 13); g = c.createLinearGradient(kx - 26, 0, kx + 28, 0); g.addColorStop(0, '#5a3a1c'); g.addColorStop(.45, '#e2ac5c'); g.addColorStop(1, '#6d4722'); c.fillStyle = g; c.beginPath(); c.moveTo(kx - 24, ky - 24); c.quadraticCurveTo(kx - 18, ky - 9, kx, ky - 9); c.quadraticCurveTo(kx + 20, ky - 10, kx + 34, ky - 27); c.quadraticCurveTo(kx + 18, ky - 24, kx - 24, ky - 24); c.fill(); c.strokeStyle = '#b07c3c'; c.lineWidth = 3; c.beginPath(); c.arc(kx - 28, ky - 20, 7, 0, 7); c.stroke();
    const fx = kx + 31 + Math.sin(t * 2.2) * .8, fy = ky - 27, fh = 23 * (.92 + .08 * Math.sin(t * 4.3)); c.fillStyle = 'rgba(255,178,76,.95)'; c.beginPath(); c.moveTo(fx - 5, fy); c.quadraticCurveTo(fx - 7, fy - fh * .5, fx + Math.sin(t * 3) * 1.2, fy - fh); c.quadraticCurveTo(fx + 7, fy - fh * .5, fx + 5, fy); c.fill(); c.fillStyle = 'rgba(255,246,214,.95)'; c.beginPath(); c.ellipse(fx, fy - 6, 2.6, 6, 0, 0, 7); c.fill();
    // odada asılı toz
    for (const [a, b, f, v] of ODA) { const x = 480 + a * 420 + Math.sin(t * .1 * v + f) * 26, y = 700 - ((b * 500 + t * 2.4 * v) % 500); c.fillStyle = `rgba(255,206,140,${.13 * v * (.6 + .4 * Math.sin(t * .7 + f))})`; c.beginPath(); c.arc(x, y, .8 + v, 0, 7); c.fill(); }
    if (cfg.kapak) { c.textAlign = 'left'; for (const l of cfg.thumb.yazi) { c.font = `${l.k ? 'italic ' : ''}${l.w || 700} ${l.b}px ${SERIF}`; const sg = Math.min(1, (l.en || 500) / c.measureText(l.m).width); c.font = `${l.k ? 'italic ' : ''}${l.w || 700} ${l.b * sg}px ${SERIF}`; c.fillStyle = l.renk || '#ffe7b8'; c.shadowColor = 'rgba(255,170,80,.4)'; c.shadowBlur = 26; c.fillText(l.m, l.x || 56, l.y); c.shadowBlur = 0; } return; }
    // metin: soldaki duvarda; altında ince altın çizgi
    const a = ALT.find(a => t >= a[0] - .3 && t < a[1] + .6);
    if (a) { c.globalAlpha = Math.max(0, Math.min(1, (t - a[0] + .3) / 1, (a[1] + .6 - t) / .9)); let boy = 33, o = sar(a[3], 480, boy); while (o.length > 9 && boy > 24) o = sar(a[3], 480, --boy); const y0 = 368 - (o.length - 1) * boy * .68; c.textAlign = 'left'; c.fillStyle = '#c99f5e'; c.font = `italic 21px ${SERIF}`; c.fillText(a[2], 72, y0 - boy - 28); c.fillStyle = 'rgba(201,159,94,.55)'; c.fillRect(72, y0 - boy - 14, 54, 1.4); c.fillStyle = '#f1e6d2'; c.font = `${boy}px ${SERIF}`; o.forEach((l, i) => c.fillText(l, 72, y0 + i * boy * 1.36)); c.globalAlpha = 1; }
    if (t < 5) { c.fillStyle = `rgba(0,0,0,${.7 * (1 - t / 5)})`; c.fillRect(0, 0, W, H); }
    if (S - t < 7) { c.fillStyle = `rgba(0,0,0,${1 - (S - t) / 7})`; c.fillRect(0, 0, W, H); }
  }
  return { canvas: cv, ciz };
}
