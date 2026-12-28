// Bakakaldın 1: izleyici topu sayarken arkadaki sokakta 7 şey yavaşça değişir. Son kare = ilk kare.
import { W, H, sm, mix, kl, rnd, yeni, yazi, daire } from './dv_2d.js';
export async function kur(cfg) {
  const [cv, g] = yeni(), F = 'Trebuchet MS', S = cfg.sekme, D = cfg.degisim, Y0 = 1385, X = cfg.xler;
  const renk = (a, b, u) => { const p = s => [1, 3, 5].map(i => parseInt(s.slice(i, i + 2), 16)), A = p(a), B = p(b); return `rgb(${A.map((v, i) => Math.round(mix(v, B[i], u))).join()})`; };
  // elle kesilmiş kenar: köşeler ve kenar ortaları sabit tohumla kayar
  const kes = (x, y, w, h, c, s = 1, k = 5) => { const r = rnd(s * 977 + 13), q = () => (r() - .5) * k; g.fillStyle = c; g.beginPath(); const P = [[x, y], [x + w * .47, y], [x + w, y], [x + w, y + h * .55], [x + w, y + h], [x + w * .52, y + h], [x, y + h], [x, y + h * .45]]; P.forEach((p, i) => g[i ? 'lineTo' : 'moveTo'](p[0] + q(), p[1] + q())); g.closePath(); g.fill(); };
  const kat = (a, f) => { if (a <= .002) return; g.save(); g.globalAlpha = a; f(); g.restore(); };
  const [doku, dg] = yeni(); { const r = rnd(77); for (let i = 0; i < 26000; i++) { dg.fillStyle = r() > .5 ? 'rgba(255,255,255,.075)' : 'rgba(30,10,0,.085)'; dg.fillRect(r() * W, r() * H, 1 + r() * 4, 1 + r() * 2); } }
  const pencere = (x, s) => { kes(x - 12, 548, 194, 254, '#f4ead2', s); kes(x, 560, 170, 230, '#2c3f55', s + 1); kes(x + 80, 560, 9, 230, '#f4ead2', s + 2, 2); kes(x, 664, 170, 9, '#f4ead2', s + 3, 2); kes(x - 22, 800, 214, 20, '#cbb98f', s + 4); };
  function kedi() { g.fillStyle = '#2b2522'; g.beginPath(); g.ellipse(0, -52, 40, 54, 0, 0, 7); g.fill(); g.beginPath(); g.arc(0, -118, 32, 0, 7); g.fill(); g.beginPath(); g.moveTo(-30, -128); g.lineTo(-27, -170); g.lineTo(-4, -146); g.lineTo(6, -146); g.lineTo(27, -170); g.lineTo(30, -128); g.fill(); g.strokeStyle = '#2b2522'; g.lineWidth = 15; g.lineCap = 'round'; g.beginPath(); g.moveTo(30, -14); g.quadraticCurveTo(82, -10, 66, -66); g.stroke(); daire(g, -11, -120, 6, '#f2cf3f'); daire(g, 12, -120, 6, '#f2cf3f'); }
  function tavuk() { g.fillStyle = '#fbf6ea'; g.beginPath(); g.ellipse(4, -66, 58, 42, -.15, 0, 7); g.fill(); g.beginPath(); g.moveTo(40, -88); g.lineTo(88, -128); g.lineTo(66, -56); g.fill(); g.beginPath(); g.ellipse(-36, -108, 23, 38, .25, 0, 7); g.fill(); g.fillStyle = '#d8342b'; for (const [x, y] of [[-48, -146], [-36, -152], [-24, -146]]) daire(g, x, y, 10, '#d8342b'); g.fillStyle = '#eda22b'; g.beginPath(); g.moveTo(-56, -122); g.lineTo(-84, -112); g.lineTo(-56, -104); g.fill(); daire(g, -42, -122, 5, '#1c1512'); g.strokeStyle = '#eda22b'; g.lineWidth = 7; g.beginPath(); g.moveTo(-8, -28); g.lineTo(-8, 0); g.moveTo(16, -28); g.lineTo(16, 0); g.stroke(); }
  const tabela = m => { g.fillStyle = '#fff4d8'; g.font = `700 92px ${F}`; g.textAlign = 'center'; [...m].forEach((c, i) => { g.save(); g.translate(540 + (i - (m.length - 1) / 2) * 86, 938 + [2, -3, 1, 4, -2, 2][i]); g.rotate([.02, -.03, .01, .03, -.02, .015][i]); g.fillText(c, 0, 0); g.restore(); }); };
  function sokak(u) { // u: 7 değişimin ilerlemesi 0..1
    g.fillStyle = renk('#9fd3e6', '#f0a86c', u[0]); g.fillRect(0, 0, W, H);
    kes(-10, 500, 1100, 900, renk('#e8b63e', '#58a59a', u[1]), 1, 8); kes(-10, 478, 1100, 40, '#8c4a2f', 2);
    pencere(110, 10); pencere(455, 20); kat(1 - u[2], () => pencere(800, 30));
    kes(150, 850, 780, 120, '#3a2a4d', 40); kat(1 - u[3], () => tabela('BAKKAL')); kat(u[3], () => tabela('BERBER'));
    for (let i = 0; i < 10; i++) { const x = 130 + i * 82; g.fillStyle = i % 2 ? '#fff4d8' : renk('#d8342b', '#2f56b8', u[4]); g.beginPath(); g.moveTo(x, 974); g.lineTo(x + 82, 974); g.lineTo(x + 84, 1052); g.arc(x + 42, 1052, 42, 0, Math.PI); g.lineTo(x, 1052); g.fill(); }
    kes(180, 1100, 330, 230, '#2c3f55', 50); kes(196, 1240, 298, 90, '#b5713c', 51); for (let i = 0; i < 6; i++) daire(g, 224 + i * 48, 1236 + (i % 2) * 5, 25, i % 2 ? '#e4682c' : '#ef8a35');
    kes(610, 1090, 210, 296, renk('#7a3b24', '#e79ab0', u[5]), 52); daire(g, 790, 1240, 9, '#f2cf3f');
    g.fillStyle = '#b9b0a2'; g.fillRect(0, 1378, W, 542); kes(-10, 1370, 1100, 22, '#8f877b', 60); for (const [x, y, w] of [[0, 1500, 460], [470, 1508, 620], [0, 1660, 250], [262, 1652, 540], [815, 1664, 270], [0, 1816, 640], [655, 1808, 430]]) kes(x, y, w, 7, '#a0978a', x + y, 4);
    g.save(); g.translate(945, 1384); kat(1 - u[6], kedi); kat(u[6], tavuk); g.restore();
  }
  function top(t) { let i = -1; while (i + 1 < S.length && S[i + 1] <= t) i++; const son = i === S.length - 1, a = i < 0 ? S[0] - 1 : S[i], b = son ? a + 1.1 : S[i + 1], v = (t - a) / (b - a), h = 316 * (b - a) ** 2; if (v > 1) return; const x = mix(X[i + 1], X[i + 2] ?? 1250, v), y = Y0 + 70 - 45 - 4 * h * v * (1 - v), e = kl(1 - Math.min(t - a, b - t) / .07) * .2;
    g.fillStyle = `rgba(50,35,30,${.42 - .3 * 4 * v * (1 - v)})`; g.beginPath(); g.ellipse(x, Y0 + 74, 52, 12, 0, 0, 7); g.fill(); g.save(); g.translate(x, y + e * 45); g.scale(1 + e * .7, 1 - e); g.rotate(t * 3); daire(g, 0, 0, 47, '#f7f3ea'); g.fillStyle = '#e0245e'; for (let k = 0; k < 3; k++) { g.beginPath(); g.moveTo(0, 0); g.arc(0, 0, 47, k * 2.094, k * 2.094 + 1.047); g.fill(); } g.restore(); }
  const ILK = Array(7).fill(0), SON = Array(7).fill(1), st = { font: F, renk: '#fff', zemin: '#17131a', boy: 76, x: 495, y: 330, en: 780, kose: 6 }, R = cfg.goster;
  return { canvas: cv, ciz(t) {
    const j = R.filter(a => a <= t).length; sokak(j ? (j % 2 ? ILK : SON) : D.map(([a, b]) => sm(a, b, t))); if (!j) top(t);
    g.drawImage(doku, 0, 0);
    if (j && j <= R.length - 1) yazi(g, 1, [[0, 9, j % 2 ? 'İlk kare' : 'Son kare']], { ...st, y: 1585, boy: 64, zemin: j % 2 ? '#17131a' : '#e0245e' });
    // ilk karede yazı tam görünür: başlangıç eksi
    yazi(g, t, [[-1, cfg.soru, 'Top kaç kere sekiyor?'], [cfg.cevap, cfg.peki, '11. Bildin mi?'], [cfg.peki, R[0], 'Sokakta 7 şey değişti. Kaçını gördün?'], [R[0], cfg.bas, 'Sen topa bakıyordun'], [cfg.bas, cfg.sure + 1, 'Top kaç kere sekiyor?']], st);
  } };
}
