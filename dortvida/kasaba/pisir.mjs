// Üç kışı sahnenin okuyacağı küçük dosyaya yazar: iso/sahneler/osl_kasaba_veri.json (A normal, B dürüst, C dürüst + balıkçı kuralı)
import fs from 'fs'; import { kis, GUN } from './sim.mjs';
const T = 1, O = { A: {}, B: { durust: 1 }, C: { durust: 1, kural: 'balikci' } }, K = { ev: 'e', balik: 'b', odun: 'o', bekci: 'g', sifa: 's', son: 'x' }, cik = { gun: GUN, kis: {} };
for (const [ad, o] of Object.entries(O)) { const r = kis(T, { kayit: true, ...o }); cik.ki ??= r.ki.map(k => ({ ad: k.ad, ev: k.ev, is: K[k.is] })); cik.ev ??= r.ev;
  const G = r.gun.map(g => ({ s: g.sag, a: g.ambar, F: g.F ? 1 : 0, g: Math.round(g.guven * 100), j: g.is.map(x => x === null ? '.' : K[x]).join(''), y: g.yag.map(y => Math.max(0, Math.min(35, Math.round(y))).toString(36)).join(''), o: g.odun.map(x => x > 0 ? 1 : 0).join(''), c: [], y2: [] }));
  for (const e of r.olay) { if (e.tur === 'caldi') G[e.d - 1].c.push(e.i); if (e.tur === 'yakalandi') G[e.d - 1].y2.push(e.i); if (e.tur === 'buz') { const g = G[e.d - 1]; g.j = g.j.slice(0, e.i) + 'z' + g.j.slice(e.i + 1); } }
  cik.kis[ad] = G; }
fs.writeFileSync(new URL('../../iso/sahneler/osl_kasaba_veri.json', import.meta.url), JSON.stringify(cik)); console.log(Object.entries(cik.kis).map(([a, g]) => a + ' ' + g.at(-1).s).join(', '));
