// node asecko/dolmus/dene.mjs <tohum> <nesil> [çukur]: eğri + çukur/asfalt sınavı
import * as S from './sim.mjs'; const [t, n, c = .3] = process.argv.slice(2).map(Number), y = v => Math.round(v * 100);
const yaz = (ad, z) => console.log(' ', ad.padEnd(16), `tamam %${y(z.tamam / z.n)} cebe %${y(z.cebe / z.n)} (sarsıntıda ${y(z.cebeS / (z.cebe || 1))}) düştü %${y(z.dus / z.n)} geç %${y(z.gec / z.n)} | yakalanan hırsız %${y(z.yakala / (z.cebe || 1))} boşuna suçlanan %${y(z.yan / (z.dus || 1))}`);
const E = S.egit(t, { nesil: n, cukur: c }); console.log('tohum', t, 'çukur', c); for (const q of [0, 5, 20, 60, 120, n - 1]) yaz('nesil ' + (q + 1), E.G[q].z);
const T = S.bos(); E.G.slice(-60).forEach(g => { for (const k in T) T[k] += g.z[k]; }); yaz('son 60 nesil', T); yaz('aynı ekip asfalt', S.sinav(E.A, E.S, 4000, { cukur: 0 }));
