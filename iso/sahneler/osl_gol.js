// Lake Peigneur, 20 Kasım 1980. Tek çekim, konuşma yok. Dünya: x -5..5, y 0..16 (göl yüzeyi 14), levhalar z 0..-2.6
import { THREE, PI, rnd, sm, lin, mix, egri, tuval, ahsap, mat, kutu, sil, kure, figur, vida, firca, gokyuzu, kur0, hizla } from './osl_kit.js';
export const Z = { delme: 9, iplik: 10.2, kule: 15.2, girdap: 18, sel: 20, sonKabin: 37, bos: 38, dolus: 40.5, patla: 43 };
const MW = 640, MH = 1024, X = x => (x + 5) / 10 * MW, Y = y => (16 - y) / 16 * MH; // maske tuvali
const GX = -.9, SX = 3.55; // sondaj ve asansör x'i
const KAT = [[7.05, 8.15], [4.55, 5.65], [1.7, 3.1]]; // maden katları (taban, tavan)
export const delik = t => t < Z.delme ? 0 : egri([[Z.delme, .1], [12, .14], [16, .3], [22, .62], [30, 1.05], [38, 1.5]], t);
export const golY = t => egri([[0, 14], [15, 13.98], [22, 13.6], [32, 12.5], [Z.bos, 11.35], [Z.dolus, 11.35], [47, 13.75], [50, 13.75]], t);
export const madenY = t => egri([[Z.iplik, 1.7], [15, 1.95], [22, 3.0], [27, 4.7], [31, 5.6], [35, 7.2], [37.6, 8.15], [Z.bos + 1, 8.6], [Z.dolus, 9], [46, 13.7]], t);
export const SEFER = []; for (let i = 0; i < 7; i++) SEFER.push([20 + i * 2.35, 21.35 + i * 2.35]); // [kalkış, varış]; 8 kişilik kafes
export const asagida = t => Math.max(0, 55 - SEFER.filter(s => t >= s[1]).length * 8);
export const BATIS = [...Array(11)].map((_, i) => 22.5 + i * 1.35), CIKIS = [...Array(9)].map((_, i) => 43.2 + i * .42);
export async function kur(cfg) {
  const S = kur0({ cizgi: { murek: 0x12181f, golge: 0x14474e, isik: 0xffe6bd, ton: .3 }, fon: 0x2b4a4d, gunes: 3.1, cevre: .42, golgeB: 12, yon: [-7, 24, 15] }), s = S.sahne; S.gunes.target.position.set(0, 8, 0);
  // --- maske: malzeme (beyaz) / boşluk (siyah); hafif bulanık → her levha başka eşikten kesilir
  const mc = document.createElement('canvas'); mc.width = MW; mc.height = MH; const mg = mc.getContext('2d'); const mt = new THREE.CanvasTexture(mc);
  const sc = document.createElement('canvas'); sc.width = MW; sc.height = MH; const sg = sc.getContext('2d'); const st = new THREE.CanvasTexture(sc);
  const r0 = rnd(4), puruz = [...Array(60)].map((_, i) => (r0() - .5) * .8 + Math.sin(i * .9) * .35);
  const oda = (g, x0, x1, y0, y1) => { g.beginPath(); g.moveTo(X(x0), Y(y0)); g.lineTo(X(x0 + .05), Y(y1 - .25)); g.quadraticCurveTo(X(x0 + .08), Y(y1), X(x0 + .4), Y(y1)); g.lineTo(X(x1 - .4), Y(y1)); g.quadraticCurveTo(X(x1 - .08), Y(y1), X(x1 - .05), Y(y1 - .25)); g.lineTo(X(x1), Y(y0)); g.closePath(); g.fill(); };
  const bosluk = (g, t) => {
    // göl çanağı
    g.beginPath(); g.moveTo(X(-5), Y(17)); g.lineTo(X(-5), Y(13.55)); const er = sm(20, 38, t);
    g.lineTo(X(-4.2), Y(13.35 - er * .5)); g.quadraticCurveTo(X(-3), Y(13.05 - er * 1.2), X(GX - .3), Y(13 - er * 1.7)); g.quadraticCurveTo(X(1.2), Y(13.05 - er * 1.3), X(2.1 + er * .35), Y(13.4 - er * .3)); g.lineTo(X(2.5 + er * .4), Y(14.35)); g.lineTo(X(5), Y(14.35)); g.lineTo(X(5), Y(17)); g.closePath(); g.fill();
    const d = delik(t); // kuyu: tuz eridikçe genişler, duvarı pürüzlü
    if (t > 1) { const dip = Math.max(KAT[0][1] - .1, matkapY(t)); g.beginPath(); const n = 30; for (let i = 0; i <= n; i++) { const y = mix(13.4, dip, i / n), w = Math.max(.07, d * (y < 10.5 ? 1.15 : .7)) * (1 + puruz[i] * .5 * lin(12, 20, t)); g.lineTo(X(GX - w), Y(y)); } for (let i = n; i >= 0; i--) { const y = mix(13.4, dip, i / n), w = Math.max(.07, d * (y < 10.5 ? 1.15 : .7)) * (1 + puruz[i + 29] * .5 * lin(12, 20, t)); g.lineTo(X(GX + w), Y(y)); } g.closePath(); g.fill(); }
    // katlar + topuklar: arka levhalarda tuz direkleri kalır (ayrı mesh)
    oda(g, -4.5, 3.1, ...KAT[0]); oda(g, -3.9, 3.1, ...KAT[1]); oda(g, -4.6, 3.1, ...KAT[2]);
    for (const k of KAT) g.fillRect(X(2.8), Y(k[0] + .85), X(3.2) - X(2.8), Y(k[0]) - Y(k[0] + .85));
    g.fillRect(X(3.1), Y(14.6), X(4) - X(3.1), Y(1.6) - Y(14.6)); // asansör kuyusu
    for (let i = 0; i < 2; i++) { const w = d * (.9 + i * .25) * lin(17 + i * 5, 24 + i * 5, t); if (w > .05) { g.beginPath(); g.moveTo(X(GX - w), Y(KAT[i][0] + .1)); g.lineTo(X(GX - w * .8 + .1), Y(KAT[i + 1][1] - .15)); g.lineTo(X(GX + w * .9), Y(KAT[i + 1][1] - .15)); g.lineTo(X(GX + w * .8), Y(KAT[i][0] + .1)); g.fill(); } }
  };
  const matkapY = t => egri([[0, 12.9], [2, 12.6], [8.6, 8.5], [Z.delme, 8.0], [Z.delme + .5, 7.75], [50, 7.75]], t);
  const maske = t => { mg.filter = 'none'; mg.fillStyle = '#fff'; mg.fillRect(0, 0, MW, MH); mg.fillStyle = '#000'; mg.filter = 'blur(5px)'; bosluk(mg, t); mt.needsUpdate = true; };
  // --- levha boyası: katmanlar
  const yuz = tuval(1280, 2048, (g, w, h) => { const r = rnd(11), yy = y => (16 - y) / 16 * h;
    const K = [[16, '#6f8f4a'], [14.1, '#7a4f2c'], [13.2, '#94613a'], [12.1, '#c58d4e'], [11.1, '#a86a3f'], [10.3, '#d9a765'], [9.45, '#8d8f86'], [8.95, '#f0e3d8'], [6.6, '#e9d2c9'], [4.1, '#f3e9df'], [1.2, '#dcc3bd']];
    K.forEach(([y, c], i) => { g.fillStyle = c; g.beginPath(); g.moveTo(0, h); g.lineTo(0, yy(y)); for (let x = 0; x <= w; x += 16) g.lineTo(x, yy(y) + (i > 1 ? Math.sin(x * .004 + i * 2) * 20 + Math.sin(x * .013 + i) * 7 : 0)); g.lineTo(w, h); g.fill(); });
    for (let i = 0; i < 9000; i++) { const y = r() * h; g.fillStyle = r() < .5 ? `rgba(40,20,10,${r() * .16})` : `rgba(255,245,225,${r() * .16})`; const b = .6 + r() * 1.7; g.beginPath(); g.ellipse(r() * w, y, b * 1.6, b, r() * 3, 0, 7); g.fill(); }
    for (let i = 0; i < 90; i++) { const y = yy(8.8) + r() * (h - yy(8.8)); g.strokeStyle = `rgba(150,90,85,${.08 + r() * .14})`; g.lineWidth = 1 + r() * 5; g.beginPath(); g.moveTo(0, y); g.bezierCurveTo(w * .3, y + r() * 60 - 30, w * .6, y + r() * 60 - 30, w, y + r() * 40 - 20); g.stroke(); } });
  const N = 15, DZ = .18, dz = i => -i * DZ, g0 = new THREE.PlaneGeometry(10, 16);
  for (let i = 0; i < N; i++) { const m = new THREE.MeshStandardMaterial({ map: yuz, alphaMap: mt, alphaTest: .5 + Math.sin(i * 2.4) * .17 + (i === 0 ? 0 : -.03), roughness: .85, side: THREE.DoubleSide }); m.color.setScalar(i ? .93 - (i % 3) * .06 : 1); m.shadowSide = THREE.DoubleSide; const e = new THREE.Mesh(g0, m); e.position.set(Math.sin(i * 5) * .02, 8, dz(i)); e.castShadow = e.receiveShadow = true; s.add(e); }
  const at = yuz.clone(); at.repeat.set(1, .82); at.needsUpdate = true; const arka = new THREE.Mesh(new THREE.PlaneGeometry(10, 13.55), new THREE.MeshStandardMaterial({ map: at, color: 0x86756d, roughness: 1 })); arka.position.set(0, 6.775, -N * DZ - .02); arka.receiveShadow = true; s.add(arka);
  // çerçeve + tezgâh
  const ceviz = mat(0xffffff, { map: ahsap(104, 62, 36, 3), r: .5, cc: .35 }), D = N * DZ; kutu(s, .32, 14.6, D + .5, ceviz, -5.16, 7, -D / 2); kutu(s, .32, 14.75, D + .5, ceviz, 5.16, 7.1, -D / 2); kutu(s, 11.2, .55, D + 1.2, ceviz, 0, -.27, -D / 2);
  kutu(s, 90, .5, 60, mat(0xffffff, { map: (() => { const t = ahsap(58, 84, 80, 8); t.wrapS = t.wrapT = 1000; t.repeat.set(8, 3); return t; })(), r: .7 }), 0, -.8, -8);
  vida(s, 5.16, 1.1, .27, .8); // saklı kırmızı vida
  // --- su: kesit yüzü (birkaç reçine levha)
  const suM = i => new THREE.MeshPhysicalMaterial({ map: st, transparent: true, alphaTest: .02, roughness: .12, clearcoat: 1, color: i ? 0xffffff : 0xffffff, opacity: i ? .55 : .8, depthWrite: false, side: THREE.DoubleSide });
  for (const [i, z] of [[3, -1.98], [2, -1.26], [1, -.54], [0, -.06]]) { const e = new THREE.Mesh(g0, suM(i)); e.position.set(0, 8, z); e.renderOrder = 10 - i; s.add(e); }
  const cukur = (x, t) => { const g = sm(Z.girdap - 2, 27, t) * (1 - sm(39, 43, t)); return g * 1.5 * Math.exp(-Math.pow((x - GX) / (.55 + g * .5), 2)); };
  const su = t => { sg.globalCompositeOperation = 'source-over'; sg.filter = 'none'; sg.clearRect(0, 0, MW, MH); const gr = sg.createLinearGradient(0, Y(14), 0, Y(1.6)); gr.addColorStop(0, 'rgba(72,170,165,.92)'); gr.addColorStop(.12, 'rgba(38,120,128,.95)'); gr.addColorStop(1, 'rgba(24,80,98,.95)');
    const ys = golY(t), dal = x => Math.sin(x * 5 + t * 5) * .025 + Math.sin(x * 11 - t * 8) * .012 * (1 + 3 * sm(18, 25, t));
    sg.fillStyle = gr; sg.beginPath(); const alt = t > Z.iplik ? 9 : 12.75; sg.moveTo(0, Y(alt)); for (let x = -5; x <= 2.95; x += .1) sg.lineTo(X(x), Y(ys - cukur(x, t) + dal(x))); sg.lineTo(X(2.95), Y(alt)); sg.fill();
    const my = madenY(t); if (t > Z.iplik) { sg.beginPath(); sg.moveTo(0, MH); for (let x = -5; x <= 5; x += .1) sg.lineTo(X(x), Y(Math.min(my, 13.75) + dal(x * 1.3) * 1.8)); sg.lineTo(MW, MH); sg.fill(); }
    // kuyudan düşen su (dolana kadar)
    if (t > Z.iplik && my < 8.2) { const d = delik(t), w = Math.min(.8, d * .75) * sm(Z.iplik, 14, t) + .025; const seyir = lin(Z.iplik, Z.iplik + .7, t), dip = mix(8, KAT[0][0], seyir); sg.beginPath(); for (let i = 0; i <= 24; i++) { const y = mix(ys, dip, i / 24); sg.lineTo(X(GX - w * (1 + .16 * Math.sin(y * 9 + t * 22)) - .1 * lin(8, 7, y)), Y(y)); } for (let i = 24; i >= 0; i--) { const y = mix(ys, dip, i / 24); sg.lineTo(X(GX + w * (1 + .16 * Math.sin(y * 8 + t * 25 + 1)) + .1 * lin(8, 7, y)), Y(y)); } sg.fill();
      // kat zeminlerinden akan ve asansör boşluğuna dökülen su
      const ak = (y, t0, x1) => { const u = lin(t0, t0 + 2.2, t); if (u > 0) { const k = .1 + .16 * lin(t0, t0 + 8, t); sg.beginPath(); sg.moveTo(X(mix(GX, -4.4, u)), Y(y)); for (let x = mix(GX, -4.4, u); x <= mix(GX, x1, u); x += .12) sg.lineTo(X(x), Y(y + k * (.75 + .35 * Math.sin(x * 7 - t * 13)))); sg.lineTo(X(mix(GX, x1, u)), Y(y)); sg.fill(); } return u; };
      for (let i = 0; i < 2; i++) { const u = ak(KAT[i][0], 11 + i * 2.6, 3.15); if (u >= 1 && my < KAT[i][0]) { const q = .06 + .08 * lin(13, 24, t); sg.fillRect(X(3.12), Y(KAT[i][0] + .2), X(3.12 + q) - X(3.12), Y(Math.max(my, KAT[i + 1][0])) - Y(KAT[i][0] + .2)); const w2 = d * lin(17 + i * 5, 24 + i * 5, t); if (w2 > .05) sg.fillRect(X(GX - w2 * .6), Y(KAT[i][0] + .2), X(GX + w2 * .6) - X(GX - w2 * .6), Y(Math.max(my, KAT[i + 1][0])) - Y(KAT[i][0] + .2)); } } }
    sg.globalCompositeOperation = 'destination-in'; sg.filter = 'blur(1px)'; sg.fillStyle = '#000'; const c2 = su.c || (su.c = Object.assign(document.createElement('canvas'), { width: MW, height: MH })), g2 = c2.getContext('2d'); g2.clearRect(0, 0, MW, MH); g2.fillStyle = '#000'; bosluk(g2, t); sg.drawImage(c2, 0, 0);
    st.needsUpdate = true; };
  st.colorSpace = THREE.SRGBColorSpace;
  // göl yüzeyi (üstten görünen)
  const yg = new THREE.PlaneGeometry(7.95, D - .1, 90, 22); yg.rotateX(-PI / 2); const ym = new THREE.MeshPhysicalMaterial({ color: 0x3f9c98, roughness: .13, clearcoat: 1, transparent: true, opacity: .93, side: THREE.DoubleSide }); const yuzey = new THREE.Mesh(yg, ym); yuzey.position.set(-1.02, 0, -D / 2); yuzey.receiveShadow = true; s.add(yuzey); const yp = yg.attributes.position, y0 = yp.array.slice();
  const golZ = -D / 2, cukur2 = (x, z, t) => { const g = sm(Z.girdap - 2, 27, t) * (1 - sm(39, 43, t)), r = Math.hypot(x - GX, (z - golZ) * 1.0); return g * 1.5 * Math.exp(-Math.pow(r / (.55 + g * .5), 2)); };
  // köpük ve damla: küçük beyaz bilyeler
  const KN = 520, kop = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 7, 5), mat(0xf2fffb, { r: .25, cc: 1, e: 0x9fd8d0, ei: .6, dw: false }), KN); kop.castShadow = true; kop.frustumCulled = false; s.add(kop); const kr = rnd(77), kp = [...Array(KN)].map(() => [kr(), kr(), kr(), kr()]), M4 = new THREE.Matrix4();
  // tuz direkleri + raylar + lambalar
  const tuz = mat(0xf4e8e0, { r: .55 }), dir = []; KAT.forEach((k, j) => [-3.3, .75, 2.1].forEach((x, i) => { const e = kutu(s, .62, k[1] - k[0] + .1, .7, tuz, x, (k[0] + k[1]) / 2, -2.05); e.rotation.y = .1 * i; dir.push([e, x, j]); }));
  const ampul = []; KAT.forEach((k, j) => [-2.4, 1.4].forEach(x => { const a = kure(s, .065, mat(0xffe9b0, { e: 0xffc060, ei: 5 }), x, k[1] - .22, -.7); a.castShadow = false; sil(s, .008, .008, .2, mat(0x222222), x, k[1] - .1, -.7, 6); const l = new THREE.PointLight(0xffb45e, 3.2, 4.2, 1.8); l.position.set(x, k[1] - .35, -.75); s.add(l); ampul.push([a, l]); }));
  // asansör
  const demir = mat(0x6d7072, { m: .8, r: .35 }), sari = mat(0xe8a91c, { r: .4, cc: .6 }), kirmizi = mat(0xb9392a, { r: .45, cc: .5 });
  const kafes = new THREE.Group(); s.add(kafes); kutu(kafes, .76, .06, 1, sari, 0, 0, 0); kutu(kafes, .76, .06, 1, sari, 0, 1.0, 0); for (const x of [-.35, .35]) for (const z of [-.46, .46]) kutu(kafes, .05, 1, .05, sari, x, .5, z); const halat = sil(s, .018, .018, 1, demir, SX, 10, -.8, 6);
  const kuleA = new THREE.Group(); kuleA.position.set(SX, 14.35, -.8); s.add(kuleA); for (const x of [-.42, .42]) { const e = kutu(kuleA, .09, 1.9, .09, kirmizi, x, .95, 0); e.rotation.z = x > 0 ? .1 : -.1; } kutu(kuleA, .8, .1, .16, kirmizi, 0, 1.85, 0); const makara = sil(kuleA, .3, .3, .08, demir, 0, 1.95, 0, 20); makara.rotation.x = PI / 2; for (let i = 0; i < 4; i++) { const c = kutu(makara, .5, .03, .05, sari, 0, 0, 0); c.rotation.y = i * PI / 4; }
  // sondaj platformu
  const plat = new THREE.Group(); s.add(plat); const cam = mat(0xffffff, { map: ahsap(214, 172, 116, 6), r: .55 }); kutu(plat, 1.7, .14, 1.35, cam, 0, .3, 0); for (const x of [-.7, .7]) for (const z of [-.5, .5]) sil(plat, .05, .05, 1.2, demir, x, -.25, z, 8);
  for (const x of [-1, 1]) for (const z of [-1, 1]) { const e = kutu(plat, .07, 2.5, .07, kirmizi, x * .3, 1.6, z * .3); e.rotation.set(-z * .1, 0, x * .1); } for (let i = 0; i < 4; i++) { const g = .74 - i * .15; for (const z of [-1, 1]) { const e = kutu(plat, g * 1.1, .035, .035, kirmizi, 0, .7 + i * .55, z * g * .42); e.rotation.z = i % 2 ? .5 : -.5; } } kutu(plat, .34, .16, .34, sari, 0, 2.86, 0); kutu(plat, .5, .45, .42, mat(0xf0e6d2), -.55, .6, -.35);
  const boru = new THREE.Group(); s.add(boru); const borum = sil(boru, .05, .05, 1, demir, 0, 0, 0, 12), uc = new THREE.Group(); boru.add(uc); const ucm = new THREE.Mesh(new THREE.ConeGeometry(.17, .34, 6), mat(0xd9dde0, { m: .9, r: .22 })); ucm.rotation.x = PI; ucm.position.y = -.1; ucm.castShadow = true; uc.add(ucm); for (let i = 0; i < 3; i++) { const e = kutu(uc, .32, .05, .05, sari, 0, .08, 0); e.rotation.y = i * PI / 3; }
  const ekip = [...Array(7)].map((_, i) => figur(s, [0x2f6d8c, 0xd8632f, 0x3c7a4c][i % 3], { boy: .5, sapka: 0xd9d2bd }));
  // mavnalar
  const mr = rnd(9), mavna = [...Array(11)].map((_, i) => { const g = new THREE.Group(); kutu(g, .95, .22, .42, mat([0x9c3b2c, 0x35566b, 0x6a6f3a, 0xc98a2b][i % 4], { r: .5, cc: .4 }), 0, 0, 0); kutu(g, .8, .1, .3, mat(0x3a2a20), 0, .1, 0); if (i % 3 === 0) kutu(g, .2, .22, .24, mat(0xf0e6d2), -.32, .2, 0); s.add(g); return g; });
  // madenciler: 55
  const M = [...Array(55)].map((_, i) => { const k = i < 7 ? 0 : i < 27 ? 1 : 2, f = figur(s, [0xd8632f, 0x2f6d8c, 0xe8b93a, 0x7a4a86][i % 4], { boy: .56, sapka: 0xd9d2bd, lamba: 1 }); const r = rnd(i * 91 + 5); r(); return { f, k, x: -3.7 + r() * 6.2, z: -.35 - r() * 1.2, r: r(), sira: i }; });
  M[0].x = -.35; M[0].z = -.5; M[1].x = -1.75; M[1].z = -.6; M[2].x = 1.2; M[3].x = -2.9;
  // üst kattakiler ilk seferle, en alttakiler son seferle çıkar
  const agac = (x, z, b) => { sil(s, .05, .07, .5 * b, mat(0x5a3a22), x, 14.35 + .25 * b, z, 8); [0, 1, 2].forEach(i => { const c = new THREE.Mesh(new THREE.ConeGeometry((.42 - i * .1) * b, .55 * b, 9), mat(0x3f6b3a, { r: .8 })); c.position.set(x, 14.35 + (.6 + i * .32) * b, z); c.castShadow = c.receiveShadow = true; s.add(c); }); };
  agac(4.6, -2.1, 1.1); agac(4.75, -.7, .75); agac(2.85, -2.35, .9);
  // sayaç: kameraya bağlı pirinç levha
  const sc2 = document.createElement('canvas'); sc2.width = 512; sc2.height = 200; const cg = sc2.getContext('2d'), ct = new THREE.CanvasTexture(sc2); ct.colorSpace = THREE.SRGBColorSpace; const lev = new THREE.Mesh(new THREE.PlaneGeometry(.46, .18), new THREE.MeshBasicMaterial({ map: ct, transparent: true, depthTest: false, toneMapped: false })); lev.position.set(0, .74, 0); S.ust.add(lev); let son = -1;
  const sayac = (n, z) => { const key = n + '|' + Math.round(z * 20); if (key === son) return; son = key; cg.clearRect(0, 0, 512, 200); firca(cg, 6, 6, 500, 188); cg.fillStyle = '#c99a48'; cg.font = '600 40px Bahnschrift, "Barlow Condensed", "DejaVu Sans Condensed", sans-serif'; cg.textBaseline = 'middle'; cg.fillText('MEN', 62, 76); cg.fillText('BELOW', 62, 124); const o = z * 40; cg.save(); cg.beginPath(); cg.rect(230, 16, 260, 168); cg.clip(); cg.fillStyle = n ? '#fff1d0' : '#8fe0a0'; cg.font = '700 170px Bahnschrift, "Barlow Condensed", "DejaVu Sans Condensed", sans-serif'; cg.textAlign = 'center'; cg.fillText(String(n), 365, 108 - o); cg.restore(); cg.textAlign = 'left'; ct.needsUpdate = true; };
  const KAM = [[0, 0, 8.4, -1, 45, 16, 9], [1, 0, 8.4, -1, 44.5, 15, 9], [3, -.9, 14.3, -1.1, 11.5, 20, 13], [4, -.9, 13.2, -.4, 10, 14, 8], [8.4, -.8, 7.75, -.7, 7.8, 8, 4], [11.4, -.9, 7.7, -.7, 7, 3, 3], [13.4, -.6, 7.75, -.7, 9, 5, 4], [16, .3, 11.6, -.9, 24, 13, 8], [19.5, 0, 8.4, -1, 46, 13, 9], [28, .1, 8.4, -1, 45, -8, 10], [33.4, 2.1, 9.4, -1, 30, -8, 9], [37.6, 3.0, 13.2, -1, 24, -5, 13], [40.5, 1.4, 12.2, -1.2, 38, 8, 16], [43, .8, 12.6, -1.2, 45, 5, 17], [50, .6, 12.6, -1.2, 45, -6, 14]];
  const GOK = gokyuzu(S, { ust: '#1f6fae', orta: '#5fb0d6', alt: '#f4e3bf', bulut: '#fffaf0', golge: '#8fb4d2', kenar: '#ffffff' }, 5);
  const LV = S.levhalar([[.1, 3.3, -.74, 'THIS DRILL IS ABOUT TO', 'DRAIN A WHOLE LAKE'], [3.9, 7.4, -.74, 'LOUISIANA, 1980', '55 miners are down there'], [38.2, 41, -.74, 'EVERYONE GOT OUT.'], [46.6, 50.2, -.74, '9 OF THE 11 BARGES', 'CAME BACK UP.']]);
  function ciz(t) {
    maske(t); su(t); const ys = golY(t), my = madenY(t);
    for (let i = 0; i < yp.count; i++) { const x = y0[i * 3] - 1.02, z = y0[i * 3 + 2] - D / 2; yp.array[i * 3 + 1] = ys - cukur2(x, z, t) + Math.sin(x * 5 + t * 5) * .025 + Math.sin(z * 9 - t * 6 + x * 3) * .015 * (1 + 2 * sm(18, 25, t)); } yp.needsUpdate = true; yg.computeVertexNormals(); yuzey.visible = !(t > 36.5 && t < 40.9);
    // platform: sıkışır, eğilir, devrilip kaybolur
    const e = sm(12.6, Z.kule, t), d = lin(Z.kule, 19.6, t); plat.position.set(GX, ys - d * d * 4.6, golZ + .1); plat.rotation.set(0, d * 1.2, -e * .16 - d * 1.15 + Math.sin(t * 26) * .004 * (t < 9 ? 1 : 0)); plat.visible = d < 1;
    const by = matkapY(t), ust = plat.position.y + 2.7; boru.visible = d < .25; boru.position.set(GX, 0, golZ + .1); boru.rotation.z = 0; borum.scale.y = ust - by; borum.position.y = (ust + by) / 2; uc.position.y = by + .2; uc.rotation.y = -t * 15 * (t < Z.delme + .5 ? 1 : 0); borum.rotation.y = -t * 15;
    boru.position.z = mix(golZ + .1, .1, sm(2.4, 3.6, t)) - .45 * sm(8.7, 9.3, t); // kesit yüzüne yakın görünsün
    ekip.forEach((f, i) => { const g = lin(13 + i * .22, 15 + i * .22, t), ax = [-.6, -.2, .45, .62, .1, -.65, .35][i], az = [.45, .5, .4, -.1, -.45, .1, -.4][i]; const x = mix(GX + ax, 2.75 + (i % 2) * .22, g), z = mix(golZ + .1 + az, -.35 - i * .3, g), y = mix(plat.position.y + .37, 14.35, g) + Math.sin(g * PI) * .5 + (g > 0 && g < 1 ? Math.abs(Math.sin(t * 14 + i)) * .12 : 0); f.position.set(x, y, z); f.rotation.set(0, mix(i * 1.1, -1.3, g), g > 0 && g < 1 ? Math.sin(t * 14 + i) * .15 : 0); });
    // lambalar üç kez söner: tahliye işareti
    const isa = t > 12.4 && t < 14.8 && ((t - 12.4) / .8 % 1) < .45 ? 0 : 1; ampul.forEach(([a, l], i) => { const bat = my > KAT[i >> 1][1] - .5; const v = bat ? 0 : isa * (.92 + .08 * Math.sin(t * 9 + i)); a.material.emissiveIntensity = 5 * v; l.intensity = 3.2 * v; });
    // asansör
    let ky = KAT[0][0] + .04, icer = -1; for (let i = 0; i < 7; i++) { const [a, b] = SEFER[i], taban = KAT[0][0]; if (t >= a && t < b) { ky = mix(taban, 14.4, sm(a, b, t)); icer = i; } else if (t >= b && t < b + 1) ky = mix(14.4, KAT[0][0], sm(b + .15, b + .95, t)); } if (t >= SEFER[6][1]) ky = 14.4; if (t < 20) ky = KAT[0][0] + .04; kafes.position.set(SX, ky, -.8); halat.scale.y = 16.3 - ky - 1; halat.position.y = (16.3 + ky + 1) / 2; makara.rotation.y = ky * 3;
    M.forEach((m, i) => { const f = m.f, sf = Math.floor(i / 8), [ka, vr] = SEFER[sf], taban = KAT[m.k][0]; let x = m.x, y = taban, z = m.z, ry = m.r * 6, rz = 0, hop = 0; f.bas.rotation.set(0, 0, 0);
      if (t < 11.2) { if (i % 3 === 0) f.bas.rotation.x = .25 + Math.sin(t * 5 + i) * .2; hop = i % 4 === 1 ? Math.max(0, Math.sin(t * 5 + i)) * .03 : 0; if (i < 2 && t > Z.delme) { ry = mix(ry, i ? .9 : -.7, sm(9.4, 9.8, t)); f.bas.rotation.x = -.5 * sm(9.6, 10, t); } }
      else { const kuy = Math.min(1, (t - 12.8 - m.r * 1.5) / 4.5), hx = Math.max(.72, 2.72 - (i % 8) * .26 - Math.max(0, (ka - Math.max(t, 18)) / 2.35) * .2), u = lin(0, 1, kuy); if (t < 12.8 + m.r * 1.5) { f.bas.rotation.x = -.45; ry = mix(ry, 0, .8); } else { x = mix(m.x, hx, u); z = mix(m.z, -.35 - (i % 4) * .33, u); ry = PI / 2; const ko = u < 1 ? 1 : .35; hop = Math.abs(Math.sin(t * 13 + i * 2)) * .13 * ko; rz = Math.sin(t * 13 + i * 2) * .16 * ko; }
        // su bastıkça üst kata tırman (rampa): araçlarla kaçış
        const tir = (tt, k) => { if (t > tt) { const g = sm(tt, tt + 1.5, t); y = mix(KAT[k][0], KAT[k - 1][0], g); if (g < 1) { x = mix(x, 3.3, Math.min(1, Math.sin(g * PI) * 2.5)); hop = 0; } } };
        if (m.k === 2) { tir(15.2 + m.r * 2.4, 2); tir(18.4 + m.r * 2.6, 1); } else if (m.k === 1) tir(16 + m.r * 2.2 - (sf < 2 ? 1 : 0), 1);
        if (t >= ka - .25) { const g = sm(ka - .25, ka, t); x = mix(x, SX - .26 + (i % 4) * .17, g); z = mix(z, -.55 - (i % 8 > 3 ? .45 : 0), g); y = t >= ka ? kafes.position.y + .04 : mix(y, kafes.position.y + .04, g); hop = 0; rz = 0; ry = 0; }
        if (t >= vr) { const g = lin(vr, vr + .8, t), sx = 2.7 + (i % 11) * .205, sz = -.18 - Math.floor(i / 11) * .42; x = mix(x, sx, g); z = mix(-.8, sz, g); y = 14.36; hop = g < 1 ? Math.abs(Math.sin(t * 15)) * .1 : (t > 44 ? Math.max(0, Math.sin(t * 7 + i * 1.7)) * .06 : 0); ry = mix(0, -1.35 + m.r * .4, g); } }
      f.lamba.material.emissiveIntensity = t > vr ? .15 : 5; f.position.set(x, y + hop, z); f.rotation.set(0, ry, rz); });
    mavna.forEach((g, i) => { const t0 = BATIS[i], aci0 = i * 2.4; let x = -3.9 + (i * 1.37 % 6), z = -.35 - (i * .83 % 2), y, rz = Math.sin(t * 2 + i) * .03, ry = Math.sin(i * 7) * .5; if (Math.abs(x - GX) < 1.3) x += x > GX ? 1.4 : -1.2; x = Math.min(2, x);
      const R0 = Math.hypot(x - GX, z - golZ), a0 = Math.atan2(z - golZ, x - GX), u = lin(Z.girdap, t0, t); g.visible = true; if (u > 0) { const R = R0 * Math.pow(1 - u, .7), a = a0 + Math.pow(u, 1.6) * 9; x = GX + Math.cos(a) * R; z = golZ + Math.sin(a) * R * .75; ry = -a + PI / 2; rz = -u * .3; }
      y = ys + .06 - cukur2(x, z, t); if (u >= 1) { const f = t - t0; y -= f * f * 7; rz = -1.3; ry = i; g.visible = y > 7.4; }
      if (i < 9 && t > CIKIS[i] - .35) { const f = t - CIKIS[i]; g.visible = true; x = [-3.7, 1.2, -2.2, .1, -4.1, 1.7, -3, -1.1, .9][i]; z = [-.6, -1.9, -2.1, -.7, -1.7, -.8, -1.2, -1.5, -1.3][i]; y = f < 0 ? mix(ys - 1.4, ys, 1 + f / .35) : ys + .06 + Math.abs(Math.sin(Math.min(f, 1.05) * PI / .7)) * .95 * Math.exp(-f * 1.7); rz = Math.sin(f * 9) * .7 * Math.exp(-Math.max(0, f) * 2); ry = i * .7 + f * .1; }
      g.position.set(x, y, z); g.rotation.set(0, ry, rz); });
    dir.forEach(([e, x, j]) => { const k = sm(20 + (2 - j) * 2 + Math.abs(x - GX), 27 + (2 - j) * 2, t); e.scale.set(1 - k * .75, 1, 1 - k * .75); });
    // köpük
    const guc = sm(Z.iplik, 20, t), kn = Math.floor(KN * (.03 + .97 * guc)); for (let i = 0; i < KN; i++) { const [a, b, c, q] = kp[i]; let x = 0, y = -50, z = 0, r = .001; if (i < kn && t > Z.iplik) { const hz = .8 + q * .5, f = (t * hz + a) % 1;
        if (i % 3 === 0 && my < 8) { y = mix(ys - .3, Math.max(my, KAT[0][0]), f * f); x = GX + (b - .5) * delik(t) * 1.3; z = -.02 - c * 1.6; r = .02 + q * .035; } // düşen
        else if (i % 3 === 1 && my < KAT[0][1]) { const yt = i % 2 && my < KAT[0][0] ? KAT[0][0] : Math.max(my, KAT[2][0]); x = GX + (b - .5) * 2.4 * f * (1 + guc); y = yt + Math.sin(f * PI) * (.12 + q * .5) * guc + .03; z = -.1 - c * 1.7; r = (.02 + q * .045) * (1 - f * .6); } // sıçrayan
        else if (t > Z.girdap && t < 41) { const R = (1 - f) * (.4 + b * 2.4), an = a * 6.28 + f * 8 + t * 1.2; x = GX + Math.cos(an) * R; z = golZ + Math.sin(an) * Math.min(R, 1.25) * .95; x = Math.max(-4.8, Math.min(2.2, x)); y = ys - cukur2(x, z, t) + .02; r = (.015 + q * .03) * sm(Z.girdap, 22, t) * (1 - sm(36, 37, t)); } }
      if (t > Z.dolus && t < 48.5 && i % 2 === 0) { const f = (t * 1.1 + a) % 1; x = mix(-4.95, -3.7, f) + (b - .5) * .3; y = mix(14.3, ys, f * f); z = -.4 - c * 1.7; r = .025 + q * .045; } // kanaldan dönen şelale
      M4.makeScale(r, r, r); M4.setPosition(x, y, z); kop.setMatrixAt(i, M4); } kop.instanceMatrix.needsUpdate = true;
    let n = asagida(t), z = 0; const vv = SEFER.find(q => t >= q[1] && t < q[1] + .2); if (vv) z = (1 - (t - vv[1]) / .2); sayac(n, z); LV(t);
    S.kamera(KAM, t, 0, 0); GOK(t, S.kamera.yaw, S.kamera.pitch); S.ciz(t, egri([[0, 1.1], [14, 1.1], [20, .55], [34, .6], [38, .9], [50, .9]], t));
  }
  return { canvas: S.canvas, ciz: (Z => v => ciz(Z(v)))(hizla(cfg.zaman)) };
}
