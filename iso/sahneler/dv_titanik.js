// Titanic telsizi, Californian telsizcisinin telefonundaki grup sohbeti gibi. Sözler iki resmî soruşturmanın tutanaklarından.
import { W, H, kl, sm, mix, yeni, satirla, vida, daire } from './dv_2d.js';
const F = '"Segoe UI"';
export async function kur(cfg) {
  const [cv, g] = yeni(), M = cfg.mesaj, GEM = { Titanic: ['#d9463b', 4], Carpathia: ['#2f8f83', 1], Frankfurt: ['#8a6bbd', 2], 'Mount Temple': ['#c98a2b', 1], Californian: ['#4a78b5', 1] };
  const EN = 670, PAY = 34; const L = []; g.font = `400 51px ${F}`;
  for (const m of M) { const [t, kim, yazi] = m, e = { t, kim, yazi }; if (kim === 'saat' || kim === 'bilgi') { g.font = `600 ${kim === 'saat' ? 36 : 38}px ${F}`; e.s = satirla(g, yazi, 760); e.h = e.s.length * 48 + 44; } else { g.font = `400 51px ${F}`; e.s = satirla(g, yazi, EN); e.w = Math.max(...e.s.map(x => g.measureText(x).width), kim === 'ben' ? 0 : 250) + PAY * 2; e.h = e.s.length * 63 + 44 + (kim === 'ben' ? 0 : 48) + 22; } L.push(e); }
  const gemi = (x, y, r, c, baca) => { daire(g, x, y, r, c); g.fillStyle = '#fff'; g.beginPath(); g.moveTo(x - r * .66, y + r * .12); g.lineTo(x + r * .7, y + r * .12); g.lineTo(x + r * .5, y + r * .45); g.lineTo(x - r * .52, y + r * .45); g.fill(); g.fillRect(x - r * .42, y - r * .08, r * .84, r * .16); for (let i = 0; i < baca; i++) g.fillRect(x - r * .1 * (baca - 1) + i * r * .2 - r * .05 - (baca - 1) * r * .01, y - r * .45, r * .11, r * .4); };
  const UY = cfg.uyku, SAB = cfg.sabah, BUZ = cfg.buz, SON = cfg.son;
  function ciz(t) {
    const gece = sm(UY, UY + 1, t) * (1 - sm(SAB, SAB + .9, t)), k = Math.exp(-(t - BUZ) * 1.6) * (t > BUZ ? 1 : 0); g.save(); g.fillStyle = '#04090d'; g.fillRect(0, 0, W, H); g.translate(Math.sin(t * 61) * 15 * k, Math.sin(t * 47) * 7 * k); g.rotate(Math.sin(t * 19) * .004 * k);
    const gr = g.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, '#0f3347'); gr.addColorStop(1, '#1b5064'); g.fillStyle = gr; g.fillRect(-30, -30, W + 60, H + 60); g.strokeStyle = 'rgba(255,255,255,.035)'; g.lineWidth = 5; for (let y = 300; y < H + 40; y += 58) { g.beginPath(); for (let x = -40; x < W + 60; x += 20) g.lineTo(x, y + Math.sin(x * .022 + y) * 12); g.stroke(); }
    const V = L.filter(e => t >= e.t); let y = 1395; const yaziyor = M.find((m, i) => m[1] !== 'saat' && m[1] !== 'bilgi' && m[1] !== 'ben' && t < m[0] && t > m[0] - .75 && (i === 0 || t > M[i - 1][0] + .25)); if (yaziyor) y -= 92 * sm(yaziyor[0] - .75, yaziyor[0] - .5, t);
    for (let i = V.length - 1; i >= 0 && y > 150; i--) { const e = V[i], a = sm(0, .22, t - e.t); y -= e.h * a; g.save(); g.globalAlpha = a; g.translate(0, (1 - a) * 24);
      if (e.kim === 'saat' || e.kim === 'bilgi') { g.font = `600 ${e.kim === 'saat' ? 36 : 38}px ${F}`; g.textAlign = 'center'; const w = Math.max(...e.s.map(s => g.measureText(s).width)) + 56; g.fillStyle = e.kim === 'saat' ? 'rgba(3,18,27,.6)' : '#e9b44c'; g.beginPath(); g.roundRect(495 - w / 2, y + 8, w, e.h - 26, 24); g.fill(); g.fillStyle = e.kim === 'saat' ? '#cfe3ea' : '#1c1405'; e.s.forEach((s, j) => g.fillText(s, 495, y + 49 + j * 48)); }
      else { const ben = e.kim === 'ben', x = ben ? 930 - e.w : 158, h = e.h - 20; g.fillStyle = ben ? '#cdeac0' : '#fbfaf6'; g.beginPath(); g.roundRect(x, y, e.w, h, ben ? [30, 30, 6, 30] : [6, 30, 30, 30]); g.fill(); g.textAlign = 'left'; let yy = y + 60; if (!ben) { gemi(106, y + 40, 40, ...GEM[e.kim]); g.font = `700 36px ${F}`; g.fillStyle = GEM[e.kim][0]; g.fillText(e.kim, x + PAY, y + 50); yy += 48; } g.font = `400 51px ${F}`; g.fillStyle = '#14212a'; e.s.forEach((s, j) => g.fillText(s, x + PAY, yy + j * 63)); }
      g.restore(); }
    if (yaziyor) { const yy = 1318; gemi(106, yy + 32, 34, ...GEM[yaziyor[1]]); g.fillStyle = '#fbfaf6'; g.beginPath(); g.roundRect(158, yy, 150, 66, 30); g.fill(); for (let i = 0; i < 3; i++) daire(g, 200 + i * 33, yy + 34 - Math.max(0, Math.sin(t * 11 - i)) * 9, 8, '#7a8a92'); }
    // üst çubuk
    g.fillStyle = '#0a2432'; g.fillRect(-30, -30, W + 60, 372); gemi(114, 254, 48, '#4a78b5', 1); g.textAlign = 'left'; g.fillStyle = '#fff'; g.font = `700 46px ${F}`; g.fillText('North Atlantic, April 1912', 186, 246); g.font = `400 34px ${F}`; g.fillStyle = '#9fc3d1'; const kap = t > SON && t < SAB;
    g.fillText(gece > .5 ? (kap ? 'Titanic: no signal' : 'you are asleep') : "you're the radio operator on the Californian", 186, 294); if (gece > .05) { g.globalAlpha = gece; daire(g, 885, 252, 30, '#f0d58a'); daire(g, 899, 243, 27, '#0a2432'); g.globalAlpha = 1; }
    vida(g, 1010, 60, 13); g.fillStyle = `rgba(1,8,14,${gece * .36})`; g.fillRect(-30, 342, W + 60, H); g.restore();
    const n = L.filter(e => t >= e.t && e.t > UY && !['saat', 'bilgi', 'ben'].includes(e.kim)).length; if (gece > .3 && n) { g.font = `700 36px ${F}`; const m = n + ' unread', w = g.measureText(m).width + 44; g.fillStyle = '#d9463b'; g.beginPath(); g.roundRect(930 - w, 318, w, 54, 27); g.fill(); g.fillStyle = '#fff'; g.textAlign = 'center'; g.fillText(m, 930 - w / 2, 357); }
  }
  return { canvas: cv, ciz };
}
