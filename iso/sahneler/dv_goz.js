// Göz testi: ayak sesi yanılması, eşit gri kare, hareketle körlük. Op-art.
import { W, H, PI, kl, lin, sm, mix, yeni, yazi, vida, daire } from './dv_2d.js';
export const Z = { b2: 15.2, b3: 26.4, son: 48 };
export async function kur(cfg) {
  const [cv, g] = yeni(), F = 'Rockwell'; const A = cfg.anlat, st = { font: F, boy: 66, x: 505, en: 800 };
  const uc = (t, T, a, b) => { const u = ((t / T) % 2 + 2) % 2, k = u < 1 ? u : 2 - u; return mix(a, b, k); };
  function bir(t) { const cz = 1 - sm(7.5, 7.9, t) + sm(12.6, 13, t); g.fillStyle = '#e9e4d6'; g.fillRect(0, 0, W, H); if (cz > 0) { g.globalAlpha = cz; g.fillStyle = '#141414'; for (let x = 0; x < W; x += 60) g.fillRect(x, 460, 30, 920); g.globalAlpha = 1; }
    g.fillStyle = '#141414'; g.fillRect(0, 448, W, 12); g.fillRect(0, 1380, W, 12); const x = uc(t, 7.4, 60, 800); g.fillStyle = '#ffe94a'; g.fillRect(x, 700, 120, 60); g.fillStyle = '#10206b'; g.fillRect(x, 1060, 120, 60); vida(g, 985, 1470, 16);
    yazi(g, t, [[A[0], 3.2, "They're taking turns, right?"], [3.4, 6.3, 'Watch closely'], [A[1], 9.8, 'Now without the stripes'], [A[2], 12.5, 'Same speed. The whole time.'], [12.6, 15.1, 'You know it now. Still happens.']], { ...st, renk: '#141414', y: 330 }); }
  function iki(t) { const ac = sm(21.9, 22.5, t), gr = g.createLinearGradient(0, 0, W, 0), k = v => { const c = Math.round(mix(v, 128, 0)); return `rgb(${c},${c},${c})`; }; gr.addColorStop(0, k(18)); gr.addColorStop(1, k(238)); g.fillStyle = '#b8423a'; g.fillRect(0, 0, W, H); g.globalAlpha = 1 - ac; g.fillStyle = gr; g.fillRect(0, 460, W, 920); g.globalAlpha = 1;
    const x = uc(t - Z.b2, 2.6, 70, 850); g.fillStyle = 'rgb(128,128,128)'; if (ac > 0) for (let i = 0; i < 6; i++) { g.globalAlpha = ac * .999; g.fillRect(40 + i * 170, 845, 150, 150); } g.globalAlpha = 1; g.fillRect(x, 845, 150, 150); vida(g, 94, 1470, 16);
    yazi(g, t, [[A[3], 18.2, 'When does this square change colour?'], [18.4, 21.8, 'Darker? Lighter?'], [A[4], 26.3, 'It never did.']], { ...st, renk: '#ffe9d6', y: 320 }); }
  function uc3(t) { g.fillStyle = '#050508'; g.fillRect(0, 0, W, H); const cx = W / 2, cy = 850, sol = 1 - sm(A[7] - .1, A[7] + .15, t), a = t * 1.15; if (sol > 0) { g.save(); g.globalAlpha = sol; g.translate(cx, cy); g.rotate(a); g.strokeStyle = '#2f62ff'; g.lineWidth = 9; for (let i = -3; i <= 3; i++) for (let j = -3; j <= 3; j++) { const x = i * 128, y = j * 128; g.beginPath(); g.moveTo(x - 30, y); g.lineTo(x + 30, y); g.moveTo(x, y - 30); g.lineTo(x, y + 30); g.stroke(); } g.restore(); }
    daire(g, cx, cy, 46, '#050508'); daire(g, cx, cy, Math.sin(t * 12) > 0 ? 13 : 10, '#fff'); for (const an of [-PI / 2, PI / 6, PI * 5 / 6]) daire(g, cx + Math.cos(an) * 235, cy + Math.sin(an) * 235, 13, '#ffe600');
    vida(g, 960, 330, 14); const l = Math.ceil(A[7] - t); if (t > 31.5 && l > 0) { g.fillStyle = '#8a8fa8'; g.font = `700 60px ${F}`; g.textAlign = 'center'; g.fillText(l, cx, 1390); }
    yazi(g, t, [[A[5], 31.4, 'Stare at the white dot. Do not move your eyes.'], [A[6], 41, 'Where did the yellow dots go?'], [A[7], 48.2, 'They never left. How many did you lose?']], { ...st, renk: '#fff', x: 540, y: 330, boy: 60, en: 760 }); }
  const ciz = t => t < Z.b2 ? bir(t) : t < Z.b3 ? iki(t) : uc3(t); return { canvas: cv, ciz };
}
