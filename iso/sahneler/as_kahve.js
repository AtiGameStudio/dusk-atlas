// Asecko Studio · Fizik Oyuncular 1: müdür kahveyi masaya koyar. Hareketin tamamı as_kahve_veri.json (asecko/fizik) hesabından gelir.
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { W, H, yazi, sm, mix, kl } from './dv_2d.js';
const F = 'Bahnschrift, "Arial Narrow", sans-serif', MAVI = 0x0d7fa8, M = { x: 3.2, w: 1.3, h: .74 };
export async function kur(cfg) {
  const D = await (await fetch('sahneler/as_kahve_veri.json')).json(), TEK = Object.fromEntries(D.tek.map(k => [k.n, k]));
  const c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d');
  const R = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true }); R.setSize(W, H, false); R.shadowMap.enabled = true; R.shadowMap.type = THREE.PCFSoftShadowMap; R.toneMapping = THREE.ACESFilmicToneMapping; R.toneMappingExposure = 1.02;
  const S = new THREE.Scene(); S.environment = new THREE.PMREMGenerator(R).fromScene(new RoomEnvironment(), .04).texture; S.environmentIntensity = .42; S.background = new THREE.Color(0x0a5f80);
  const kam = new THREE.PerspectiveCamera(30, W / H, .1, 60);
  const gun = new THREE.DirectionalLight(0xfff1dc, 3.1); gun.castShadow = true; gun.shadow.mapSize.set(4096, 4096); Object.assign(gun.shadow.camera, { left: -7, right: 7, top: 7, bottom: -5, near: 1, far: 24 }); gun.shadow.radius = 5; gun.shadow.bias = -.0004; gun.shadow.normalBias = .02; S.add(gun, gun.target);
  const mt = (k, r = .6, o = {}) => new THREE.MeshPhysicalMaterial({ color: k, roughness: r, ...o }), gol = m => { m.castShadow = m.receiveShadow = true; return m; };
  // stüdyo fonu: yer, kavisli köşe, duvar tek parça
  { const P = [], n = 24; P.push(new THREE.Vector2(9, 0)); for (let i = 0; i <= n; i++) { const a = i / n * Math.PI / 2; P.push(new THREE.Vector2(-3.2 - Math.sin(a) * 1.6, 1.6 - Math.cos(a) * 1.6)); } P.push(new THREE.Vector2(-4.8, 11));
    const v = [], ix = []; P.forEach((p, i) => { v.push(-20, p.y, p.x, 26, p.y, p.x); if (i) { const k = i * 2; ix.push(k - 2, k - 1, k, k, k - 1, k + 1); } }); const G = new THREE.BufferGeometry(); G.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); G.setIndex(ix); G.computeVertexNormals(); const m = new THREE.Mesh(G, mt(MAVI, .85, { side: THREE.DoubleSide })); m.receiveShadow = true; S.add(m); }
  // duvara boyanmış çekim numarası
  const dc = document.createElement('canvas'); dc.width = 2048; dc.height = 1024; const dg = dc.getContext('2d'), dt = new THREE.CanvasTexture(dc); dt.colorSpace = THREE.SRGBColorSpace; dt.anisotropy = 8;
  const duvar = new THREE.Mesh(new THREE.PlaneGeometry(4.1, 2.05), new THREE.MeshStandardMaterial({ map: dt, transparent: true, roughness: .9 })); S.add(duvar); let yazili = '';
  const numara = s => { if (s === yazili) return; yazili = s; dg.clearRect(0, 0, 2048, 1024); dg.fillStyle = '#f4f1e6'; dg.textAlign = 'center'; dg.font = `700 ${s.length > 4 ? 620 : 900}px ${F}`; dg.fillText(s, 1024, s.length > 4 ? 780 : 850); dt.needsUpdate = true; };
  // masa
  const masa = new THREE.Group(); S.add(masa); { const b = (w, h, d, x, y, z, m) => { const e = gol(new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m)); e.position.set(x, y, z); masa.add(e); return e; }; const ah = mt(0xe8b23a, .45, { clearcoat: .4 }), ko = mt(0x1b2024, .5);
    b(M.w, .05, .95, M.x + M.w / 2, M.h - .025, 0, ah); for (const x of [M.x + .07, M.x + M.w - .07]) for (const z of [-.4, .4]) b(.05, M.h - .05, .05, x, (M.h - .05) / 2, z, ko); b(.04, .42, .84, M.x + M.w - .1, .48, 0, ko);
    b(.05, .34, .56, M.x + 1.12, M.h + .3, -.08, ko); b(.03, .14, .06, M.x + 1.14, M.h + .07, -.08, ko); b(.2, .015, .26, M.x + 1.1, M.h + .008, -.08, ko); }
  // yerdeki bant: başlangıç işareti
  for (const a of [.785, -.785]) { const e = new THREE.Mesh(new THREE.PlaneGeometry(.5, .06), mt(0xf4f1e6, .8)); e.rotation.set(-Math.PI / 2, 0, a); e.position.set(0, .004, 0); e.receiveShadow = true; S.add(e); }
  const kazak = mt(0x2f343a, .95), pant = mt(0x575d63, .9), ten = mt(0xd9a07c, .55), sac = mt(0x17130f, .7), ayk = mt(0x15110e, .3, { clearcoat: .6 }), pim = mt(0x22d3f5, .3, { emissive: 0x0a7f9c, emissiveIntensity: .5 }), beyaz = mt(0xf6f3ea, .25, { clearcoat: .8 }), kahve = mt(0x2a1208, .15, { clearcoat: 1 }), teps = mt(0xc7ccd1, .28, { metalness: .9 });
  function kisi() {
    const G = new THREE.Group(), P = Array.from({ length: 11 }, () => { const p = new THREE.Group(); G.add(p); return p; }), ek = (p, ge, m, x = 0, y = 0, z = 0, rx = 0, ry = 0, rz = 0) => { const e = gol(new THREE.Mesh(ge, m)); e.position.set(x, y, z); e.rotation.set(rx, ry, rz); P[p].add(e); return e; }, kap = (r, l) => new THREE.CapsuleGeometry(r, l, 8, 24), pm = (p, y, z, x = 0) => ek(p, new THREE.CylinderGeometry(.026, .026, .05, 20), pim, x, y, z, Math.PI / 2);
    const gv = ek(0, kap(.15, .3), kazak); gv.scale.set(.85, 1, 1.18); ek(0, new THREE.CylinderGeometry(.072, .085, .12, 24), kazak, .01, .32, 0);
    const bas = ek(0, new THREE.SphereGeometry(.125, 40, 30), ten, .02, .47, 0); bas.scale.set(.95, 1.12, .88);
    const sc = ek(0, new THREE.SphereGeometry(.132, 40, 20, 0, 6.3, 0, 1.35), sac, .002, .487, 0, 0, 0, .28); sc.scale.set(.98, 1.1, .92);
    ek(0, new THREE.SphereGeometry(.024, 16, 12), ten, .145, .455, 0); for (const z of [-1, 1]) { ek(0, kap(.019, .045), sac, .132, .417, z * .028, Math.PI / 2 + z * .42, 0, 0); ek(0, new THREE.SphereGeometry(.027, 20, 14), beyaz, .112, .497, z * .046); ek(0, new THREE.SphereGeometry(.012, 12, 8), sac, .134, .497, z * .046); ek(0, kap(.008, .035), sac, .122, .54, z * .05, Math.PI / 2 - z * .25); ek(0, new THREE.SphereGeometry(.028, 16, 12), ten, .01, .465, z * .112); }
    [[1, -1], [4, 1]].forEach(([k, z]) => { z *= .095; ek(k, kap(.074, .28), pant, 0, 0, z); ek(k + 1, kap(.055, .3), pant, 0, 0, z); const a = ek(k + 2, kap(.045, .16), ayk, 0, .004, z, 0, 0, Math.PI / 2); a.scale.set(1, 1, 1.05); pm(k, -.21, z + Math.sign(z) * .06); pm(k + 1, -.21, z + Math.sign(z) * .045); });
    for (const z of [-.2, .2]) { ek(7, kap(.05, .2), kazak, 0, 0, z); ek(8, kap(.04, .19), kazak, 0, 0, z, 0, 0, Math.PI / 2); ek(8, new THREE.SphereGeometry(.045, 20, 16), ten, .14, 0, z * .85); pm(7, -.15, z * 1.22); pm(7, .15, z * 1.25); }
    ek(9, new THREE.BoxGeometry(.32, .018, .4), teps); ek(9, new THREE.BoxGeometry(.32, .03, .012), teps, 0, .008, .2); ek(9, new THREE.BoxGeometry(.32, .03, .012), teps, 0, .008, -.2);
    ek(10, new THREE.CylinderGeometry(.046, .038, .1, 32, 1, true), mt(0xf6f3ea, .25, { side: THREE.DoubleSide, clearcoat: .8 })); ek(10, new THREE.CylinderGeometry(.038, .038, .006, 32), beyaz, 0, -.047, 0); const kh = ek(10, new THREE.CylinderGeometry(.043, .04, .004, 32), kahve, 0, .034, 0); ek(10, new THREE.TorusGeometry(.027, .008, 10, 24), beyaz, 0, 0, .062, 0, Math.PI / 2);
    S.add(G); return { G, P, kh };
  }
  const K = Array.from({ length: 24 }, kisi), dam = K.map(() => { const m = new THREE.InstancedMesh(new THREE.SphereGeometry(.013, 10, 8), kahve, 26); m.castShadow = true; m.frustumCulled = false; S.add(m); const l = new THREE.Mesh(new THREE.CircleGeometry(1, 40), kahve); l.rotation.x = -Math.PI / 2; S.add(l); return { m, l }; });
  const dok = new Map(), dokul = k => { if (dok.has(k)) return dok.get(k); let r = null; for (let i = 1; i < k.iz.length; i++) { const f = k.iz[i][10]; if (Math.abs(f[2]) > .95) { const o = k.iz[i - 1][10]; r = { s: i / 30, x: f[0], y: f[1], vx: (f[0] - o[0]) * 30, vy: (f[1] - o[1]) * 30 }; break; } } dok.set(k, r); return r; };
  const mm = new THREE.Matrix4();
  function poz(i, k, s, z) { const f = K[i], n = k.iz.length - 1, q = kl(s * 30, 0, n), a = Math.floor(q), b = Math.min(n, a + 1), u = q - a; f.G.visible = true; f.G.position.z = z; f.P.forEach((p, j) => { const A = k.iz[a][j], B = k.iz[b][j]; p.position.set(mix(A[0], B[0], u), mix(A[1], B[1], u), 0); p.rotation.z = mix(A[2], B[2], u); });
    const d = dokul(k), e = dam[i], du = d ? s - d.s : -1; f.kh.visible = du < 0; e.m.visible = e.l.visible = du >= 0; if (du >= 0) { let yer = 9; for (let j = 0; j < 26; j++) { const h1 = Math.sin(j * 12.9) * .5, h2 = Math.sin(j * 78.2) * .5, h3 = Math.sin(j * 37.7) * .5, vy = d.vy * .6 + 1 + h2 * 1.6, x0 = d.x, son = (vy + Math.sqrt(vy * vy + 19.62 * Math.max(.01, d.y))) / 9.81; yer = Math.min(yer, son); const t = Math.min(du, son), y = d.y + vy * t - 4.905 * t * t, yas = du >= son; mm.makeScale(1 + h1, yas ? .15 : 1, 1 + h1).setPosition(x0 + (d.vx * .8 + h1 * 1.5) * t, Math.max(.004, y), z + h3 * 1.3 * t); e.m.setMatrixAt(j, mm); } e.m.instanceMatrix.needsUpdate = true; const r = .17 * sm(yer, yer + .7, du); e.l.visible = r > .001; e.l.scale.set(r * 1.25, r, 1); e.l.position.set(d.x + d.vx * .8 * yer, .006, z); } }
  const plan = cfg.plan; let kx = 0;
  function ciz(t) {
    let i = plan.length - 1; while (i > 0 && t < plan[i][0]) i--; const [v0, no, s0, hiz, o = {}] = plan[i], s = s0 + (t - v0) * hiz;
    K.forEach(k => k.G.visible = false); dam.forEach(d => d.m.visible = d.l.visible = false);
    if (no === 0) { D.kalabalik.forEach((k, j) => poz(j, k, s, (j - 11.5) * .62)); masa.visible = false; duvar.visible = false;
      const u = sm(0, 3.8, t - v0); kam.position.set(mix(8.2, 9.4, u), mix(5.2, 6, u), mix(5.5, 7, u)); kam.lookAt(.55, .1, -.4); kam.fov = 46; gun.position.set(-3, 9, 6); gun.target.position.set(.5, 0, 0); Object.assign(gun.shadow.camera, { left: -10, right: 10, top: 10, bottom: -10 }); gun.shadow.camera.updateProjectionMatrix(); S.background.set(0x0a5f80); }
    else { masa.visible = duvar.visible = true; const k = TEK[no]; poz(0, k, s, 0); numara(String(o.no || no)); let a = 0, n = 0; for (let j = -16; j <= 16; j++) { const q = Math.round(kl(s * 30 + j, 0, k.iz.length - 1)); a += k.iz[q][0][0]; n++; } kx = kl(a / n + .35, .3, 3.45); const zo = o.yakin ? sm(o.yakin[0], o.yakin[1], s) : 0;
      kam.fov = 30; const X = mix(kx, o.yx ?? 3.5, zo), uz = mix(7.6, o.uz ?? 5.4, zo); kam.position.set(X + mix(2.7, 2, zo), 1.75, uz); kam.lookAt(X + .12, mix(.78, .74, zo), 0); duvar.position.set(X - 1.75, mix(2.0, 1.93, zo), -4.74); duvar.rotation.y = .0; gun.position.set(X - 2.6, 5.6, 4.4); gun.target.position.set(X, .5, 0); Object.assign(gun.shadow.camera, { left: -4, right: 4, top: 4, bottom: -4 }); gun.shadow.camera.updateProjectionMatrix(); }
    kam.updateProjectionMatrix(); R.render(S, kam); g.drawImage(R.domElement, 0, 0);
    // senaryo satırı hep yerinde; alttaki cümleler olayla gelir
    g.fillStyle = '#f4f1e6'; g.fillRect(60, 200, 800, 118); g.fillStyle = '#14181b'; g.textAlign = 'left'; g.font = '400 30px "Courier New", monospace'; g.fillText('SAHNE 1. OFİS. GÜNDÜZ.', 86, 246); g.font = '700 35px "Courier New", monospace'; g.fillText('Müdür kahveyi masaya koyar.', 86, 292);
    yazi(g, t, cfg.yazi, { font: F, boy: 62, renk: '#ffffff', x: 60, y: 1345, en: 830, hiza: 'left', kalin: 700, zemin: '#14181b', pay: 24, kose: 0, orta: true });
    const kr = cfg.kes || []; for (const q of kr) if (t >= q && t < q + .07) { g.fillStyle = 'rgba(255,255,255,.55)'; g.fillRect(0, 0, W, H); }
  }
  return { canvas: c, ciz };
}
