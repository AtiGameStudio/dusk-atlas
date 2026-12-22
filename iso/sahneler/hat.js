// "Hat masası": gece, ahşap masa, parşömen, mum. Dua/ayet metni parşömene mürekkeple yazılır gibi belirir.
// cfg.tilavet.altyazi [[t0,t1,etiket,yazi]] metin kaynağıdır (ekranda ayrı altyazı yok). 1280x720, yumuşak büyütme.
export async function kur(cfg) {
  const W = 1280, H = 720, cv = document.createElement('canvas'); cv.width = W; cv.height = H;
  const c = cv.getContext('2d');
  let s = 7; const R = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const ALT = (cfg.tilavet && cfg.tilavet.altyazi) || [], S = cfg.sure;
  const SERIF = '"Noto Serif", Georgia, "Times New Roman", serif';

  // --- sabit katman: masa + parşömen + mürekkep hokkası + kalem + tesbih ---
  const taban = document.createElement('canvas'); taban.width = W; taban.height = H; const b = taban.getContext('2d');
  let g = b.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#1a0f08'); g.addColorStop(1, '#2c1a0e'); b.fillStyle = g; b.fillRect(0, 0, W, H);
  for (let i = 0; i < 260; i++) { // ahşap damarı
    const y = R() * H, a = .03 + R() * .05; b.strokeStyle = `rgba(${R() < .5 ? '70,40,20' : '12,6,3'},${a})`; b.lineWidth = 1 + R() * 3;
    b.beginPath(); b.moveTo(0, y); for (let x = 0; x <= W; x += 40) b.lineTo(x, y + Math.sin(x / 180 + i) * 6 + Math.sin(x / 47 + i * 3) * 2); b.stroke();
  }
  // parşömen (düzensiz kenar)
  const P = { x: 250, y: 70, w: 700, h: 560 };
  b.save(); b.shadowColor = 'rgba(0,0,0,.6)'; b.shadowBlur = 40; b.shadowOffsetY = 12;
  b.beginPath();
  for (let i = 0; i <= 60; i++) { const u = i / 60; b.lineTo(P.x + u * P.w, P.y + Math.sin(u * 31) * 3 + R() * 2); }
  for (let i = 0; i <= 50; i++) { const u = i / 50; b.lineTo(P.x + P.w + Math.sin(u * 23) * 3 + R() * 2, P.y + u * P.h); }
  for (let i = 60; i >= 0; i--) { const u = i / 60; b.lineTo(P.x + u * P.w, P.y + P.h + Math.sin(u * 27) * 3 + R() * 2); }
  for (let i = 50; i >= 0; i--) { const u = i / 50; b.lineTo(P.x + Math.sin(u * 19) * 3 + R() * 2, P.y + u * P.h); }
  g = b.createRadialGradient(P.x + P.w * .6, P.y + P.h * .4, 50, P.x + P.w / 2, P.y + P.h / 2, 520);
  g.addColorStop(0, '#efdfb8'); g.addColorStop(.7, '#d9c08c'); g.addColorStop(1, '#a8834e'); b.fillStyle = g; b.fill(); b.restore();
  for (let i = 0; i < 1400; i++) { b.fillStyle = `rgba(110,70,30,${R() * .06})`; b.fillRect(P.x + R() * P.w, P.y + R() * P.h, 1 + R() * 3, 1 + R() * 3); }
  // tezhip çerçeve
  b.strokeStyle = 'rgba(150,100,35,.75)'; b.lineWidth = 2; b.strokeRect(P.x + 28, P.y + 28, P.w - 56, P.h - 56);
  b.strokeStyle = 'rgba(150,100,35,.45)'; b.lineWidth = 1; b.strokeRect(P.x + 36, P.y + 36, P.w - 72, P.h - 72);
  for (const [cx, cy] of [[P.x + 32, P.y + 32], [P.x + P.w - 32, P.y + 32], [P.x + 32, P.y + P.h - 32], [P.x + P.w - 32, P.y + P.h - 32]]) {
    b.save(); b.translate(cx, cy); b.fillStyle = 'rgba(160,110,40,.8)';
    for (let k = 0; k < 8; k++) { b.rotate(Math.PI / 4); b.beginPath(); b.ellipse(7, 0, 7, 2.6, 0, 0, 7); b.fill(); }
    b.restore();
  }
  // hokka
  b.fillStyle = '#0d0b10'; b.beginPath(); b.ellipse(150, 540, 48, 16, 0, 0, 7); b.fill();
  b.fillRect(102, 470, 96, 70); b.beginPath(); b.ellipse(150, 470, 48, 16, 0, 0, 7); b.fillStyle = '#1c1820'; b.fill();
  b.beginPath(); b.ellipse(150, 470, 26, 8, 0, 0, 7); b.fillStyle = '#020203'; b.fill();
  b.strokeStyle = 'rgba(255,200,120,.25)'; b.lineWidth = 2; b.beginPath(); b.ellipse(150, 505, 47, 15, 0, .2, 1.4); b.stroke();
  // kamış kalem
  b.save(); b.translate(170, 420); b.rotate(-1.05); g = b.createLinearGradient(0, -5, 0, 5); g.addColorStop(0, '#a07040'); g.addColorStop(1, '#5a3818');
  b.fillStyle = g; b.fillRect(0, -5, 210, 10); b.beginPath(); b.moveTo(210, -5); b.lineTo(236, 0); b.lineTo(210, 5); b.fill(); b.restore();
  // tesbih
  b.fillStyle = '#5a1f14';
  for (let i = 0; i < 33; i++) { const a = i / 33 * Math.PI * 2; const x = 1080 + Math.cos(a) * 70 + Math.sin(a * 2) * 12, y = 590 + Math.sin(a) * 34;
    const gg = b.createRadialGradient(x - 2, y - 2, 1, x, y, 7); gg.addColorStop(0, '#b0533a'); gg.addColorStop(1, '#3a1008'); b.fillStyle = gg; b.beginPath(); b.arc(x, y, 6.5, 0, 7); b.fill(); }
  b.fillStyle = '#3a1008'; b.fillRect(1000, 600, 9, 34);

  // --- metin ---
  const sar = (t, f, mw) => { c.font = f; const out = []; let l = ''; for (const w of t.split(/\s+/)) { const n = l ? l + ' ' + w : w; if (c.measureText(n).width > mw && l) { out.push(l); l = w; } else l = n; } if (l) out.push(l); return out; };
  const MUR = '38,22,12';
  function yaz(e, t) {
    const [t0, t1, et, yazi] = e;
    const top = Math.max(0, Math.min(1, (t - t0) / Math.max(2, (t1 - t0) * .8)));
    const sn = t1 + 1.5 - t, sol = Math.max(0, Math.min(1, sn / 1.4)) * Math.min(1, (t - t0 + .3) / .6);
    if (sol <= 0) return null;
    c.textAlign = 'center';
    const fe = `italic 600 30px ${SERIF}`; c.font = fe; c.fillStyle = `rgba(130,70,20,${.95 * sol})`;
    c.fillText(et, P.x + P.w / 2, P.y + 95);
    c.strokeStyle = `rgba(130,80,30,${.6 * sol})`; c.lineWidth = 1.2; c.beginPath(); c.moveTo(P.x + P.w / 2 - 90, P.y + 115); c.lineTo(P.x + P.w / 2 + 90, P.y + 115); c.stroke();
    let fs = 30, sat; do { sat = sar(yazi, `${fs}px ${SERIF}`, P.w - 150); fs -= 2; } while (sat.length * (fs * 1.55) > 330 && fs > 18);
    fs += 2; const lh = fs * 1.55, y0 = P.y + 170 + Math.max(0, (330 - sat.length * lh) / 2);
    const top_harf = sat.reduce((a, l) => a + l.length, 0), gor = Math.floor(top_harf * top);
    let say = 0, uc = null;
    c.font = `${fs}px ${SERIF}`;
    sat.forEach((l, i) => {
      const k = Math.max(0, Math.min(l.length, gor - say)); say += l.length;
      if (!k) return;
      const y = y0 + i * lh, wl = c.measureText(l).width, xs = P.x + P.w / 2 - wl / 2;
      c.textAlign = 'left'; c.fillStyle = `rgba(${MUR},${.92 * sol})`; c.fillText(l.slice(0, k), xs, y);
      if (k < l.length) uc = [xs + c.measureText(l.slice(0, k)).width, y];
    });
    return uc;
  }

  function ciz(t) {
    c.save();
    const z = 1.02 + .025 * Math.sin(t / 97), ox = Math.sin(t / 131) * 14, oy = Math.sin(t / 173) * 8;
    c.translate(W / 2 + ox, H / 2 + oy); c.scale(z, z); c.translate(-W / 2, -H / 2);
    c.drawImage(taban, 0, 0);
    const e = ALT.find((a, i) => t >= a[0] - .2 && t < (ALT[i + 1] ? ALT[i + 1][0] - .2 : a[1] + 2));
    let uc = null;
    if (cfg.kapak) {
      c.textAlign = 'center'; c.fillStyle = `rgb(${MUR})`;
      (cfg.thumb.yazi || []).forEach((l, i) => { c.font = `${l.k ? 'italic 600 ' : '700 '}${l.b}px ${SERIF}`; c.fillStyle = l.renk || `rgb(${MUR})`; c.fillText(l.m, P.x + P.w / 2, P.y + l.y); });
    } else if (e) uc = yaz(e, t);
    // mum: yavaşça kısalır
    const mh = 190 - 110 * (t / S), mx = 1060, my = 470;
    const tit = .85 + .1 * Math.sin(t * 9.1) + .06 * Math.sin(t * 23.7 + 1) + .04 * Math.sin(t * 3.3);
    let gg = c.createRadialGradient(mx, my - mh - 20, 5, mx, my - mh - 20, 650);
    gg.addColorStop(0, `rgba(255,190,110,${.32 * tit})`); gg.addColorStop(.35, `rgba(255,150,70,${.12 * tit})`); gg.addColorStop(1, 'rgba(0,0,0,0)');
    c.globalCompositeOperation = 'lighter'; c.fillStyle = gg; c.fillRect(0, 0, W, H); c.globalCompositeOperation = 'source-over';
    c.fillStyle = 'rgba(0,0,0,.35)'; c.beginPath(); c.ellipse(mx, my + 4, 46, 12, 0, 0, 7); c.fill();
    gg = c.createLinearGradient(mx - 22, 0, mx + 22, 0); gg.addColorStop(0, '#c9b58f'); gg.addColorStop(.5, '#f4ead2'); gg.addColorStop(1, '#a8916a');
    c.fillStyle = gg; c.fillRect(mx - 22, my - mh, 44, mh); c.beginPath(); c.ellipse(mx, my - mh, 22, 6, 0, 0, 7); c.fillStyle = '#efe2c4'; c.fill();
    c.fillStyle = '#b39a70'; c.beginPath(); c.ellipse(mx, my, 40, 10, 0, 0, 7); c.fill(); // tabak
    c.strokeStyle = '#222'; c.lineWidth = 2; c.beginPath(); c.moveTo(mx, my - mh); c.lineTo(mx + 1, my - mh - 9); c.stroke();
    const sw = Math.sin(t * 2.3) * 1.5 + Math.sin(t * 5.1) * .8, fy = my - mh - 9;
    gg = c.createRadialGradient(mx + sw * .5, fy - 12, 1, mx, fy - 10, 22); gg.addColorStop(0, 'rgba(255,250,220,1)'); gg.addColorStop(.4, 'rgba(255,200,90,.95)'); gg.addColorStop(1, 'rgba(255,120,30,0)');
    c.fillStyle = gg; c.beginPath(); c.moveTo(mx - 7, fy); c.quadraticCurveTo(mx - 8, fy - 16, mx + sw, fy - 34 * tit); c.quadraticCurveTo(mx + 8, fy - 16, mx + 7, fy); c.fill();
    if (uc) { // kalem ucu parıltısı
      c.fillStyle = 'rgba(30,15,5,.9)'; c.beginPath(); c.arc(uc[0] + 3, uc[1] - 9, 2.5, 0, 7); c.fill();
    }
    // vinyet
    gg = c.createRadialGradient(W / 2, H / 2, 300, W / 2, H / 2, 820); gg.addColorStop(0, 'rgba(0,0,0,0)'); gg.addColorStop(1, 'rgba(0,0,0,.7)');
    c.fillStyle = gg; c.fillRect(-50, -50, W + 100, H + 100);
    c.restore();
  }
  return { canvas: cv, ciz };
}
