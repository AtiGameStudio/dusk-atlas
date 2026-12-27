// node asecko/gel/uzun_pisir.mjs <deney klasörü> : dil kursu videosunun gerçek park kayıtları → iso/sahneler/as_dilkursu_veri.json
import fs from 'fs'; import * as S from './sim.mjs'; const k = process.argv[2], oku = f => JSON.parse(fs.readFileSync(`${k}/${f}.json`)), o = v => Math.round(v * 100) / 100, o3 = v => Math.round(v * 1000) / 1000;
const iz = z => z.K.filter((_, i) => i % 2 === 0 || i === z.K.length - 1).map(q => [o(q[0]), o(q[1]), o3(q[2]), o3(q[3]), q[5]]), D = Array.from({ length: 12 }, (_, i) => oku('d' + (i + 1)));
const paket = z => ({ ok: z.ok, c: z.c, K: iz(z) }), V = {}, ara = (g, s, iste, puan, n = 400, t = 777) => { const r = S.rng(t); let en, ep = -1e9; for (let i = 0; i < n; i++) { const z = S.dene(g, S.baslar(r), s, 1); if (!iste(z)) continue; const p = puan(z); if (p > ep) { ep = p; en = z; } } return en && paket(en); };
const dur = z => z.K.filter(q => q[5] === 5).length, uz = z => -Math.abs(z.K.length / 30 - 8);
V.kahraman = ara(D[6].g, D[6].anlam, z => z.ok && dur(z) > 20, z => dur(z) - z.K.length * .3);
V.kendi = D.map(d => ara(d.g, d.anlam, z => d.ilk < 0 || z.ok, uz)); V.on = ara(D[9].g, D[9].anlam, z => z.ok, uz, 400, 31);
V.yabanci = ara(D[9].g, D[6].anlam, z => !z.ok, z => z.K.length > 90 ? -Math.abs(z.K.length - 200) : -999);
{ const r = S.rng(5), b = S.baslar(r); V.ilk = Array.from({ length: 60 }, () => paket(S.dene(Float64Array.from({ length: S.NG }, () => S.gaus(r) * .9), b, 0, 1))); }
const u = oku('u2_4'); V.uyum = ara(u.g, D[3].anlam, z => z.ok, uz); const u2 = oku('u9_11'); V.uyum2 = ara(u2.g, D[10].anlam, z => z.ok, uz);
const T = oku('tr_.45_.75_1'); V.turk = ara(T.g, T.T, z => !z.ok, z => z.K.length); V.turkSoz = T.T;
V.yab = []; for (let i = 0; i < 12; i++) for (let j = 0; j < 12; j++) if (i !== j) { const z = S.dene(D[i].g, S.baslar(S.rng(777)), D[j].anlam, 1); V.yab.push({ i, j, ...paket(z) }); }
V.dil = D.map(d => ({ anlam: d.anlam.map(a => a.map(o)), say: d.say.map(o3), ok: d.ok, ilk: d.ilk })); V.takas = oku('takas');
V.uy = ['4_7', '7_10', '10_11', '2_4', '11_7', '8_10', '5_7', '9_11'].map(a => { const q = oku('u' + a); return { a, eski: q.eski, yeni: q.yeni }; });
fs.writeFileSync('iso/sahneler/as_dilkursu_veri.json', JSON.stringify(V)); for (const a of ['kahraman', 'on', 'yabanci', 'uyum', 'uyum2', 'turk']) console.log(a, V[a] && [V[a].ok, V[a].c, V[a].K.length / 15]); console.log('ilk ok', V.ilk.filter(z => z.ok).length, 'çarpan', V.ilk.filter(z => z.c).length, 'yab ok', V.yab.filter(z => z.ok).length, 'boyut', fs.statSync('iso/sahneler/as_dilkursu_veri.json').size, 'kendi', V.kendi.map(z => z && (z.K.length / 15).toFixed(1) + (z.ok ? '+' : '-')).join(' '));
