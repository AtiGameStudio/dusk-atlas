// Seçimli videonun 8 kışı → iso/sahneler/osl_karar_veri.json (yapı pisir.mjs ile aynı; gelmemiş kişi '.' ve mezarı yok)
import fs from 'fs'; import { GUN } from './sim.mjs'; import { yolKos, YOL, GEL } from './sim2.mjs';
const K = { ev: 'e', balik: 'b', odun: 'o', bekci: 'g', sifa: 's', son: 'x' }, cik = { gun: GUN, eskiMezar: 44, kis: {} }, hep = {}; let F0;
for (const y of YOL) { const r = yolKos(1, y, true); F0 ??= r;
  const G = r.gun.map(g => ({ s: g.sag, a: g.ambar, F: g.F ? 1 : 0, g: Math.round(g.guven * 100), j: g.is.map((x, i) => x === null ? (r.D[i].olum ? '.' : '-') : K[x]).join(''), y: g.yag.map(v => Math.max(0, Math.min(35, Math.round(v))).toString(36)).join(''), o: g.odun.map(x => x > 0 ? 1 : 0).join(''), c: [], y2: [] }));
  for (const e of r.olay) { if (e.tur === 'caldi') G[e.d - 1].c.push(e.i); if (e.tur === 'yakalandi') G[e.d - 1].y2.push(e.i); if (e.tur === 'buz') { const g = G[e.d - 1]; g.j = g.j.slice(0, e.i) + 'z' + g.j.slice(e.i + 1); } }
  for (const g of G) [...g.j].forEach((c, i) => { if (c === 'b') hep[i] = 1; }); cik.kis[y] = G; }
cik.ki = F0.ki.map((k, i) => ({ ad: k.ad, ev: k.ev, is: hep[i] ? 'b' : K[k.is], ...(k.gelis ? { yab: 1 } : {}) })); cik.ev = F0.ev;
fs.writeFileSync(new URL('../../iso/sahneler/osl_karar_veri.json', import.meta.url), JSON.stringify(cik));
// metin denetimi
const f = Object.fromEntries(YOL.map(y => [y, yolKos(1, y, true)])), her = f.AAA.ki.filter((k, i) => YOL.every(y => f[y].D[i].sag)); console.log(YOL.map(y => y + ' ' + f[y].sag).join(', '), '| sekizinde de sağ:', her.map(k => k.ad + (YOL.every(y => f[y].D[k.i ?? 0].sakla) ? '(saklıyor)' : '')).join(' '), '| hiçbirinde:', f.AAA.ki.filter((k, i) => !k.gelis && YOL.every(y => !f[y].D[i].sag)).map(k => k.ad).join(' '));
const hz = new Set(f.AAA.olay.filter(e => ['caldi', 'yakalandi'].includes(e.tur) && e.d <= 49).map(e => e.i)); console.log('AA 49a kadar ambara giren', hz.size, '| ambar 49:', YOL.map(y => y + ' ' + f[y].gun[48].ambar).join(' '), '| Inga', YOL.map(y => f[y].D[31].caldi).join(' '), '| bekçi 24:', f.AAA.gun[23].is.map((x, i) => x === 'bekci' ? f.AAA.ki[i].ad : 0).filter(Boolean).join(' '), GEL);
