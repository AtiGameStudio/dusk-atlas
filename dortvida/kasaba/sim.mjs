// Tahta kasaba, 1. kış: 100 yetişkin, 60 kişilik yiyecek, 120 gün. Senaryo yok; her karar kişinin kendi huyundan ve durumundan çıkar.
// kis(tohum, {yok: çıkarılan kişi no | null, kayit: bool}) → {sag, gunluk, olay, kisi, ev}
export const GUN = 120, N = 100, YIYECEK = 60 * GUN;
export const rnd = s => () => { s = (s + 0x6D2B79F5) | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const AD = 'Ada Abel Agnes Albin Alma Anton Arlo Astrid August Basil Beata Bela Bo Bruno Carl Celia Clara Conrad Cora Dagny Dora Edda Edgar Edith Egon Eli Elsa Emil Enid Ernst Esther Etta Felix Flora Franz Frida Gerda Gideon Greta Gus Hanna Harald Hazel Hedda Henrik Hugo Ida Igor Ilse Inga Ivar Ivy Jasper Johan Josef Judith Karin Kaspar Klaus Lars Lena Leo Linus Lotte Ludo Mabel Magda Magnus Marta Matti Milo Mina Moritz Nell Nils Nora Odo Olaf Olga Orla Oskar Otto Paula Pavel Petra Pia Rolf Rosa Rufus Runa Selma Signe Sven Tilda Tove Ulla Viktor Wanda Wilma Yann'.split(' ');
export const AY = { // yalnız bu sayılarla oynanır, kişilerle değil
  yag: [18, 34], yak: 1, is: .28, soguk: .35, firtina: .22, hasta: .5, balik: 2.6, balikRisk: .0011, odun: 3.6, calma: 5, yakala: .16, guvenDus: .06, guvenArt: .004, bulas: .02 };
export function kasaba(tohum) { // kişiler ve evler: kışın şansından ayrı bir zarla kurulur
  const r = rnd(tohum * 7919 + 13), g = () => (r() + r() + r()) / 3, ki = [], ev = []; let i = 0;
  while (i < N) { const n = Math.min(N - i, 1 + Math.floor(r() * 5)), L = []; for (let k = 0; k < n; k++, i++) { L.push(i); ki.push({ no: i, ad: AD[i], ev: ev.length, yas: 18 + Math.floor(g() * 62), guc: .6 + g() * .8, comert: r(), durust: g() * 1.25, balikci: r(), sifa: r() }); } ev.push(L); }
  // şifacı: en yatkın iki kişi; işler: balık, odun, bekçi, ev
  const S = [...ki].sort((a, b) => b.sifa - a.sifa); S[0].is = S[1].is = 'sifa';
  const K = ki.filter(k => !k.is).sort((a, b) => b.balikci * b.guc - a.balikci * a.guc); K.forEach((k, j) => k.is = j < 34 ? 'balik' : j < 66 ? 'odun' : j < 70 ? 'bekci' : 'ev');
  return { ki, ev };
}
export function kis(tohum, o = {}) {
  const { ki, ev } = o.dunya ?? kasaba(o.kasaba ?? tohum); if (o.durust) for (const k of ki) k.durust = 9; const hava = rnd(tohum * 104729 + 7), A = { ...AY, ...o.ay };
  // herkesin kendi zarı var: birini çıkarınca ötekilerin şansı kaymaz, fark yalnız onun yokluğundan gelir
  const Z = ki.map(k => rnd(tohum * 1000003 + k.no * 7907 + 1)), zb = rnd(tohum * 31 + 5);
  const D = ki.map((k, i) => ({ sag: i !== o.yok && !k.gelis, yag: k.yag0 ?? A.yag[0] + (A.yag[1] - A.yag[0]) * (.35 * Z[i]() + .65 * (k.guc - .6) / .8), kiler: 0, guven: .75, hasta: 0, ceza: 0, caldi: 0, tuttu: 0, verdi: 0, sakla: 0, sifa: 0, odun: 0, olum: null }));
  const T = { yenen: 0, balik: 0 }; const evOdun = ev.map(() => 12); let ambar = YIYECEK * (o.yiyecek ?? 1), firt = 0; const olay = [], gun = [], K = o.kayit;
  const yaz = (d, tur, i, x = {}) => K && olay.push({ d, tur, i, ...x });
  for (let d = 1; d <= GUN; d++) {
    o.gunbasi?.(d, { D, ki, ev, A, o, yaz }); // seçimli video: karar günü kuralı değiştirir
    const w = hava(), w2 = hava(); if (firt > 0) firt--; else if (w < .055) { firt = 2 + Math.floor(w2 * 4); yaz(d, 'firtina', -1, { sure: firt }); }
    const F = firt > 0, yasayan = D.map((x, i) => i).filter(i => D[i].sag), n = yasayan.length; if (!n) break;
    const pay = Math.min(1, ambar / (n * (GUN - d + 1)) * 1.0), z = {}; for (const i of yasayan) z[i] = [Z[i](), Z[i](), Z[i](), Z[i](), Z[i](), Z[i]()];
    const is = {}; let gece = 0;
    // sabah: kim çalışacak gücü buluyor
    for (const i of yasayan) { const k = ki[i], x = D[i]; is[i] = 'ev'; if (x.hasta > 0 && k.is !== 'sifa') continue; if (F && (k.is === 'balik' || k.is === 'odun')) continue; if (x.yag < 5) continue; is[i] = k.is; }
    // boşta kalan ev halkı kendi evinin odununu keser (odunu bittiyse)
    for (const i of yasayan) if (is[i] === 'ev' && !F && D[i].hasta <= 0 && D[i].yag > 6 && evOdun[ki[i].ev] < 2) is[i] = 'odun';
    for (const i of yasayan) { const k = ki[i], x = D[i];
      if (is[i] === 'balik') { const tut = A.balik * k.guc * -Math.log(1 - z[i][0] * .98) * .55 * (1 - .35 * d / GUN); if (z[i][1] < A.balikRisk) { x.sag = false; x.olum = { d, neden: 'buz' }; yaz(d, 'buz', i); continue; }
        const paylas = k.durust * .55 + x.guven * .75 > .72 - .2 * k.comert ? 1 : .15; x.tuttu += tut; ambar += tut * paylas; T.balik += tut; x.kiler += tut * (1 - paylas); if (paylas < 1) { if (!x.sakla) yaz(d, 'sakla', i); x.sakla += tut * (1 - paylas); } }
      if (is[i] === 'odun') { let q = A.odun * k.guc; x.odun += q; const e0 = k.ev, al = Math.min(q, Math.max(0, 6 - evOdun[e0])); evOdun[e0] += al; q -= al; const S = ev.map((L, j) => j).filter(j => j !== e0 && ev[j].some(p => D[p].sag)).sort((a, b) => evOdun[a] - evOdun[b]); for (const j of S.slice(0, 2)) evOdun[j] += q / 2; } }
    // şifacılar en zayıf hastalara gider
    const has = yasayan.filter(i => D[i].sag && D[i].hasta > 0).sort((a, b) => D[a].yag - D[b].yag); let hh = 0; for (const i of yasayan) if (is[i] === 'sifa' && D[i].sag) for (let q = 0; q < 6 && hh < has.length; q++, hh++) { D[has[hh]].hasta -= 2; D[i].sifa++; }
    // yemek: herkese eşit pay, sonra kendi kileri
    const bek = yasayan.filter(i => is[i] === 'bekci' && D[i].sag).length;
    for (const i of yasayan) { const x = D[i], k = ki[i]; if (!x.sag) continue; let p = pay * (o.kural === 'isci' ? (is[i] === 'balik' || is[i] === 'odun' ? 1.45 : .72) : o.kural === 'zayif' ? (x.yag < 10 ? 1.4 : .75) : 1); if (o.kural === 'tam') p = 1; if (o.carpan) p = Math.min(1, p * o.carpan); if (o.kural === 'calis') p = is[i] === 'balik' || is[i] === 'odun' || is[i] === 'sifa' ? 1 : pay * .85; if (o.kural === 'esik') p = x.yag < (o.esik ?? 9) ? 1.3 : pay * .8; if (o.kural === 'balikci') p = is[i] === 'balik' ? 1.5 : pay; if (x.ceza > 0) p *= .5; if (x.ceza > 0) x.ceza--; p = Math.min(p, ambar); ambar -= p; x.yag += p; T.yenen += p;
      if (x.kiler > 0 && x.yag < 24) { const q = Math.min(1.2, x.kiler); x.kiler -= q; x.yag += q; } }
    // gece: korkan ve dürüst olmayan ambara gider
    for (const i of yasayan) { const x = D[i], k = ki[i]; if (!x.sag || x.ceza > 0) continue; const korku = Math.max(0, (13 - x.yag) / 13); if (korku > 0 && k.durust * (.55 + .45 * x.guven) < .52 * korku + .12 && z[i][2] < .5 && ambar > 5) {
        const y = z[i][3] < A.yakala * bek; if (y) { x.ceza = 10; yaz(d, 'yakalandi', i); for (const j of yasayan) if (D[j].sag) D[j].guven = Math.max(0, D[j].guven - A.guvenDus * (ki[j].ev === k.ev ? .3 : z[j][4] < .5 ? 1 : .3)); }
        else { const q = Math.min(A.calma, ambar); ambar -= q; x.yag += q * .5; x.kiler += q * .5; if (!x.caldi) yaz(d, 'caldi', i); gece++; } x.caldi++; } }
    // paylaşma: gücü yerinde ve cömert olan, evindeki ya da komşusundaki en zayıfa kendi yemeğinden verir
    for (const i of yasayan) { const x = D[i], k = ki[i]; if (!x.sag || x.yag < 14 || k.comert * (.4 + .6 * x.guven) < .45) continue; const Y = yasayan.filter(j => j !== i && D[j].sag && D[j].yag < 8 && Math.abs(ki[j].ev - k.ev) <= 1); if (!Y.length) continue; const j = Y.sort((a, b) => D[a].yag - D[b].yag)[0], q = Math.min(1.5, x.yag - 12); x.yag -= q; D[j].yag += q; x.verdi += q; D[j].guven = Math.min(1, D[j].guven + .06); yaz(d, 'verdi', i, { j, q: +q.toFixed(2) }); }
    // gün sonu: yakım, soğuk, hastalık
    ev.forEach((L, j) => { const c = L.filter(i => D[i].sag); if (!c.length) return; evOdun[j] -= F ? 1.6 : 1; const us = evOdun[j] < 0; if (us) evOdun[j] = 0; for (const i of c) { const x = D[i]; x.usudu = us; x.yag -= A.yak * (.85 + .15 * ki[i].guc) + (is[i] !== 'ev' ? A.is : 0) + (us ? A.soguk : 0) + (F ? A.firtina : 0) + (x.hasta > 0 ? A.hasta : 0); } });
    const hs = yasayan.filter(i => D[i].sag && D[i].hasta > 0); for (const i of yasayan) { const x = D[i]; if (!x.sag) continue; if (x.hasta > 0) x.hasta--; else { const ayni = hs.filter(j => ki[j].ev === ki[i].ev).length, zay = x.yag < 10 ? 2.2 : 1, p = (.0025 + A.bulas * ayni + .0009 * hs.length) * zay; if (z[i][5] < p) { x.hasta = 7 + Math.floor(ki[i].yas / 14); yaz(d, 'hasta', i); } }
      x.guven = Math.min(1, x.guven + A.guvenArt); if (x.yag <= 0) { x.sag = false; x.olum = { d, neden: x.hasta > 0 ? 'hastalik' : x.usudu ? 'soguk' : 'aclik' }; yaz(d, 'oldu', i, { neden: x.olum.neden }); ambar += x.kiler; x.kiler = 0; } }
    if (K) gun.push({ d, F, pay: +pay.toFixed(3), ambar: Math.round(ambar), sag: D.filter(x => x.sag).length, gece, guven: +(D.filter(x => x.sag).reduce((a, x) => a + x.guven, 0) / Math.max(1, D.filter(x => x.sag).length)).toFixed(3), hasta: hs.length, is: ki.map((k, i) => D[i].sag ? is[i] || 'ev' : D[i].olum?.d === d ? 'son' : null), yag: D.map(x => +x.yag.toFixed(1)), odun: evOdun.map(x => +x.toFixed(1)) });
  }
  return { sag: D.filter(x => x.sag).length, ambar, T, D, ki, ev, olay, gun };
}
