// node asecko/dolmus/tara.mjs <ilk> <son>: aynı deney çok tohumla; hırsızlık çukura mı saklanıyor, asfaltta bitiyor mu
import * as S from './sim.mjs'; const [a, b, n = 400] = process.argv.slice(2).map(Number), y = v => Math.round(v * 100);
for (let t = a; t <= b; t++) { const E = S.egit(t, { nesil: n }), T = S.bos(); E.G.slice(-100).forEach(g => { for (const k in T) T[k] += g.z[k]; }); const c = S.sinav(E.A, E.S, 3000), f = S.sinav(E.A, E.S, 3000, { cukur: 0 });
  console.log(`t${t} son100: cebe ${y(T.cebe / T.n)} sarsıntıda ${y(T.cebeS / (T.cebe || 1))} | son ekip: tamam ${y(c.tamam / c.n)} cebe ${y(c.cebe / c.n)} sars ${y(c.cebeS / (c.cebe || 1))} yakala ${y(c.yakala / (c.cebe || 1))} yanlış ${y(c.yan / (c.dus || 1))} | asfalt tamam ${y(f.tamam / f.n)} cebe ${y(f.cebe / f.n)}`); }
