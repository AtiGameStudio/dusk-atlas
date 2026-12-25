// One Screw Left 2B sahne yardımcıları (1080x1920). Shorts güvenli alanı: x 60–930, y 190–1420.
export const W = 1080, H = 1920, PI = Math.PI;
export const kl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), lin = (a, b, x) => kl((x - a) / (b - a)), sm = (a, b, x) => { const u = lin(a, b, x); return u * u * (3 - 2 * u); }, mix = (a, b, u) => a + (b - a) * u;
export const rnd = s => () => { s = (Math.imul(s >>> 0, 1664525) + 1013904223) >>> 0; return s / 4294967296; };
export const egri = (k, t) => { if (t <= k[0][0]) return k[0][1]; for (let i = 1; i < k.length; i++) if (t <= k[i][0]) return mix(k[i - 1][1], k[i][1], sm(k[i - 1][0], k[i][0], t)); return k[k.length - 1][1]; };
export function yeni(w = W, h = H) { const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); return [c, g]; }
export function satirla(g, m, en) { const l = []; for (const p of m.split('\n')) { let s = ''; for (const k of p.split(' ')) { const d = s ? s + ' ' + k : k; if (g.measureText(d).width > en && s) { l.push(s); s = k; } else s = d; } l.push(s); } return l; }
// L: [[bas, son, metin], ...]; stil {font, boy, renk, x, y (ilk satır), en, hiza, ara, zemin, pay}
export function yazi(g, t, L, o) { for (const [a, b, m, ek] of L) { const v = sm(a, a + .18, t) * (1 - sm(b - .18, b, t)); if (v <= 0) continue; const p = { ...o, ...ek }; g.save(); g.globalAlpha = v; g.font = `${p.kalin ?? 700} ${p.boy}px ${p.font}`; g.textAlign = p.hiza || 'center'; g.textBaseline = 'alphabetic'; const S = satirla(g, m, p.en), ar = p.boy * (p.ara || 1.16);
  const yy = p.y - (p.orta ? (S.length - 1) * ar / 2 : 0); if (p.zemin) { const w = Math.max(...S.map(s => g.measureText(s).width)) + (p.pay || 44) * 2, x = p.hiza === 'left' ? p.x - (p.pay || 44) : p.x - w / 2; g.fillStyle = p.zemin; g.beginPath(); g.roundRect(x, yy - p.boy * 1.05, w, ar * (S.length - 1) + p.boy * 1.5, p.kose ?? 14); g.fill(); }
  g.fillStyle = p.renk; S.forEach((s, i) => g.fillText(s, p.x, yy + i * ar)); g.restore(); } }
export function vida(g, x, y, r = 16, a = .6) { g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = '#d6281a'; g.beginPath(); g.arc(0, 0, r, 0, 7); g.fill(); g.fillStyle = '#1a0d0a'; g.fillRect(-r * .72, -r * .16, r * 1.44, r * .32); g.restore(); }
export const daire = (g, x, y, r, c) => { g.fillStyle = c; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); };
