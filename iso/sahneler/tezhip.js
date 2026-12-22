// Esmâ-ül Hüsnâ: her isim için ayrı tezhip gülü (altın geometrik yıldız) dönerek çizilir; ortada Arapça isim, altında okunuş ve anlam.
// cfg.tilavet.altyazi etiket 'esma' satırları "İsim: anlam." ; cfg.esma {isim: arapça}. 1280x720, yumuşak büyütme.
export async function kur(cfg) {
  const W = 1280, H = 720, cv = document.createElement('canvas'); cv.width = W; cv.height = H;
  const c = cv.getContext('2d'), S = cfg.sure, ALT = (cfg.tilavet && cfg.tilavet.altyazi) || [], AR = cfg.esma || {};
  let s = 13; const R = () => (s = (s * 16807) % 2147483647) / 2147483647;
  const SERIF = '"Noto Serif", Georgia, serif', ARAP = '"Noto Naskh Arabic", "Amiri", "Traditional Arabic", "Arabic Typesetting", serif';
  const ss = (a, b, x) => { const k = Math.max(0, Math.min(1, (x - a) / (b - a))); return k * k * (3 - 2 * k); };
  const PAL = [['#0f2a5a', '#2a5aa8', '#3aa3a0'], ['#4a1020', '#a8283a', '#e0a060'], ['#0f3a2a', '#2a7a5a', '#a8c870'], ['#2a1a4a', '#6a4aa0', '#d090c0'], ['#3a2410', '#a8641e', '#e8c070']];
  const ALTIN = '#e2bb5c', ALTIN2 = '#fbe29a';

  // zemin: koyu lacivert + ince altın girih ağı (sabit)
  const zem = document.createElement('canvas'); zem.width = W; zem.height = H; const z = zem.getContext('2d');
  let g = z.createRadialGradient(W / 2, H / 2, 50, W / 2, H / 2, 800); g.addColorStop(0, '#13203a'); g.addColorStop(1, '#05080f'); z.fillStyle = g; z.fillRect(0, 0, W, H);
  z.strokeStyle = 'rgba(226,187,92,.07)'; z.lineWidth = 1;
  for (let y = -60; y < H + 60; y += 120) for (let x = -60; x < W + 60; x += 120) { const ox = (y / 120 % 2) * 60; z.beginPath(); for (let i = 0; i <= 8; i++) { const a = i * Math.PI / 4 + Math.PI / 8, r = i % 2 ? 26 : 60; z.lineTo(x + ox + Math.cos(a) * r, y + Math.sin(a) * r); } z.stroke(); }
  for (let i = 0; i < 300; i++) { z.fillStyle = `rgba(251,226,154,${R() * .08})`; z.fillRect(R() * W, R() * H, 1, 1); }

  function gul(cx, cy, r, n, k, pal, ciz, dolgu, don) {
    c.save(); c.translate(cx, cy); c.rotate(don);
    // dolgu katmanları (yavaşça belirir)
    if (dolgu > 0) {
      c.globalAlpha = dolgu;
      for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; c.fillStyle = pal[i % 2 ? 1 : 0]; c.beginPath(); c.ellipse(Math.cos(a) * r * .78, Math.sin(a) * r * .78, r * .24, r * .1, a, 0, 7); c.fill(); }
      c.fillStyle = pal[0]; c.beginPath(); c.arc(0, 0, r * .56, 0, 7); c.fill();
      c.fillStyle = pal[2]; c.globalAlpha = dolgu * .35; c.beginPath(); for (let i = 0; i <= n * 2; i++) { const a = i / (n * 2) * Math.PI * 2, rr = i % 2 ? r * .42 : r * .56; c.lineTo(Math.cos(a) * rr, Math.sin(a) * rr); } c.fill();
      c.globalAlpha = 1;
    }
    // altın çizgiler: süpürülerek çizilir (açı maskesi)
    c.save(); c.beginPath(); c.moveTo(0, 0); c.arc(0, 0, r * 1.3, -Math.PI / 2, -Math.PI / 2 + ciz * Math.PI * 2); c.closePath(); c.clip();
    c.strokeStyle = ALTIN; c.lineWidth = 2.2; c.shadowColor = 'rgba(251,226,154,.6)'; c.shadowBlur = 6;
    c.beginPath(); c.arc(0, 0, r, 0, 7); c.stroke(); c.beginPath(); c.arc(0, 0, r * 1.07, 0, 7); c.lineWidth = 1; c.stroke(); c.lineWidth = 2.2;
    c.beginPath(); for (let i = 0; i <= n; i++) { const a = (i * k) / n * Math.PI * 2; c.lineTo(Math.cos(a) * r * .95, Math.sin(a) * r * .95); } c.stroke(); // {n/k} yıldızı
    c.beginPath(); c.arc(0, 0, r * .56, 0, 7); c.stroke();
    for (let i = 0; i < n; i++) { const a = i / n * Math.PI * 2; c.beginPath(); c.ellipse(Math.cos(a) * r * .78, Math.sin(a) * r * .78, r * .24, r * .1, a, 0, 7); c.stroke();
      c.fillStyle = ALTIN2; c.beginPath(); c.arc(Math.cos(a + Math.PI / n) * r * 1.03, Math.sin(a + Math.PI / n) * r * 1.03, 2.5, 0, 7); c.fill(); }
    c.restore(); c.restore();
  }

  // bölümler
  const OG = ALT.map(([t0, t1, e, y], i) => { const [ad, ...m] = y.split(':'); return { t0, t1: ALT[i + 1] ? ALT[i + 1][0] : S, e, ad: ad.trim(), m: m.join(':').trim().replace(/\.$/, ''), y }; });
  let sira = 0; OG.forEach(o => { if (o.e === 'esma') o.no = ++sira; });

  function baslik(a, t) {
    c.globalAlpha = a; c.textAlign = 'center';
    gul(W / 2, 330, 210, 16, 7, PAL[0], 1, .9, t * .02);
    c.fillStyle = 'rgba(5,8,15,.55)'; c.beginPath(); c.arc(W / 2, 330, 112, 0, 7); c.fill(); c.font = `44px ${ARAP}`; c.fillStyle = ALTIN2; c.fillText('الأسماء الحسنى', W / 2, 345);
    c.font = `italic 600 44px ${SERIF}`; c.fillStyle = '#f6ecd6'; c.fillText('Esmâ-ül Hüsnâ', W / 2, 620);
    c.font = `24px ${SERIF}`; c.fillStyle = 'rgba(246,236,214,.75)'; c.fillText('Allah\'ın en güzel isimleri', W / 2, 660);
    c.globalAlpha = 1;
  }

  function isim(o, t, a) {
    const k = t - o.t0, no = o.no, pal = PAL[no % PAL.length], n = [8, 10, 12, 16, 6, 9][no % 6], kk = { 8: 3, 10: 3, 12: 5, 16: 7, 6: 2, 9: 4 }[n];
    const ciz = ss(0, 3.2, k), dol = ss(1.5, 4, k);
    c.globalAlpha = a;
    gul(W / 2, 300, 190, n, kk, pal, ciz, dol, k * .012 + no);
    const yaz = ss(1, 2.5, k);
    c.globalAlpha = a * yaz; c.textAlign = 'center';
    const ar = AR[o.ad] || ''; let fs = ar.length > 10 ? 54 : 78; c.font = `${fs}px ${ARAP}`; c.fillStyle = '#fff6dc'; c.shadowColor = 'rgba(0,0,0,.6)'; c.shadowBlur = 10;
    c.fillText(ar, W / 2, 322); c.shadowBlur = 0;
    c.font = `600 46px ${SERIF}`; c.fillStyle = ALTIN2; c.fillText(o.ad, W / 2, 570);
    c.globalAlpha = a * ss(1.8, 3.2, k); c.font = `italic 28px ${SERIF}`; c.fillStyle = '#efe4cc';
    const m = o.m; if (c.measureText(m).width > 1000) { const ks = m.lastIndexOf(' ', m.length / 2 + 8); c.fillText(m.slice(0, ks), W / 2, 618); c.fillText(m.slice(ks + 1), W / 2, 654); } else c.fillText(m, W / 2, 625);
    c.globalAlpha = a * .6; c.font = `20px ${SERIF}`; c.fillStyle = ALTIN; c.fillText(`· ${no} ·`, W / 2, 692);
    c.globalAlpha = 1;
  }

  function ciz(t) {
    c.drawImage(zem, 0, 0);
    // yüzen altın tozları
    for (let i = 0; i < 40; i++) { const x = (i * 211 + t * (4 + i % 5)) % W, y = H - ((i * 97 + t * (6 + i % 3)) % H), a = .15 + .15 * Math.sin(t + i); c.fillStyle = `rgba(251,226,154,${a})`; c.fillRect(x, y, 2, 2); }
    if (cfg.kapak) {
      const o = { t0: 0, ad: 'Er-Rahmân', m: '', no: 2 }; gul(W / 2 + 300, 360, 250, 12, 5, PAL[0], 1, 1, .3);
      c.textAlign = 'center'; c.font = `110px ${ARAP}`; c.fillStyle = '#fff6dc'; c.fillText('الرحمن', W / 2 + 300, 395);
      c.textAlign = 'left'; c.lineJoin = 'round';
      for (const l of cfg.thumb.yazi) { c.font = `${l.k ? 'italic ' : ''}${l.w || 800} ${l.b}px ${SERIF}`; c.strokeStyle = '#05080f'; c.lineWidth = l.b * .16; c.strokeText(l.m, 70, l.y); c.fillStyle = l.renk || ALTIN2; c.fillText(l.m, 70, l.y); }
      return;
    }
    const i = OG.findIndex(o => t >= o.t0 - .3 && t < o.t1 - .3), o = OG[i];
    if (!o || o.e !== 'esma') { const a = Math.min(1, t / 3, (S - t) / 4); baslik(Math.max(0, a), t); return; }
    const a = Math.min(1, (t - o.t0 + .3) / .8, Math.max(0, (o.t1 - .3 - t) / .6));
    isim(o, t, Math.max(0, a));
  }
  return { canvas: cv, ciz };
}
