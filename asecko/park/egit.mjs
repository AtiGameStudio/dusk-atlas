// node asecko/park/egit.mjs <tohum> <nesil> <çıktı.json>
import fs from 'fs'; import * as S from './sim.mjs'; const [t, n, c] = [+process.argv[2], +process.argv[3], process.argv[4]], G = S.egit(t, { nesil: n, sakla: [1, 5, 10, 25, 50, 100, 200, 300, 500, n] });
const A = [...new Set(G.slice(-120).filter((_, i) => i % 6 === 0).map(g => g.g))].map(g => ({ g, p: S.sinav(g, G.at(-1).yer, 60) })).sort((a, b) => b.p - a.p).slice(0, 5).map(z => ({ ...z, p: S.sinav(z.g, G.at(-1).yer, 400) })).sort((a, b) => b.p - a.p), en = A[0].g;
fs.writeFileSync(c, JSON.stringify({ t, en: [...en], G: G.map(g => ({ ...g, g: [...g.g], N: g.N && g.N.map(x => [...x]) })) }));
console.log(t, 'ilk', G.find(g => g.ok > 0)?.q, 'tam', G.find(g => g.en === 8)?.q, 'son yer', G.at(-1).yer, 'ok', G.at(-1).ok.toFixed(2), 'şampiyon', [6.7, 6.4, 6, 5.8, 5.6, 5.4, 5.2, 5].map(y => y + '=' + Math.round(S.sinav(en, y) * 100)).join(' '));
