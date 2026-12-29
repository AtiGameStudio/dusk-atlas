import { kis } from './sim.mjs';
const L = []; const t = Date.now(); for (let s = 1001; s <= 1300; s++) { const r = kis(s); L.push(r.sag); } L.sort((a, b) => a - b);
console.log('300 kış:', 'en az', L[0], '%10', L[30], 'orta', L[150], '%90', L[270], 'en çok', L[299], (Date.now() - t) + 'ms');
const n = {}; let ca = 0, sk = 0, ve = 0; for (let s = 1001; s <= 1100; s++) { const r = kis(s, { kayit: true }); for (const x of r.D) if (x.olum) n[x.olum.neden] = (n[x.olum.neden] || 0) + 1; ca += r.D.filter(x => x.caldi).length; sk += r.D.filter(x => x.sakla).length; ve += r.D.filter(x => x.verdi).length; } console.log(n, 'hırsız', ca / 100, 'saklayan', sk / 100, 'veren', ve / 100);
const r = kis(1001, { kayit: true }); for (const g of r.gun.filter(g => g.d % 10 === 0)) console.log(g.d, 'sağ', g.sag, 'pay', g.pay, 'ambar', g.ambar, 'güven', g.guven, 'hasta', g.hasta, 'hırs', g.gece, 'ort yağ', (g.yag.filter((y, i) => g.is[i]).reduce((a, b) => a + b, 0) / g.sag).toFixed(1));
