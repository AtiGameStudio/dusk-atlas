// fizik sınaması: çakışma kalmıyor mu, sıra bozuluyor mu, katı kuralda itme var mı, aynı girdi aynı sonuç mu
import * as S from './sim.mjs'; const r = S.rng(5); let enD = 0, sira = 0, kati = 0, fark = 0, nan = 0;
for (let i = 0; i < 4000; i++) { const g = Float64Array.from({ length: S.NG }, () => S.gaus(r) * 1.2), b = [(r() - .5) * 3, S.KY + r() * 2.2, (r() - .5) * .5], k = S.dene(g, b, 5, 'temas', 1); if (i % 4 === 0) { kati = Math.max(kati, S.dene(g, b, 5, 'kati').itme); fark += S.dene(g, b, 5, 'temas').puan !== k.puan; }
  k.K.forEach((q, j) => { if (!q.every(Number.isFinite)) nan++; if (j > 45) for (const p of q.slice(5, 11)) { const z = S.cakis(q[0], q[1], q[2], p); if (z) enD = Math.max(enD, z[2]); } if (q[7] - q[5] < S.L - 1e-9 || q[6] - q[8] < S.L - 1e-9) sira++; }); }
console.log({ enDerinCakisma: enD, siraBozuk: sira, katiItme: kati, fark, nan });
