// Filme alınan kış (tohum 1) + her kişiyi tek tek çıkar, aynı kışı ve 60 başka kışı yeniden oyna
import { kis } from './sim.mjs';
const T = +process.argv[2] || 1, r = kis(T, { kayit: true }), ki = r.ki; console.log('kış', T, 'sağ', r.sag, 'ambar', Math.round(r.ambar), 'aynı kış herkes dürüst:', (q => [q.sag, Math.round(q.ambar)])(kis(T, { durust: 1 })));
const m = 60, ort = yok => { let t = 0; for (let s = 5001; s < 5001 + m; s++) { const q = kis(s, { kasaba: T, yok }); t += q.sag; } return t / m; };
const b = ort(null), L = ki.map((k, i) => ({ i, ad: k.ad, is: k.is, ayni: kis(T, { yok: i }).sag + (r.D[i].sag ? 1 : 0) - r.sag, ort: +(ort(i) - b).toFixed(1), tut: Math.round(r.D[i].tuttu), odun: Math.round(r.D[i].odun), sifa: r.D[i].sifa, caldi: r.D[i].caldi, verdi: +r.D[i].verdi.toFixed(0), olum: r.D[i].olum }));
console.log('ortalama sağ', b); L.sort((x, y) => x.ort - y.ort); for (const x of [...L.slice(0, 8), ...L.slice(-6)]) console.log(JSON.stringify(x));
