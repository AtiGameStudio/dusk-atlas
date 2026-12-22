// Ebru: su üstünde akan mermer desenleri (alan bükmeli gürültü), ara ara düşen boya damlaları halka halka açılır.
// Köşede sadece sure · ayet. 320x180 alan hesaplanır, 1280x720'ye yumuşak büyütülür.
export async function kur(cfg) {
  const W = 1280, H = 720, w = 480, h = 270, cv = document.createElement('canvas'); cv.width = W; cv.height = H;
  const c = cv.getContext('2d'), S = cfg.sure, ALT = (cfg.tilavet && cfg.tilavet.altyazi) || [];
  const kk = document.createElement('canvas'); kk.width = w; kk.height = h; const k = kk.getContext('2d'), img = k.createImageData(w, h), D = img.data;
  const SERIF = '"Noto Serif", Georgia, serif';
  // değer gürültüsü
  const P = new Uint8Array(512); { let s = 17; const p = [...Array(256).keys()]; for (let i = 255; i > 0; i--) { s = (s * 16807) % 2147483647; const j = s % (i + 1); [p[i], p[j]] = [p[j], p[i]]; } for (let i = 0; i < 512; i++) P[i] = p[i & 255]; }
  const fade = t => t * t * (3 - 2 * t);
  function n2(x, y) { const X = Math.floor(x), Y = Math.floor(y), fx = x - X, fy = y - Y, a = P[(P[X & 255] + Y) & 255], b = P[(P[(X + 1) & 255] + Y) & 255], cc = P[(P[X & 255] + Y + 1) & 255], d = P[(P[(X + 1) & 255] + Y + 1) & 255]; const u = fade(fx), v = fade(fy); return ((a + (b - a) * u) * (1 - v) + (cc + (d - cc) * u) * v) / 255; }
  const fbm = (x, y) => n2(x, y) * .6 + n2(x * 2.1 + 5, y * 2.1 + 3) * .3 + n2(x * 4.3 + 9, y * 4.3 + 1) * .1;
  const PALETLER = [
    [[244, 236, 216], [40, 60, 120], [200, 140, 60], [150, 50, 60], [60, 110, 110]],
    [[240, 230, 220], [30, 70, 90], [190, 90, 70], [220, 180, 90], [90, 60, 110]],
    [[236, 232, 214], [20, 50, 100], [120, 150, 70], [210, 120, 80], [70, 40, 60]]];
  const BOL = []; for (const a of ALT) BOL.push(a);
  const DAMLA = []; { let s = 5; for (let t = 4; t < S; t += 20 + ((s = (s * 16807) % 2147483647) % 16)) DAMLA.push([t, 50 + (s % 220), 35 + ((s >> 8) % 110), s % 4]); }

  function alan(t, pal) {
    const ts = t * .012, kr = pal[0];
    const akt = DAMLA.filter(d => t >= d[0] && t < d[0] + 70);
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
      let px = x, py = y, dc = -1, kenar = 0;
      // ebru damlası: p' = c + (p-c)*sqrt(1 - r²/|p-c|²) (damarları dışa iter); en yeni damla önce
      for (let j = akt.length - 1; j >= 0; j--) { const [t0, dx, dy, ci] = akt[j], a = t - t0, r = 46 * (1 - Math.exp(-a / 3)) * (1 + .15 * Math.sin(t0)) * (1 - fade(Math.min(1, Math.max(0, (a - 50) / 20)))), ex = px - dx * 1.5, ey = py - dy * 1.5, d2 = ex * ex + ey * ey;
        if (r < .01) continue; if (d2 < r * r) { dc = ci; kenar = Math.sqrt(d2) / r; break; } const k2 = Math.sqrt(1 - r * r / d2); px = dx * 1.5 + ex * k2; py = dy * 1.5 + ey * k2; }
      const i = (y * w + x) * 4; let col;
      if (dc >= 0) { const cc = pal[1 + dc], hal = kenar > .82 ? .55 : kenar < .45 ? .0 : .0; col = [cc[0] + (kr[0] - cc[0]) * hal * .4, cc[1] + (kr[1] - cc[1]) * hal * .4, cc[2] + (kr[2] - cc[2]) * hal * .4]; if (kenar < .5) col = col.map((v, k) => v + (kr[k] - v) * .25); }
      else {
        const u = px / 105, v = py / 105, q1 = fbm(u + ts, v - ts * .6), q2 = fbm(u - ts * .5 + 3.1, v + ts * .4 + 1.7);
        const f = fbm(u + 1.8 * q1, v + 1.8 * q2) + px * .0011;
        const z = f * 9, bi = Math.floor(z), fr = z - bi, band = Math.max(0, 1 - Math.abs(fr - .5) / .17);   // ince damar
        const cc = pal[1 + ((bi % 4) + 4) % 4], m = band * band * (3 - 2 * band) * .92;
        col = [kr[0] + (cc[0] - kr[0]) * m, kr[1] + (cc[1] - kr[1]) * m, kr[2] + (cc[2] - kr[2]) * m];
      }
      D[i] = col[0]; D[i + 1] = col[1]; D[i + 2] = col[2]; D[i + 3] = 255;
    }
    k.putImageData(img, 0, 0);
  }

  function ciz(t) {
    const pal = PALETLER[Math.floor(t / 420) % PALETLER.length], pal2 = PALETLER[(Math.floor(t / 420) + 1) % PALETLER.length], gm = fade(Math.max(0, (t % 420 - 400) / 20));
    alan(t, gm > 0 ? pal.map((cc, i) => cc.map((v, j) => v + (pal2[i][j] - v) * gm)) : pal);
    c.imageSmoothingEnabled = true; c.imageSmoothingQuality = 'high'; c.drawImage(kk, 0, 0, W, H);
    // kâğıt/su parıltısı + kenar karartma
    let g = c.createRadialGradient(W / 2, H / 2, 200, W / 2, H / 2, 780); g.addColorStop(0, 'rgba(255,250,240,.06)'); g.addColorStop(1, 'rgba(20,15,30,.55)'); c.fillStyle = g; c.fillRect(0, 0, W, H);
    if (cfg.kapak) {
      c.fillStyle = 'rgba(10,15,35,.0)'; c.textAlign = 'center'; c.lineJoin = 'round';
      for (const l of cfg.thumb.yazi) { c.font = `${l.k ? 'italic ' : ''}${l.w || 800} ${l.b}px ${SERIF}`; c.strokeStyle = 'rgba(15,20,45,.92)'; c.lineWidth = l.b * .2; c.strokeText(l.m, W / 2, l.y); c.fillStyle = l.renk || '#fff8ea'; c.fillText(l.m, W / 2, l.y); }
      return;
    }
    const a = BOL.filter(x => x[0] <= t + .2).pop();
    if (a && a[2].includes('·')) { c.font = `italic 26px ${SERIF}`; c.textAlign = 'right'; c.fillStyle = 'rgba(255,248,234,.85)'; c.shadowColor = 'rgba(0,0,0,.7)'; c.shadowBlur = 8; c.fillText(a[2], W - 50, H - 42); c.shadowBlur = 0; }
    if (t < 3) { c.fillStyle = `rgba(0,0,0,${1 - t / 3})`; c.fillRect(0, 0, W, H); }
    if (S - t < 4) { c.fillStyle = `rgba(0,0,0,${1 - (S - t) / 4})`; c.fillRect(0, 0, W, H); }
  }
  return { canvas: cv, ciz };
}
