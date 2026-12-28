// node egit.mjs <tohum> <nesil> <kati|temas> <çıktı.json> [başlangıç.json] : 1000 araba; yer, halk öğrendikçe daralır. İş 7 iş parçacığına bölünür, sonuç bölünmeden bağımsızdır.
import { Worker, isMainThread, parentPort } from 'worker_threads'; import fs from 'fs'; import * as S from './sim.mjs'; import { fileURLToPath } from 'url';
if (!isMainThread) parentPort.on('message', m => { const c = m.N.map(g => { let p = 0, ok = 0, c = 0, itme = 0; for (const b of m.B) { const z = S.dene(g, b, b[3] || m.yer, m.kural); p += z.puan; ok += z.ok; c += z.c > 0; itme += z.itme; } return [p / m.B.length, ok, c, itme]; }); parentPort.postMessage(c); });
else {
  // ortam: YER=başlangıç boşluğu, DIP=en dar boşluk, KARMA=1 her denemede 3–7 m rastgele boşluk
  const KARMA = !!process.env.KARMA, DIP = +process.env.DIP || 3; const [t, nesil, kural, cik, basla] = [+process.argv[2], +process.argv[3], ...process.argv.slice(4)], n = 1000, bas = 4, elit = 20, W = Array.from({ length: 7 }, () => new Worker(fileURLToPath(import.meta.url))), r = S.rng(t * 7919 + (basla ? 13 : 0));
  const E = basla && JSON.parse(fs.readFileSync(basla)); let N = E ? E.N.map(g => Float64Array.from(g)) : Array.from({ length: n }, () => Float64Array.from({ length: S.NG }, () => S.gaus(r) * .8)), yer = +process.env.YER || (E ? E.yer : 7), q0 = E ? E.q : 0, taze = 0; const G = [], sakla = {}, T0 = Date.now();
  for (let q = q0 + 1; q <= q0 + nesil; q++) {
    const B = Array.from({ length: bas }, () => { const b = S.baslar(r); if (KARMA) b.push(3 + r() * 4); return b; }), pay = Math.ceil(n / W.length), R = (await Promise.all(W.map((w, i) => new Promise(c => { w.once('message', c); w.postMessage({ N: N.slice(i * pay, (i + 1) * pay), B, yer, kural }); })))).flat();
    const s = R.map((z, i) => ({ g: N[i], p: z[0], ok: z[1], c: z[2], it: z[3] })).sort((a, b) => b.p - a.p), top = k => s.reduce((a, z) => a + z[k], 0) / n / bas, ok = top('ok');
    G.push({ q, yer, B, ok, kaza: top('c'), itme: top('it'), en: s[0].ok, g: [...s[0].g].map(v => +v.toFixed(5)) });
    if ([1, 2, 5, 10, 20, 35, 50, 75, 100, 150, 200, 300].includes(q) || q === q0 + 1 || (process.env.SAKLA || '').split(',').includes(String(q))) sakla[q] = N.map(g => [...g].map(v => +v.toFixed(4)));
    if (q === q0 + nesil) { fs.writeFileSync(cik, JSON.stringify({ t, kural, q, yer, N: N.map(g => [...g]), G, sakla })); break; }
    if (!KARMA && ok > .4 && ++taze > 2 && yer > DIP) { yer = Math.round((yer - .05) * 100) / 100; taze = 0; }
    const Y = s.slice(0, elit).map(z => z.g), sec = () => s[Math.floor(r() ** 2 * n * .4)].g, sg = .3 * (.2 + .8 * Math.exp(-q / 90));
    while (Y.length < n) { const a = sec(), b = sec(), cap = r() < .3; Y.push(Float64Array.from({ length: S.NG }, (_, i) => (cap && r() < .5 ? b[i] : a[i]) + (r() < .15 ? S.gaus(r) * sg : 0))); } N = Y;
    if (q % 25 === 0) console.log(q, 'yer', yer, 'ok', ok.toFixed(2), 'kaza', top('c').toFixed(2), 'itme', top('it').toFixed(2), Math.round((Date.now() - T0) / 1000) + 'sn');
  }
  W.forEach(w => w.terminate());
  const A = G.slice(-40).filter((_, i) => i % 4 === 3).map(z => ({ g: z.g, p: S.sinav(z.g, yer, kural, 100).ok })).sort((a, b) => b.p - a.p)[0].g;
  for (const b of [6.5, 6, 5.5, 5, 4.6, 4.3, 4.1, 3.8, 3.4]) { const z = S.sinav(A, b, kural); console.log('yer', b, 'park %' + (z.ok * 100).toFixed(0), 'kaza %' + (z.kaza * 100).toFixed(0), 'itme', z.itme.toFixed(2), 'süre', z.t.toFixed(1)); }
}
