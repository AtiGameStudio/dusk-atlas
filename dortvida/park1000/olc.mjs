// node olc.mjs <kural> <dosya...> : son halkın tamamı (1000 araba × 4 aynı başlangıç) her boşlukta kaçta kaç park ediyor
import fs from 'fs'; import * as S from './sim.mjs'; const [kural, ...F] = process.argv.slice(2);
for (const f of F) { const E = JSON.parse(fs.readFileSync(f)), r = S.rng(4242), B = Array.from({ length: 4 }, () => S.baslar(r)); console.log(f.split('/').pop(), kural, [7, 6, 5, 4.2, 3.6, 3].map(y => { let o = 0; for (const g of E.N) for (const b of B) o += S.dene(g, b, y, kural).ok; return y + 'm=%' + (o / 40).toFixed(0); }).join(' ')); }
