// node asecko/park/tara.mjs <tohum> <nesil>
import * as S from './sim.mjs'; const t = +process.argv[2], n = +(process.argv[3] || 400), G = S.egit(t, { nesil: n });
const ilk = G.find(g => g.ok > 0)?.q, tam = G.find(g => g.en === 6)?.q, son = G.at(-1); console.log(t, 'ilk park', ilk, 'ilk 6/6', tam, 'ok', [1, 5, 10, 20, 40, 80, 150, 250, n].filter(q => q <= n).map(q => q + ':' + Math.round(G[q - 1].ok * 100) + '%@' + G[q - 1].yer).join(' '), 'sınav', [6.7, 6, 5.5, 5.2, 5, 4.8].map(y => y + '=' + Math.round(S.sinav(son.g, y) * 100)).join(' '));
