// Para Ofisi: piksel ofis sahnesi. 384x216 çizilir, CSS ile büyütülür.
(function () {
  const W = 384, H = 216, TEN = '#f1c7a0', PANT = '#2b2b3d';
  const MASALAR = [[110, 104], [190, 104], [270, 104], [110, 152], [190, 152], [270, 152]];
  const SERITLER = [60, 150, 230, 320];
  const NOKTALAR = {
    kahve: [356, 100], sebil: [34, 98], pano: [318, 80], pencere1: [56, 80], pencere2: [156, 80],
    pencere3: [250, 80], kanepe: [40, 200], bitki: [344, 204]
  };
  const rnd = (a, b) => a + Math.random() * (b - a);
  const sec = a => a[Math.floor(Math.random() * a.length)];

  function koridor(y) { return y <= 100 ? 86 : y <= 150 ? 136 : 194; }
  function yol(x0, y0, x1, y1) {
    const k0 = koridor(y0), k1 = koridor(y1);
    if (k0 === k1) return [[x0, k0], [x1, k1], [x1, y1]];
    const s = SERITLER.reduce((a, b) => Math.abs(b - (x0 + x1) / 2) < Math.abs(a - (x0 + x1) / 2) ? b : a);
    return [[x0, k0], [s, k0], [s, k1], [x1, k1], [x1, y1]];
  }

  // ---------- kişi çizimi (ayak noktası x,y) ----------
  function kisi(g, c, x, y, yon, adim, oturuyor, yaziyor, t) {
    x = Math.round(x); y = Math.round(y);
    g.fillStyle = 'rgba(0,0,0,.28)'; g.fillRect(x - 4, y, 8, 1);
    if (oturuyor) {
      // arkası dönük, sandalyede
      g.fillStyle = c.renk; g.fillRect(x - 4, y - 9, 8, 5);
      const k = yaziyor ? (Math.floor(t * 8) % 2) : 0;
      g.fillStyle = TEN; g.fillRect(x - 5, y - 8 + k, 1, 2); g.fillRect(x + 4, y - 8 + (1 - k), 1, 2);
      g.fillStyle = c.sac; g.fillRect(x - 3, y - 15, 6, 6);
      g.fillStyle = '#3b3550'; g.fillRect(x - 5, y - 5, 10, 4);
      g.fillStyle = '#4a4363'; g.fillRect(x - 5, y - 5, 10, 1);
      g.fillStyle = '#26223a'; g.fillRect(x - 4, y - 1, 1, 2); g.fillRect(x + 3, y - 1, 1, 2);
      return;
    }
    const s1 = adim ? 1 : 0;
    g.fillStyle = PANT; g.fillRect(x - 3, y - 3, 2, 3 - s1); g.fillRect(x + 1, y - 3, 2, 3 - (1 - s1) * (adim !== null ? 1 : 0));
    g.fillStyle = c.renk; g.fillRect(x - 4, y - 8, 8, 5);
    g.fillStyle = TEN; g.fillRect(x - 4, y - 4, 1, 1); g.fillRect(x + 3, y - 4, 1, 1);
    if (yon === 'yukari') { g.fillStyle = c.sac; g.fillRect(x - 3, y - 14, 6, 6); return; }
    g.fillStyle = TEN; g.fillRect(x - 3, y - 12, 6, 4);
    g.fillStyle = c.sac; g.fillRect(x - 3, y - 14, 6, 2);
    g.fillStyle = '#1a1622';
    if (yon === 'asagi') { g.fillRect(x - 2, y - 11, 1, 1); g.fillRect(x + 1, y - 11, 1, 1); }
    else if (yon === 'sag') { g.fillRect(x + 1, y - 11, 1, 1); g.fillStyle = c.sac; g.fillRect(x - 3, y - 12, 1, 3); }
    else { g.fillRect(x - 2, y - 11, 1, 1); g.fillStyle = c.sac; g.fillRect(x + 2, y - 12, 1, 3); }
  }

  // ---------- eşyalar ----------
  function masa(g, cx, y, acik, t) {
    g.fillStyle = '#5e4630'; g.fillRect(cx - 22, y + 10, 44, 7);
    g.fillStyle = '#8a6a4a'; g.fillRect(cx - 22, y, 44, 10);
    g.fillStyle = '#9c7b58'; g.fillRect(cx - 22, y, 44, 1);
    g.fillStyle = '#3d2d1f'; g.fillRect(cx - 21, y + 17, 2, 4); g.fillRect(cx + 19, y + 17, 2, 4);
    // ekran (izleyiciye dönük)
    g.fillStyle = '#15182a'; g.fillRect(cx - 9, y - 9, 18, 12); g.fillRect(cx - 2, y + 3, 4, 2);
    if (acik) {
      g.fillStyle = '#16314f'; g.fillRect(cx - 8, y - 8, 16, 10);
      const o = Math.floor(t * 3);
      const renk = ['#7fd4ff', '#ffd27f', '#9dffb0', '#ff9fd2'];
      for (let i = 0; i < 4; i++) { g.fillStyle = renk[(i + o) % 4]; g.fillRect(cx - 7 + (i % 2) * 2, y - 7 + i * 2, 4 + ((i * 7 + o) % 8), 1); }
    } else { g.fillStyle = '#232c48'; g.fillRect(cx - 8, y - 8, 16, 10); g.fillStyle = '#2c3758'; g.fillRect(cx - 8, y - 8, 16, 1); }
    // kupa + kâğıt
    g.fillStyle = '#e8e0d0'; g.fillRect(cx + 12, y + 2, 7, 5);
    g.fillStyle = '#d65a4a'; g.fillRect(cx - 18, y + 3, 3, 3);
  }
  function sandalye(g, x, y) {
    g.fillStyle = '#3b3550'; g.fillRect(x - 5, y - 5, 10, 4);
    g.fillStyle = '#4a4363'; g.fillRect(x - 5, y - 5, 10, 1);
    g.fillStyle = '#26223a'; g.fillRect(x - 4, y - 1, 1, 2); g.fillRect(x + 3, y - 1, 1, 2);
  }
  function kahveTezgahi(g, t, buhar) {
    g.fillStyle = '#4a3d32'; g.fillRect(340, 80, 42, 12);
    g.fillStyle = '#6b5a4a'; g.fillRect(340, 74, 42, 6);
    g.fillStyle = '#20202c'; g.fillRect(348, 60, 14, 14);
    g.fillStyle = '#3a3a4c'; g.fillRect(350, 62, 10, 4);
    g.fillStyle = Math.floor(t * 2) % 2 ? '#ff5a4a' : '#7a2a22'; g.fillRect(358, 68, 2, 2);
    g.fillStyle = '#e8e0d0'; g.fillRect(366, 70, 4, 4); g.fillRect(372, 70, 4, 4);
    if (buhar) { g.fillStyle = 'rgba(255,255,255,.35)'; for (let i = 0; i < 3; i++) g.fillRect(354 + Math.round(Math.sin(t * 3 + i) * 1.5), 56 - i * 3 - Math.floor(t * 6 % 3), 1, 2); }
  }
  function sebil(g) {
    g.fillStyle = '#d8dde8'; g.fillRect(28, 72, 12, 18);
    g.fillStyle = '#9db8e8'; g.fillRect(30, 62, 8, 10);
    g.fillStyle = '#c8e0ff'; g.fillRect(31, 63, 2, 8);
    g.fillStyle = '#5a6070'; g.fillRect(33, 78, 2, 2);
  }
  function kanepe(g) {
    g.fillStyle = '#4a3260'; g.fillRect(12, 184, 56, 8);
    g.fillStyle = '#5e4078'; g.fillRect(12, 192, 56, 10);
    g.fillStyle = '#6e4e8c'; g.fillRect(16, 192, 23, 4); g.fillRect(41, 192, 23, 4);
    g.fillStyle = '#4a3260'; g.fillRect(10, 188, 4, 14); g.fillRect(66, 188, 4, 14);
  }
  function bitki(g, x, y, t) {
    g.fillStyle = '#a0583a'; g.fillRect(x - 5, y - 8, 10, 8);
    g.fillStyle = '#b8694a'; g.fillRect(x - 5, y - 8, 10, 1);
    const s = Math.round(Math.sin(t * 1.3) * 0.6);
    g.fillStyle = '#2f8a4e'; g.fillRect(x - 6 + s, y - 18, 5, 10); g.fillRect(x + 1 + s, y - 20, 5, 12); g.fillRect(x - 2 + s, y - 24, 4, 8);
    g.fillStyle = '#4fb86e'; g.fillRect(x - 5 + s, y - 17, 2, 3); g.fillRect(x + 2 + s, y - 19, 2, 3); g.fillRect(x - 1 + s, y - 23, 2, 3);
  }

  // ---------- arka plan: duvar, pencereler (gerçek İstanbul saatine göre gökyüzü), pano, zemin ----------
  const binalar = Array.from({ length: 30 }, (_, i) => ({ x: 12 + i * 9.6, w: 6 + (i * 13 % 5), h: 10 + (i * 29 % 22) }));
  function gokRengi() {
    const s = +new Date().toLocaleString('en-US', { timeZone: 'Europe/Istanbul', hour: 'numeric', hour12: false }) % 24;
    if (s >= 8 && s < 17) return ['#5d9be0', '#a9d1f5', false];
    if (s >= 17 && s < 19) return ['#3a3a7a', '#f19a6a', false];
    if (s >= 6 && s < 8) return ['#4a5a9a', '#f3c08a', false];
    return ['#0b1030', '#2a2350', true];
  }
  function arkaPlan(g, t, para) {
    g.fillStyle = '#211c33'; g.fillRect(0, 0, W, 66);
    g.fillStyle = '#272040'; for (let x = 0; x < W; x += 16) g.fillRect(x, 0, 1, 66);
    const [ust, alt, gece] = gokRengi();
    for (const [x0, x1] of [[12, 100], [112, 200], [212, 290]]) {
      const gr = g.createLinearGradient(0, 8, 0, 52); gr.addColorStop(0, ust); gr.addColorStop(1, alt);
      g.fillStyle = gr; g.fillRect(x0, 8, x1 - x0, 44);
      g.save(); g.beginPath(); g.rect(x0, 8, x1 - x0, 44); g.clip();
      if (gece) {
        for (let i = 0; i < 18; i++) { const sx = x0 + (i * 37 % (x1 - x0)), sy = 10 + (i * 11 % 18); if ((i + Math.floor(t / 1.7)) % 7) { g.fillStyle = '#d8deff'; g.fillRect(sx, sy, 1, 1); } }
        if (x0 === 12) { g.fillStyle = '#f6e7b0'; g.fillRect(78, 14, 7, 7); g.fillStyle = ust; g.fillRect(81, 13, 5, 6); }
      }
      for (const b of binalar) {
        if (b.x + b.w < x0 || b.x > x1) continue;
        g.fillStyle = gece ? '#151a34' : '#4a5a7a'; g.fillRect(b.x, 52 - b.h, b.w, b.h);
        if (gece) for (let yy = 52 - b.h + 2; yy < 50; yy += 3) for (let xx = b.x + 1; xx < b.x + b.w - 1; xx += 2)
          if (((xx * 7 + yy * 13 + Math.floor(t / 5)) % 6) === 0) { g.fillStyle = '#ffcf6e'; g.fillRect(xx, yy, 1, 1); }
      }
      g.restore();
      g.fillStyle = '#3a3150'; g.fillRect(x0 - 2, 6, x1 - x0 + 4, 2); g.fillRect(x0 - 2, 52, x1 - x0 + 4, 3);
      g.fillRect(x0 - 2, 6, 2, 48); g.fillRect(x1, 6, 2, 48); g.fillRect((x0 + x1) / 2 - 1, 8, 2, 44);
    }
    // hedef panosu
    g.fillStyle = '#e8e6f0'; g.fillRect(300, 14, 34, 30);
    g.fillStyle = '#8a8aa0'; g.fillRect(300, 44, 34, 2);
    g.fillStyle = '#2a2a3a'; g.fillRect(304, 18, 14, 1); g.fillRect(304, 21, 20, 1);
    g.fillStyle = '#c8c8d8'; g.fillRect(304, 30, 26, 5);
    g.fillStyle = '#ff9f3a'; g.fillRect(304, 30, Math.max(1, Math.round(26 * para)), 5);
    g.fillStyle = '#5fd08a'; g.fillRect(304, 38, 3, 3); g.fillStyle = '#6aa8ff'; g.fillRect(309, 38, 3, 3);
    // süpürgelik + zemin
    g.fillStyle = '#16121f'; g.fillRect(0, 64, W, 3);
    g.fillStyle = '#2b2440'; g.fillRect(0, 67, W, H - 67);
    g.fillStyle = '#30284a'; for (let y = 67; y < H; y += 8) { g.fillRect(0, y, W, 1); for (let x = (y / 8 % 2) * 24; x < W; x += 48) g.fillRect(x, y, 1, 8); }
    g.fillStyle = '#382d58'; g.fillRect(78, 96, 228, 100);
    g.fillStyle = '#41346a'; g.fillRect(78, 96, 228, 1); g.fillRect(78, 195, 228, 1);
    // tavan lambası ışığı
    for (const lx of [110, 190, 270]) {
      const r = g.createRadialGradient(lx, 140, 4, lx, 140, 70); r.addColorStop(0, 'rgba(255,200,120,.10)'); r.addColorStop(1, 'rgba(255,200,120,0)');
      g.fillStyle = r; g.fillRect(lx - 70, 70, 140, 140);
    }
  }

  // ---------- ofis ----------
  function Ofis(canvas, kayit) {
    const g = canvas.getContext('2d'); canvas.width = W; canvas.height = H; g.imageSmoothingEnabled = false;
    let kisiler = [], para = 0, secili = null, son = performance.now() / 1000;
    const noktaAdlari = Object.keys(NOKTALAR);

    this.guncelle = function (calisanlar, calisiyorMu, paraOran) {
      para = paraOran || 0;
      const eski = Object.fromEntries(kisiler.map(k => [k.id, k]));
      let masaNo = 0;
      kisiler = calisanlar.map(c => {
        const k = eski[c.id] || (() => { const [x, y] = NOKTALAR[sec(noktaAdlari)]; return { id: c.id, x: x + rnd(-6, 6), y, yol: [], bekle: rnd(0, 3), yon: 'asagi', durum: 'dur' }; })();
        k.c = c; k.gercek = !!calisiyorMu(c);
        k.masa = c.id === 'mudur' ? null : MASALAR[masaNo++ % MASALAR.length];
        return k;
      });
    };

    function karar(k) {
      if (k.masa && (k.gercek || Math.random() < 0.45)) {
        const [mx, my] = k.masa; k.yol = yol(k.x, k.y, mx, my + 26); k.niyet = 'calis'; return;
      }
      if (k.c.id === 'mudur' && Math.random() < 0.6) {
        const d = sec(MASALAR); k.yol = yol(k.x, k.y, d[0] + 14, d[1] + 28); k.niyet = 'denetle'; return;
      }
      const n = sec(noktaAdlari), [x, y] = NOKTALAR[n];
      k.yol = yol(k.x, k.y, x + rnd(-5, 5), y); k.niyet = n;
    }

    function adimAt(k, dt) {
      if (k.durum === 'otur') {
        k.bekle -= dt;
        if (k.gercek) k.bekle = Math.max(k.bekle, 2);
        if (k.bekle <= 0) { k.durum = 'dur'; k.bekle = 0; }
        return;
      }
      if (k.yol.length) {
        const [tx, ty] = k.yol[0], dx = tx - k.x, dy = ty - k.y, d = Math.hypot(dx, dy), v = 24 * dt;
        if (d <= v) { k.x = tx; k.y = ty; k.yol.shift(); if (!k.yol.length) varis(k); }
        else { k.x += dx / d * v; k.y += dy / d * v; k.yon = Math.abs(dx) > Math.abs(dy) ? (dx > 0 ? 'sag' : 'sol') : (dy > 0 ? 'asagi' : 'yukari'); k.adimT = (k.adimT || 0) + dt; }
        return;
      }
      k.bekle -= dt;
      if (k.bekle <= 0) karar(k);
    }
    function varis(k) {
      if (k.niyet === 'calis') { k.durum = 'otur'; k.bekle = rnd(8, 16); k.yon = 'yukari'; }
      else { k.durum = 'dur'; k.bekle = rnd(3, 8); k.yon = k.niyet && k.niyet.startsWith('pencere') || k.niyet === 'pano' || k.niyet === 'denetle' ? 'yukari' : 'asagi'; }
    }

    function ciz(t) {
      arkaPlan(g, t, para);
      const nesneler = [];
      const oturan = new Set(kisiler.filter(k => k.durum === 'otur' && k.masa).map(k => k.masa));
      for (const m of MASALAR) {
        nesneler.push({ y: m[1] + 17, f: () => masa(g, m[0], m[1], oturan.has(m), t) });
        if (!oturan.has(m)) nesneler.push({ y: m[1] + 25.5, f: () => sandalye(g, m[0], m[1] + 26) });
      }
      const kahvede = kisiler.some(k => !k.yol.length && k.niyet === 'kahve');
      nesneler.push({ y: 92, f: () => kahveTezgahi(g, t, kahvede) });
      nesneler.push({ y: 90, f: () => sebil(g) });
      nesneler.push({ y: 202, f: () => kanepe(g) });
      nesneler.push({ y: 212, f: () => bitki(g, 366, 212, t) });
      nesneler.push({ y: 92, f: () => bitki(g, 8, 92, t + 1) });
      for (const k of kisiler) {
        const yuru = k.yol.length > 0, oturuyor = k.durum === 'otur';
        nesneler.push({ y: k.y + (oturuyor ? 0.1 : 0), f: () => {
          kisi(g, k.c, k.x, k.y, k.yon, yuru ? Math.floor(k.adimT * 8) % 2 : null, oturuyor, oturuyor, t);
          if (k.gercek) { g.fillStyle = '#ffb347'; g.fillRect(Math.round(k.x) - 1, Math.round(k.y) - 21 + Math.round(Math.sin(t * 4)), 2, 4); g.fillRect(Math.round(k.x) - 1, Math.round(k.y) - 16 + Math.round(Math.sin(t * 4)), 2, 1); }
          if (secili === k.id) { g.strokeStyle = '#fff'; g.lineWidth = 1; g.strokeRect(Math.round(k.x) - 6.5, Math.round(k.y) - 17.5, 13, 19); }
        } });
      }
      nesneler.sort((a, b) => a.y - b.y).forEach(n => n.f());
    }

    function dongu() {
      if (!canvas.isConnected) return;
      const simdi = performance.now() / 1000, dt = Math.min(0.1, simdi - son); son = simdi;
      for (const k of kisiler) adimAt(k, dt);
      ciz(simdi);
      if (kayit.cizildi) kayit.cizildi(kisiler, W, H);
      requestAnimationFrame(dongu);
    }
    requestAnimationFrame(dongu);

    canvas.addEventListener('click', e => {
      const r = canvas.getBoundingClientRect(), x = (e.clientX - r.left) * W / r.width, y = (e.clientY - r.top) * H / r.height;
      const k = kisiler.slice().sort((a, b) => b.y - a.y).find(k => x > k.x - 7 && x < k.x + 7 && y > k.y - 18 && y < k.y + 2);
      secili = k ? k.id : null;
      if (kayit.secildi) kayit.secildi(k || null);
    });
    this.konum = id => kisiler.find(k => k.id === id);
  }

  // küçük portre (12x16 tuval)
  Ofis.portre = function (canvas, c) {
    const g = canvas.getContext('2d'); canvas.width = 12; canvas.height = 16; g.clearRect(0, 0, 12, 16);
    kisi(g, c, 6, 15, 'asagi', null, false, false, 0);
  };
  window.Ofis = Ofis;
})();
