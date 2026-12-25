// Halifax 1917: Vince Coleman'ın son telgrafı. Anlatıcı yok; mors tıkırtısı, pencere, telgraf kâğıdı. İki renk siluet.
import { W, H, PI, kl, lin, sm, mix, rnd, yeni, yazi, vida, daire } from './dv_2d.js';
export async function kur(cfg) {
  const [cv, g] = yeni(), F = '"Courier New"', T = cfg.tik, H0 = cfg.harf, BIT = cfg.bitis, PAT = BIT + 1.6, KOR = '#101820', AC = '#d9cdb4';
  const metin = H0.map(h => h[1]).join(''), sat = []; { let s = ''; for (const k of metin.split(' ')) { if ((s + ' ' + k).trim().length > 25) { sat.push(s); s = k; } else s = (s + ' ' + k).trim(); } sat.push(s); }
  const [oda, a] = yeni(); { // duvar + pencere boşluğu
    a.fillStyle = KOR; a.fillRect(0, 0, W, H); a.globalCompositeOperation = 'destination-out'; a.fillRect(150, 400, 720, 460); a.globalCompositeOperation = 'source-over'; a.fillStyle = '#1b2731'; a.fillRect(120, 370, 780, 30); a.fillRect(120, 860, 780, 44); a.fillRect(120, 370, 30, 510); a.fillRect(870, 370, 30, 510); a.fillRect(498, 400, 22, 460); a.fillRect(150, 590, 720, 18); a.fillStyle = '#1a242d'; a.fillRect(0, 1440, W, 480); a.fillStyle = '#26333e'; a.fillRect(0, 1440, W, 10); vida(a, 885, 385, 11); }
  function dis(t) { const y = sm(0, PAT, t), gr = g.createLinearGradient(0, 250, 0, 860); gr.addColorStop(0, '#6f8796'); gr.addColorStop(1, '#c9b9a0'); g.fillStyle = gr; g.fillRect(140, 240, 740, 630); const r = rnd(4), sx = 640, sy = 742; // duman
    for (let i = 0; i < 90; i++) { const o = r(), u = (o + t * .035) % 1, k = u * (.55 + y * .6), w = 26 + u * 150 * (.5 + y); g.fillStyle = `rgba(${mix(60, 30, y)},${mix(52, 28, y)},${mix(56, 34, y)},${(1 - u) * .5})`; g.beginPath(); g.arc(sx - u * 260 + Math.sin(i * 3 + t * .8 + u * 9) * 28 * u, sy - k * 560, w * .5, 0, 7); g.fill(); }
    const at = .75 + .25 * Math.sin(t * 13) * Math.sin(t * 7.3), G = g.createRadialGradient(sx, sy, 0, sx, sy, 130 + y * 150); G.addColorStop(0, `rgba(255,150,50,${(.5 + y * .5) * at})`); G.addColorStop(1, 'rgba(255,90,20,0)'); g.fillStyle = G; g.fillRect(140, 240, 740, 630);
    g.fillStyle = '#3a4a56'; g.fillRect(140, 770, 740, 100); g.fillStyle = '#54636d'; g.beginPath(); g.moveTo(140, 772); for (let x = 140; x <= 880; x += 20) g.lineTo(x, 758 - Math.abs(Math.sin(x * .011)) * 34); g.lineTo(880, 772); g.fill(); g.fillStyle = `rgba(255,140,50,${.5 * at})`; for (let i = 0; i < 9; i++) g.fillRect(sx - 60 + Math.sin(t * 3 + i) * 12, 778 + i * 9, 110 - i * 9, 3);
    g.fillStyle = '#161d24'; g.beginPath(); g.moveTo(sx - 95, 748); g.lineTo(sx + 100, 748); g.lineTo(sx + 78, 782); g.lineTo(sx - 78, 782); g.fill(); g.fillRect(sx - 20, 712, 50, 38); g.fillRect(sx - 2, 680, 14, 40); g.fillRect(sx - 66, 690, 5, 60); g.fillRect(sx + 66, 690, 5, 60); }
  const bas = t => { for (const [a, b] of T) if (t >= a && t < b) return 1; return 0; };
  function kagit(x, y, t) { g.save(); g.translate(x, y); g.rotate(-.035); g.fillStyle = 'rgba(0,0,0,.4)'; g.fillRect(-322, -188, 690, 390); g.fillStyle = AC; g.fillRect(-335, -200, 690, 390); g.fillStyle = '#7d2f26'; g.font = `700 24px ${F}`; g.textAlign = 'left'; g.fillText('CANADIAN GOVERNMENT RAILWAYS', -305, -160); g.fillRect(-305, -146, 630, 2); let n = 0; for (const h of H0) if (h[0] <= t) n++; let k = n; g.fillStyle = '#1b1714'; g.font = `700 41px ${F}`; sat.forEach((s, i) => { const p = s.slice(0, Math.max(0, k)); k -= s.length + 1; g.fillText(p, -305, -92 + i * 50); }); g.restore(); }
  function ciz(t) { const pat = t - PAT; g.fillStyle = '#000'; g.fillRect(0, 0, W, H);
    if (pat < 0) { dis(t); g.drawImage(oda, 0, 0); // pencere ışığı masaya
      g.fillStyle = 'rgba(217,190,150,.10)'; g.beginPath(); g.moveTo(150, 1450); g.lineTo(870, 1450); g.lineTo(1080, 1920); g.lineTo(-40, 1920); g.fill();
      // adam silueti (sağda, sırtı dönük) + kol
      g.fillStyle = '#080c11'; g.beginPath(); g.moveTo(1080, 1450); g.lineTo(1080, 760); g.quadraticCurveTo(1000, 700, 930, 800); g.quadraticCurveTo(850, 860, 838, 1020); g.lineTo(800, 1250); g.lineTo(830, 1450); g.fill(); daire(g, 960, 690, 92, '#080c11'); g.fillRect(872, 610, 176, 22); g.fillRect(894, 560, 130, 60);
      const b = bas(t), py = 1392 + b * 7; g.lineCap = 'round'; g.strokeStyle = '#080c11'; g.lineWidth = 60; g.beginPath(); g.moveTo(880, 1040); g.lineTo(905, 1330); g.lineTo(720, py - 24); g.stroke(); g.lineWidth = 26; g.beginPath(); g.moveTo(720, py - 24); g.lineTo(662, py - 4); g.stroke();
      // maniple
      g.fillStyle = '#5b4526'; g.fillRect(470, 1418, 260, 26); g.fillStyle = '#b8893f'; g.fillRect(500, 1396, 16, 24); g.save(); g.translate(560, 1392); g.rotate(b * .035 - .02); g.fillRect(-70, -5, 170, 10); g.fillStyle = '#080c11'; g.beginPath(); g.ellipse(98, -10, 24, 9, 0, 0, 7); g.fill(); g.restore(); g.fillStyle = '#b8893f'; g.fillRect(553, 1386, 14, 34); if (b) { const G = g.createRadialGradient(500, 1392, 0, 500, 1392, 50); G.addColorStop(0, 'rgba(255,240,190,.9)'); G.addColorStop(1, 'rgba(255,200,90,0)'); g.fillStyle = G; g.fillRect(440, 1330, 120, 120); }
      // telgraf kâğıdı
      kagit(400, 1130, t);

      yazi(g, t, [[.2, 3.6, 'HALIFAX, 6 DECEMBER 1917'], [3.9, 8.6, 'A burning munitions ship is drifting to the pier'], [9, 14, 'This dispatcher had already left. He came back.'], [15, 21, '300 people are on the next train']], { font: F, boy: 46, renk: '#ece2cb', x: 505, y: 250, en: 800 });
    } else if (pat < 2.4) { const k = 1 - sm(.12, 2.2, pat); g.fillStyle = `rgb(${255 * k | 0},${246 * k | 0},${226 * k | 0})`; g.fillRect(0, 0, W, H); }
    else { yazi(g, pat, [[3.0, 6.6, '9:04 a.m.\nThe line went dead.'], [6.9, 11.2, 'Train No. 10 stopped short of the city.'], [11.5, 17, 'Vince Coleman was 45. His telegraph key is in a museum in Halifax.']], { font: F, boy: 54, renk: '#ece2cb', x: 505, y: 420, en: 800, orta: true }); const pk = sm(3.2, 5, pat); g.globalAlpha = pk; kagit(505 - 10, 960, 1e9); g.globalAlpha = 1; if (pat > 11.5) vida(g, 505, 1260, 11); } }
  return { canvas: cv, ciz };
}
