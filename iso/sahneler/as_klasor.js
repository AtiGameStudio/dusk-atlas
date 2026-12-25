// Asecko Studio · Paylaşılan Klasör: iki kişi, tek dosya, konuşma yok. Bütün diyalog dosya adında.
import { W, H, yeni, sm, kl, mix } from './dv_2d.js';
const F = '"Segoe UI", sans-serif', KIM = { S: ['Selin', '#0f8a5f'], M: ['Müdür', '#c2321f'] };
export async function kur(cfg) {
  const [c, g] = yeni(), A = cfg.ad_akis; // [t, kim, ad, saat, renk?]
  const yuv = (x, y, w, h, r, f, s) => { g.beginPath(); g.roundRect(x, y, w, h, r); if (f) { g.fillStyle = f; g.fill(); } if (s) { g.strokeStyle = s; g.lineWidth = 3; g.stroke(); } };
  const bol = (m, en) => { const L = []; let s = ''; for (const p of m.split(/(?<=[_.])/)) { if (g.measureText(s + p).width > en && s) { L.push(s); s = p; } else s += p; } L.push(s); return L; };
  function imlec(x, y, k, b) { const [ad, renk] = KIM[k]; g.save(); g.translate(x, y); g.scale(b, b); g.shadowColor = 'rgba(0,0,0,.35)'; g.shadowBlur = 10; g.shadowOffsetY = 4; g.fillStyle = renk; g.strokeStyle = '#fff'; g.lineWidth = 4; g.beginPath(); g.moveTo(0, 0); g.lineTo(0, 62); g.lineTo(15, 48); g.lineTo(27, 74); g.lineTo(39, 68); g.lineTo(28, 43); g.lineTo(48, 42); g.closePath(); g.stroke(); g.shadowColor = 'transparent'; g.fill(); g.font = `600 38px ${F}`; const w = g.measureText(ad).width + 36; yuv(38, 74, w, 58, 10, renk); g.fillStyle = '#fff'; g.textAlign = 'left'; g.fillText(ad, 56, 116); g.restore(); }
  function dosya(x, y, renk, pdf, sil) { g.save(); g.translate(x, y); g.globalAlpha = 1 - sil; g.shadowColor = 'rgba(0,0,0,.22)'; g.shadowBlur = 26; g.shadowOffsetY = 10; g.fillStyle = '#fff'; g.beginPath(); g.moveTo(-150, -200); g.lineTo(80, -200); g.lineTo(150, -130); g.lineTo(150, 200); g.lineTo(-150, 200); g.closePath(); g.fill(); g.shadowColor = 'transparent'; g.fillStyle = '#d9dee2'; g.beginPath(); g.moveTo(80, -200); g.lineTo(80, -130); g.lineTo(150, -130); g.fill();
    if (pdf) { g.fillStyle = '#c9d0d5'; for (let i = 0; i < 8; i++) g.fillRect(-112, -96 + i * 26, i === 7 ? 110 : i % 3 === 1 ? 190 : 222, 9); g.strokeStyle = '#26438f'; g.lineWidth = 5; g.beginPath(); g.moveTo(20, 158); g.bezierCurveTo(40, 110, 52, 180, 66, 140); g.bezierCurveTo(78, 118, 80, 172, 112, 138); g.stroke(); }
    else { g.fillStyle = renk; g.fillRect(-116, -92, 232, 150); g.fillStyle = 'rgba(255,255,255,.92)'; g.fillRect(-96, -66, 120, 18); g.fillRect(-96, -36, 78, 9); g.fillRect(-96, -18, 92, 9); [40, 66, 52, 92].forEach((h, i) => g.fillRect(22 + i * 22, 42 - h, 14, h)); g.fillStyle = '#c9d0d5'; g.fillRect(-116, 84, 232, 9); g.fillRect(-116, 106, 170, 9); g.fillRect(-116, 128, 204, 9); }
    g.restore(); }
  const YER = { S: [690, 1130], M: [250, 1170] };
  function ciz(t) {
    let i = 0; while (i < A.length - 1 && t >= A[i + 1][0]) i++; const [t0, k, ad, saat, , o = {}] = A[i], onc = A[i - 1], u = t - t0, hiz = o.hiz || 26, n = ad.length;
    const saatN = +saat.split(':')[0], gece = saatN >= 20 || saatN < 6 ? 1 : 0, dk = cfg.gece ? sm(cfg.gece[0], cfg.gece[0] + 1, t) * (1 - sm(cfg.gece[1], cfg.gece[1] + 1, t)) : 0; const kr = (a, b) => `rgb(${a.map((v, j) => Math.round(mix(v, b[j], dk))).join()})`;
    g.fillStyle = kr([206, 216, 222], [28, 33, 42]); g.fillRect(0, 0, W, H); const zem = kr([250, 251, 252], [44, 50, 61]), yz = kr([26, 31, 36], [236, 240, 244]), sol = kr([96, 106, 114], [160, 170, 182]);
    // pencere kenarları ekran dışında: izleyici klasörün içinde
    g.fillStyle = zem; g.fillRect(0, 330, W, 1190); g.fillStyle = kr([234, 239, 242], [35, 41, 51]); g.fillRect(0, 190, W, 140); g.fillStyle = kr([240, 179, 45], [214, 156, 40]); yuv(60, 232, 70, 52, 7, g.fillStyle); yuv(60, 222, 34, 20, 6, g.fillStyle);
    g.textAlign = 'left'; g.fillStyle = yz; g.font = `600 44px ${F}`; g.fillText('Ortak  ›  Sunum', 154, 275); g.font = `400 34px ${F}`; g.fillStyle = sol; g.fillText(o.oge || '1 öğe', 790, 273);
    // dosya
    const R1 = A.slice(0, i + 1).reverse().find(a => a[4])?.[4] || '#2b62c4', dv = cfg.sil || [99, 99, 99], pdf = t >= dv[1], sil = t < dv[0] ? 0 : t < dv[1] ? sm(dv[0], dv[0] + .25, t) : 1 - sm(dv[1], dv[1] + .3, t); const sars = o.sars && u > n / hiz && u < n / hiz + .4 ? Math.sin(u * 70) * 10 * (1 - (u - n / hiz) / .4) : 0;
    dosya(480 + sars, 620, R1, pdf, sil);
    // ad alanı: eski ad seçilir, silinir, yenisi harf harf
    if (sil < 1) { g.globalAlpha = 1 - sil; const bek = onc && !o.anlik ? .32 : 0, secili = onc && !o.anlik && u < bek, m = secili ? onc[2] : ad.slice(0, Math.max(0, Math.floor((u - bek) * hiz))), yaz = u < bek + n / hiz + .25; g.font = `600 68px ${F}`; g.textAlign = 'center'; const L = bol(m || ' ', 800), y0 = 925;
      if (yaz) yuv(56, y0 - 78, 850, Math.max(1, L.length) * 82 + 34, 8, kr([255, 255, 255], [30, 35, 44]), KIM[k][1]); L.forEach((s, j) => { const w = g.measureText(s).width; if (secili) { g.fillStyle = KIM[k][1]; g.fillRect(480 - w / 2 - 4, y0 - 60 + j * 82, w + 8, 80); } g.fillStyle = secili ? '#fff' : yz; g.fillText(s, 480, y0 + j * 82); if (yaz && !secili && j === L.length - 1 && (u * 2.5 % 1 < .6 || u < bek + n / hiz)) { g.fillStyle = KIM[k][1]; g.fillRect(480 + w / 2 + 6, y0 - 56 + j * 82, 6, 72); } }); g.globalAlpha = 1; }
    // kimin, ne zaman
    g.fillStyle = kr([220, 226, 230], [58, 65, 78]); g.fillRect(60, 1318, 840, 3); g.textAlign = 'left'; g.font = `400 40px ${F}`; g.fillStyle = sol; g.fillText('Son değiştiren', 60, 1384); g.fillStyle = KIM[k][1]; g.beginPath(); g.arc(366, 1371, 15, 0, 7); g.fill(); g.font = `600 40px ${F}`; g.fillStyle = yz; g.fillText(KIM[k][0], 394, 1384); g.textAlign = 'right'; g.font = `600 56px ${F}`; g.fillText(saat, 900, 1390);
    // iki imleç: işi olan dosyaya gelir, diğeri kenarda bekler
    for (const q of ['M', 'S']) { if (t < (cfg.gel?.[q] ?? 0)) continue; const b = YER[q], hed = [q === 'S' ? 640 : 250, q === 'S' ? 640 : 660]; const onk = onc && onc[1]; let v = q === k ? (onk === k ? 1 : sm(-.05, .22, u)) : onk === q ? 1 - sm(0, .3, u) : 0; const x = mix(b[0], hed[0], v) + Math.sin(t * .9 + (q === 'S' ? 1 : 4)) * 14, y = mix(b[1], hed[1], v) + Math.cos(t * 1.1 + (q === 'S' ? 2 : 0)) * 9; imlec(x, y, q, u < .12 && q === k ? .9 : 1); }
  }
  return { canvas: c, ciz };
}
