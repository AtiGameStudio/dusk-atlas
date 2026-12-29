// Kasaba sana emanet (seçimli video): 1. kıştan sağ çıkan 56 kişi, ikinci kış, 3 karar. yol 'ABA' = 1. karar A, 2. karar B, 3. karar A
// 1 (gün 1) A eşit pay · B balığa çıkan 1,5 pay | 2 (gün GEL) A yabancıları al · B alma | 3 (gün KAPI) A ambarı kilitle, bekçi iki katı · B bekçileri kaldır, onlar da çalışsın
import { kis, rnd } from './sim.mjs';
export const GEL = 25, KAPI = 50, YAB = 24;
export const AY2 = { yiyecek: .55, yabYag: [9, 16] };
const YAD = 'Amos Birgit Cleo Dov Elin Fritz Gilda Hjalmar Iris Jonas Kirsten Lorenz Maren Noam Otis Pernille Quentin Ruth Silas Thea Ursula Vera Walter Xenia'.split(' ');
export function dunya(tohum) {
  const r1 = kis(1), S = r1.ki.filter((k, i) => r1.D[i].sag).map(k => ({ ...k })), r = rnd(tohum * 6151 + 3), ev = r1.ev.map(() => []); let no = 0; const g = () => (r() + r() + r()) / 3;
  // yaz geçti: herkes yeniden toparlandı, ölenlerin işi dağıtıldı (56 kişide 20 balıkçı, 17 oduncu, 3 bekçi, 2 şifacı)
  const ki = S.map(k => { const q = { ...k, eski: k.no, i: no++, yag0: 17 + 13 * (.35 * r() + .65 * (k.guc - .6) / .8) }; ev[k.ev].push(q.i); return q; });
  const say = { sifa: 2, bekci: 3, balik: 20, odun: 17 }, kal = ki.filter(k => !(say[k.is] > 0 && say[k.is]--)); for (const k of kal) k.is = 'ev';
  for (const [t, yat] of [['sifa', k => k.sifa], ['bekci', k => k.guc - k.durust], ['balik', k => k.balikci * k.guc], ['odun', k => k.guc]]) for (const k of ki.filter(k => k.is === 'ev').sort((a, b) => yat(b) - yat(a)).slice(0, say[t])) k.is = t;
  // yabancılar boş kalan evlere yerleşir
  const bos = ev.map((L, j) => j).filter(j => !ev[j].length), az = ev.map((L, j) => j).filter(j => ev[j].length).sort((a, b) => ev[a].length - ev[b].length), yer = [...bos, ...bos, ...bos, ...az];
  for (let j = 0; j < YAB; j++) { const k = { no: 100 + j, i: no, ad: YAD[j], ev: yer[j], yas: 18 + Math.floor(g() * 50), guc: .6 + g() * .8, comert: r(), durust: g() * 1.25, balikci: r(), sifa: r(), gelis: GEL, yag0: AY2.yabYag[0] + r() * (AY2.yabYag[1] - AY2.yabYag[0]), is: j < 10 ? 'balik' : j < 16 ? 'odun' : 'ev' }; ki.push(k); ev[k.ev].push(no++); }
  return { ki, ev };
}
export function yolKos(tohum, yol, kayit = false) {
  const o = { dunya: dunya(tohum), kayit, yiyecek: AY2.yiyecek, kural: yol[0] === 'B' ? 'balikci' : undefined, gunbasi(d, { D, ki, A }) {
    if (d === GEL && yol[1] === 'A') ki.forEach((k, i) => { if (k.gelis) { D[i].sag = true; D[i].guven = .6; } });
    if (d === KAPI) { const B = ki.filter(k => k.is === 'bekci'); if (yol[2] === 'B') { A.yakala = 0; B.forEach((k, j) => k.is = j % 2 ? 'odun' : 'balik'); } else ki.filter((k, i) => k.is === 'ev' && D[i].sag).sort((a, b) => b.guc - a.guc).slice(0, B.length).forEach(k => k.is = 'bekci'); }
  } };
  return kis(tohum, o);
}
export const YOL = ['AAA', 'AAB', 'ABA', 'ABB', 'BAA', 'BAB', 'BBA', 'BBB'];
