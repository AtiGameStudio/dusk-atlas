import { kis } from './sim.mjs';
const n = 50, t = (ad, o) => { const L = []; let a = 0; for (let s = 1001; s < 1001 + n; s++) { const r = kis(s, { durust: 1, ...o }); L.push(r.sag); a += r.ambar / n; } L.sort((x, y) => x - y); console.log(ad, 'med', L[25], 'q10', L[5], 'q90', L[45], 'kalan', a | 0, '| tohum1:', kis(1, { durust: 1, ...o }).sag); };
t('eşit', {}); for (const c of [1.1, 1.2, 1.3, 1.5]) t('çarpan ' + c, { carpan: c }); t('calis', { kural: 'calis' }); t('balikci', { kural: 'balikci' }); for (const e of [6, 9, 12]) t('eşik ' + e, { kural: 'esik', esik: e });
