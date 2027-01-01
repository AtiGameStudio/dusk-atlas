// On bir deniz feneri: i'nci fener döngüde (20-i) tur atar; hepsi yalnız başta/sonda yüzünü bize döner. Kusursuz döngü.
import { W, H, PI, kl, lin, sm, mix, rnd, yeni, yazi, vida, daire } from './dv_2d.js';
export const N = 11, D = 40; export const tur = i => 20 - i;
export async function kur(cfg) {
  const [cv, g] = yeni(), [arka, a] = yeni(), r = rnd(21), RK = ['#ffd76b', '#ffc06b', '#ffa877', '#ff9092', '#f583b0', '#d982cf', '#b18be8', '#8b9bf5', '#73b4f3', '#6bcde3', '#79e0c4'];
  const gr = a.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, '#070b1f'); gr.addColorStop(.45, '#14254a'); gr.addColorStop(1, '#0a1a33'); a.fillStyle = gr; a.fillRect(0, 0, W, H); for (let i = 0; i < 260; i++) { a.globalAlpha = .2 + r() * .7; daire(a, r() * W, r() * 420, .8 + r() * 1.7, '#fff'); } a.globalAlpha = 1;
  const P = [...Array(N)].map((_, i) => ({ x: 540 + Math.sin(i * 1.9 + .6) * mix(120, 330, i / (N - 1)), y: 330 + i * 104 + (i > 7 ? (i - 7) * 8 : 0), s: mix(.42, 1.12, i / (N - 1)) }));
  const deniz = (y, i) => { a.fillStyle = `rgba(${10 + i * 2},${34 + i * 6},${70 + i * 8},.5)`; a.beginPath(); a.moveTo(0, H); a.lineTo(0, y); for (let x = 0; x <= W; x += 12) a.lineTo(x, y + Math.sin(x * .013 + i * 2) * 7 + Math.sin(x * .031 + i) * 4); a.lineTo(W, H); a.fill(); };
  P.forEach((p, i) => { deniz(p.y + 34 * p.s, i); const s = p.s; a.save(); a.translate(p.x, p.y); a.scale(s, s); a.fillStyle = '#04081a'; a.beginPath(); a.ellipse(0, 106, 120, 26, 0, 0, 7); a.fill(); a.beginPath(); a.moveTo(-70, 104); a.quadraticCurveTo(-30, 66, 20, 82); a.quadraticCurveTo(70, 74, 92, 106); a.fill();
    for (let k = 0; k < 5; k++) { const w0 = 15 + k * 2.6, w1 = 15 + (k + 1) * 2.6; a.fillStyle = k % 2 ? '#d9d4c5' : '#a8473c'; a.beginPath(); a.moveTo(-w0, 14 + k * 16); a.lineTo(w0, 14 + k * 16); a.lineTo(w1, 30 + k * 16); a.lineTo(-w1, 30 + k * 16); a.fill(); a.fillStyle = 'rgba(4,8,26,.45)'; a.fillRect(w0 * .2, 14 + k * 16, w0, 16.5); } a.fillStyle = '#04081a'; a.fillRect(-20, 10, 40, 5); a.beginPath(); a.moveTo(-14, -12); a.lineTo(0, -26); a.lineTo(14, -12); a.fill(); a.restore(); });
  vida(a, P[8].x + 60, P[8].y + 104, 10);
  function ciz(t) { g.globalCompositeOperation = 'source-over'; g.drawImage(arka, 0, 0); g.globalCompositeOperation = 'lighter';
    const hep = Math.max(0, 1 - Math.min(t, D - t) / .9);
    for (let i = 0; i < N; i++) { const p = P[i], an = (t / D * tur(i) % 1) * 2 * PI, bak = Math.cos(an), yan = Math.sin(an), s = p.s; // bak=1 → bize
      for (const y of [1, -1]) { const L = Math.abs(yan) * 900 * s + 60, b = y * bak, w = mix(16, 150, .5 + .5 * b) * s, xx = p.x + y * yan * L, yy = p.y + b * 70 * s, G = g.createLinearGradient(p.x, p.y, xx, yy), k = Math.round((b > 0 ? .62 : .3) * 255).toString(16).padStart(2, '0'); G.addColorStop(0, RK[i] + k); G.addColorStop(1, RK[i] + '00'); g.fillStyle = G; g.beginPath(); g.moveTo(p.x, p.y - 4 * s); g.lineTo(xx, yy - w); g.lineTo(xx, yy + w); g.lineTo(p.x, p.y + 4 * s); g.fill(); }
      const vur = Math.pow(Math.max(0, bak), 26), R = (26 + vur * 170 + hep * 40) * s, Q = g.createRadialGradient(p.x, p.y, 0, p.x, p.y, R); Q.addColorStop(0, '#ffffff'); Q.addColorStop(.16, RK[i]); Q.addColorStop(.4, RK[i] + '55'); Q.addColorStop(1, RK[i] + '00'); g.globalAlpha = .45 + .55 * vur; g.fillStyle = Q; g.beginPath(); g.arc(p.x, p.y, R, 0, 7); g.fill();
      if (vur > .02) { g.globalAlpha = vur * .5; const yy = p.y + 128 * s; g.fillStyle = RK[i]; for (let k = 0; k < 5; k++) g.fillRect(p.x - (60 - k * 9) * s + Math.sin(t * 5 + k + i) * 8, yy + k * 9 * s, (120 - k * 18) * s, 3.4 * s); } g.globalAlpha = 1; }
    if (hep > 0) { g.globalAlpha = hep * .12; g.fillStyle = '#fff3d0'; g.fillRect(0, 0, W, H); g.globalAlpha = 1; } g.globalCompositeOperation = 'source-over';
    const st = { font: 'Garamond', boy: 58, renk: '#fdf3dc', x: 505, y: 215, en: 860 }; yazi(g, t, [[.5, 4.2, 'On bir fener. Her biri ötekinden biraz yavaş dönüyor.'], [4.5, 8.5, 'Hepsi aynı anda sana yalnız bir kez bakacak.'], [27, 31, 'On saniye kaldı']], st);
  } return { canvas: cv, ciz };
}
