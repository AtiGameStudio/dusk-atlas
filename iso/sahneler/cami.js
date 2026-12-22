// Gece cami avlusu: piksel izometrik maket (noel.js yardımcıları). Kubbe, iki minare, mahya, şadırvan, revak, kandiller, Kur an okuyan figür, kedi.
// 640x360 çizilir, ffmpeg neighbor ile 1920x1080'e büyütülür. Her şey t'ye bağlı (kare kare kayıt aynı çıkar).
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';

let W = 640, H = 360; const SW = 0.15, PI = Math.PI;
const KAM = { az: 40, el: 30, hedef: [-0.3, 2.2, -0.3], zoom: 7.7 };

// ---------- yardımcılar ----------
function rnd(seed) { let s = (seed >>> 0) || 1; return () => { s = (Math.imul(s, 1664525) + 1013904223) >>> 0; return s / 4294967296; }; }
const hash = x => { const s = Math.sin(x * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
const sm = (a, b, x) => { const u = Math.min(1, Math.max(0, (x - a) / (b - a))); return u * u * (3 - 2 * u); };
function doku(w, h, fn, rep) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); g.imageSmoothingEnabled = false; fn(g, w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.magFilter = t.minFilter = THREE.NearestFilter; t.generateMipmaps = false;
  if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); }
  return t;
}
// [[t, değer], ...] doğrusal ara değer
const egri = (k, t, v0) => { if (!k) return v0; if (t <= k[0][0]) return k[0][1]; for (let i = 1; i < k.length; i++) if (t <= k[i][0]) { const u = (t - k[i - 1][0]) / (k[i][0] - k[i - 1][0]); return k[i - 1][1] + (k[i][1] - k[i - 1][1]) * u * u * (3 - 2 * u); } return k[k.length - 1][1]; };
const tekrar = (t, rx, ry) => { const c = t.clone(); c.needsUpdate = true; c.wrapS = c.wrapT = THREE.RepeatWrapping; c.repeat.set(rx, ry); return c; };
function mat(c, o = {}) {
  return new THREE.MeshStandardMaterial({ color: c, roughness: o.r ?? .85, metalness: o.m ?? 0, map: o.map || null, emissive: o.e ?? 0, emissiveIntensity: o.ei ?? 1,
    flatShading: true, transparent: !!o.tr, opacity: o.op ?? 1, side: o.side ?? THREE.FrontSide, depthWrite: o.dw ?? true, clippingPlanes: o.clip || null });
}
const parlak = (tex, k = 1, o = {}) => { const m = new THREE.MeshBasicMaterial({ map: tex, transparent: !!o.tr, clippingPlanes: o.clip || null }); m.color.setScalar(k); return m; };
function kutu(p, w, h, d, m, x, y, z, o = {}) {
  const me = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); me.position.set(x, y + h / 2, z);
  me.rotation.set(o.rx || 0, o.ry || 0, o.rz || 0); me.castShadow = o.cs ?? true; me.receiveShadow = true; p.add(me); return me;
}
function duz(p, w, h, m, x, y, z, rx = 0, ry = 0) {
  const me = new THREE.Mesh(new THREE.PlaneGeometry(w, h), m); me.position.set(x, y, z); me.rotation.set(rx, ry, 0, 'YXZ'); me.receiveShadow = true; p.add(me); return me;
}
function silindir(p, r, h, m, x, y, z, n = 8) { const me = new THREE.Mesh(new THREE.CylinderGeometry(r, r, h, n), m); me.position.set(x, y + h / 2, z); me.castShadow = me.receiveShadow = true; p.add(me); return me; }


// ---------- son işlem: kenar karartma + renk + dither (piksel palet hissi) ----------
const PIKSEL = {
  uniforms: { tDiffuse: { value: null }, zaman: { value: 0 }, boyut: { value: null } },
  vertexShader: 'varying vec2 vUv; void main(){ vUv=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader: `uniform sampler2D tDiffuse; uniform float zaman; uniform vec2 boyut; varying vec2 vUv;
  float bayer(vec2 p){ p=mod(floor(p),4.); float i=p.x+p.y*4.;
    return (i<1.?0.:i<2.?8.:i<3.?2.:i<4.?10.:i<5.?12.:i<6.?4.:i<7.?14.:i<8.?6.:i<9.?3.:i<10.?11.:i<11.?1.:i<12.?9.:i<13.?15.:i<14.?7.:i<15.?13.:5.)/16.; }
  void main(){
    vec3 c=texture2D(tDiffuse,vUv).rgb;
    vec2 q=(vUv-.5)*vec2(1.,.75); c*=1.-dot(q,q)*1.1;
    c=max(c, vec3(.018,.022,.04));
    float l=dot(c,vec3(.299,.587,.114)); c=mix(vec3(l),c,1.15);
    vec2 px=floor(vUv*boyut);
    c=floor(c*22.+bayer(px))/22.;
    gl_FragColor=vec4(c,1.);
  }`
};

// taş zeminde sıcak ışık havuzu (toplamalı)
function havuzMat(renk, g) {
  return new THREE.ShaderMaterial({
    uniforms: { c: { value: new THREE.Color(renk) }, g: { value: g }, t: { value: 0 } },
    vertexShader: 'varying vec2 vUv; void main(){ vUv=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
    fragmentShader: `uniform vec3 c; uniform float g,t; varying vec2 vUv; void main(){ float d=length(vUv-.5)*2.; float a=pow(max(0.,1.-d),2.); gl_FragColor=vec4(c*a*g*(.94+.06*sin(t*1.3)),1.); }`,
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
  });
}

const D_ = {
  tas: doku(32, 32, (g, w, h) => { const r = rnd(5); g.fillStyle = '#6d6a66'; g.fillRect(0, 0, w, h);
    for (let y = 0; y < h; y += 8) for (let x = 0; x < w; x += 8) { const v = .85 + r() * .25; g.fillStyle = `rgb(${104 * v | 0},${101 * v | 0},${97 * v | 0})`; g.fillRect(x + 1, y + 1, 7, 7); }
    for (let i = 0; i < 60; i++) { g.fillStyle = 'rgba(0,0,0,.15)'; g.fillRect(r() * w | 0, r() * h | 0, 1, 1); } }),
  duvar: doku(32, 32, (g, w, h) => { const r = rnd(9); g.fillStyle = '#9b9384'; g.fillRect(0, 0, w, h);
    for (let y = 0; y < h; y += 6) { g.fillStyle = '#857d70'; g.fillRect(0, y, w, 1); const off = (y / 6) % 2 ? 5 : 0; for (let x = off; x < w; x += 10) g.fillRect(x, y, 1, 6); }
    for (let i = 0; i < 50; i++) { g.fillStyle = 'rgba(40,30,20,.12)'; g.fillRect(r() * w | 0, r() * h | 0, 2, 1); } }),
  kursun: doku(16, 16, (g, w, h) => { g.fillStyle = '#6e6e70'; g.fillRect(0, 0, w, h); g.fillStyle = '#5c5c60'; for (let x = 0; x < w; x += 4) g.fillRect(x, 0, 1, h); }),
  kitap: doku(16, 10, (g, w, h) => { g.fillStyle = '#f2ead6'; g.fillRect(0, 0, w, h); g.fillStyle = '#5a4630'; g.fillRect(7, 0, 2, h);
    g.fillStyle = '#6a5a48'; for (let y = 2; y < h - 1; y += 2) { g.fillRect(1, y, 5, 1); g.fillRect(10, y, 5, 1); } }),
};

// kemerli pencere cephesi: map + emissiveMap (yanan camlar)
function cephe(gen, yuk, satir, n, renkler) {
  const px = 16, dw = Math.max(16, Math.round(gen * px / 2)), dh = Math.max(16, Math.round(yuk * px / 2));
  const a = document.createElement('canvas'), b = document.createElement('canvas'); a.width = b.width = dw; a.height = b.height = dh;
  const g = a.getContext('2d'), gi = b.getContext('2d'), r = rnd(dw * 7 + dh);
  g.fillStyle = '#9b9384'; g.fillRect(0, 0, dw, dh); gi.fillStyle = '#000'; gi.fillRect(0, 0, dw, dh);
  for (let y = 0; y < dh; y += 5) { g.fillStyle = '#8a8274'; g.fillRect(0, y, dw, 1); }
  for (let i = 0; i < dw * dh / 40; i++) { g.fillStyle = 'rgba(30,25,20,.12)'; g.fillRect(r() * dw | 0, r() * dh | 0, 2, 1); }
  satir.forEach(([y0, hh], si) => {
    const yy = Math.round(y0 * dh), H_ = Math.round(hh * dh), ww = Math.max(3, Math.round(dw / n * .38));
    for (let i = 0; i < n; i++) {
      const cx = Math.round((i + .5) * dw / n), x = cx - (ww >> 1), c = renkler[si % renkler.length];
      g.fillStyle = '#5e574c'; g.fillRect(x - 1, yy - 1, ww + 2, H_ + 2);
      for (const G of [g, gi]) { G.fillStyle = c; G.fillRect(x, yy + (ww >> 1), ww, H_ - (ww >> 1)); for (let k = 0; k <= ww >> 1; k++) { const s = Math.round(Math.sqrt(Math.max(0, (ww / 2) ** 2 - ((ww >> 1) - k) ** 2))); G.fillRect(cx - s, yy + k, s * 2, 1); } }
      g.fillStyle = gi.fillStyle = 'rgba(70,40,20,.9)'; g.fillRect(cx, yy + 2, 1, H_ - 2); gi.fillRect(cx, yy + 2, 1, H_ - 2);
    }
  });
  const tx = c => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.magFilter = t.minFilter = THREE.NearestFilter; t.generateMipmaps = false; return t; };
  return new THREE.MeshStandardMaterial({ map: tx(a), emissiveMap: tx(b), emissive: 0xffffff, emissiveIntensity: .8, roughness: .9, flatShading: true });
}

// gökyüzü: degrade + yıldız + hilal (ekran sabit arka plan)
function gok(W, H, ay) {
  const c = document.createElement('canvas'); c.width = W; c.height = H; const g = c.getContext('2d');
  const gr = g.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, '#04070f'); gr.addColorStop(.55, '#0d1734'); gr.addColorStop(1, '#22305a'); g.fillStyle = gr; g.fillRect(0, 0, W, H);
  const r = rnd(77); for (let i = 0; i < W * H / 260; i++) { const b = 110 + r() * 145 | 0, y = Math.pow(r(), 1.4) * H * .85; g.fillStyle = `rgb(${b},${b},${Math.min(255, b + 25)})`; g.fillRect(r() * W | 0, y | 0, 1, 1); }
  if (ay) { const [x, y, R] = ay; const hg = g.createRadialGradient(x, y, 0, x, y, R * 5); hg.addColorStop(0, 'rgba(150,165,220,.35)'); hg.addColorStop(1, 'rgba(150,165,220,0)'); g.fillStyle = hg; g.fillRect(0, 0, W, H);
    g.save(); g.beginPath(); g.arc(x, y, R, 0, 7); g.clip(); g.fillStyle = '#f6ebc8'; g.fillRect(x - R, y - R, R * 2, R * 2);
    g.fillStyle = '#0a1128'; g.beginPath(); g.arc(x + R * .55, y - R * .25, R * .92, 0, 7); g.fill(); g.restore(); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.magFilter = t.minFilter = THREE.NearestFilter; return t;
}

export async function kur(cfg) {
  if (cfg.dikey) { W = 360; H = 640; }
  const r = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true });
  r.setPixelRatio(1); r.setSize(W, H, false);
  r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFShadowMap;
  r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.25;
  const sahne = new THREE.Scene(); sahne.background = new THREE.Color(0x04070f);
  const kam = new THREE.OrthographicCamera(-1, 1, 1, -1, .1, 500); sahne.add(kam);
  const gokP = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ map: gok(W, H, cfg.ay ?? [W * .8, H * .14, 8]), depthWrite: false, toneMapped: false }));
  gokP.position.z = -480; gokP.renderOrder = -1; kam.add(gokP);
  function kamera(az, el, hx, hy, hz, z) {
    const a = az * PI / 180, e = el * PI / 180, d = 200;
    kam.position.set(hx + Math.sin(a) * Math.cos(e) * d, hy + Math.sin(e) * d, hz + Math.cos(a) * Math.cos(e) * d); kam.lookAt(hx, hy, hz);
    const asp = W / H; kam.top = z; kam.bottom = -z; kam.left = -z * asp; kam.right = z * asp; kam.updateProjectionMatrix(); gokP.scale.set(2 * z * asp, 2 * z, 1);
  }
  const KK = cfg.kamera || [[0, 40, 26, -1, 5, -4, 13]];
  function kameraT(t) {
    const T_ = cfg.sure; t = ((t % T_) + T_) % T_; let i = 0; while (i < KK.length - 1 && t > KK[i + 1][0]) i++;
    const a = KK[i], b = KK[Math.min(i + 1, KK.length - 1)], u = b[0] > a[0] ? (t - a[0]) / (b[0] - a[0]) : 0, k = u * u * (3 - 2 * u);
    const v = a.map((x, j) => x + (b[j] - x) * k); kamera(v[1], v[2], v[3], v[4], v[5], v[6]);
  }
  kameraT(0);
  const komp = new EffectComposer(r, new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType }));
  komp.addPass(new RenderPass(sahne, kam));
  komp.addPass(new UnrealBloomPass(new THREE.Vector2(W, H), .5, .4, .72));
  komp.addPass(new OutputPass());
  const son = new ShaderPass(PIKSEL); son.uniforms.boyut.value = new THREE.Vector2(W, H); komp.addPass(son);

  // ---------- ışık ----------
  sahne.add(new THREE.HemisphereLight(0x5a70b0, 0x1c1e28, 2.4));
  const ay = new THREE.DirectionalLight(0x9fb2e8, 1.1); ay.position.set(8, 14, 6); ay.castShadow = true; ay.shadow.mapSize.set(1024, 1024);
  Object.assign(ay.shadow.camera, { left: -22, right: 22, top: 22, bottom: -22 }); ay.shadow.bias = -.002; sahne.add(ay);
  const isiklar = [];
  function nokta(x, y, z, renk, g, menzil) { const L = new THREE.PointLight(renk, g, menzil, 2); L.position.set(x, y, z); sahne.add(L); isiklar.push([L, g, hash(x * 3 + z)]); return L; }

  const D = new THREE.Group(); sahne.add(D);
  const KARLI = cfg.ortam === 'kar', ISLAK = cfg.ortam === 'yagmur';
  const tas = KARLI ? mat(0xb4bed2, { r: .95 }) : mat(ISLAK ? 0x9a9aa0 : 0xffffff, { map: tekrar(D_.tas, 40, 40), r: ISLAK ? .35 : .85, m: ISLAK ? .35 : 0 }), duvarM = mat(0xffffff, { map: tekrar(D_.duvar, 4, 4) });
  const kursun = KARLI ? mat(0xc4cee2, { r: .95 }) : mat(0xffffff, { map: tekrar(D_.kursun, 6, 6), r: .55, m: .35 }), koyu = mat(0x2a2622), alemM = mat(0xc9a24a, { r: .4, m: .7, e: 0x3a2a10 });
  const hav = []; function havuz(x, z, s, renk, g) { const m = new THREE.Mesh(new THREE.PlaneGeometry(s, s), havuzMat(renk, g)); m.rotation.x = -PI / 2; m.position.set(x, .02, z); m.renderOrder = 2; D.add(m); hav.push(m); }

  // zemin: avlu taşı, dışı koyu toprak/çim
  { const taban = new THREE.Mesh(new THREE.BoxGeometry(32, 2, 40), [mat(0x2a211b), mat(0x2a211b), mat(0x1c2418), mat(0x1c2418), mat(0x2a211b), mat(0x2a211b)]); taban.position.set(-1, -1.01, -6); taban.receiveShadow = true; D.add(taban);
    const ust = new THREE.Mesh(new THREE.BoxGeometry(32.2, .5, 40.2), mat(0x1f2a1c)); ust.position.set(-1, -.27, -6); D.add(ust); }
  { const a = duz(D, 26, 28, tas, 0, 0, 0, -PI / 2); a.position.set(-1, 0, -2); }
  // ---------- cami gövdesi ----------
  const C = new THREE.Group(); D.add(C);
  const yukG = 7.5, zOn = -8, zArka = -20, xG = 6.5;
  const onYuz = cephe(xG * 2, yukG, [[.18, .3], [.6, .26]], 5, ['#ffcf86', '#ffb866']), yanYuz = cephe(12, yukG, [[.18, .3], [.6, .26]], 4, ['#ffcf86', '#ffb866']);
  { const m = new THREE.Mesh(new THREE.BoxGeometry(xG * 2, yukG, zOn - zArka), [yanYuz, yanYuz, duvarM, duvarM, onYuz, onYuz]); m.position.set(0, yukG / 2, (zOn + zArka) / 2); m.castShadow = m.receiveShadow = true; C.add(m); }
  kutu(C, xG * 2 + .4, .35, zOn - zArka + .4, duvarM, 0, yukG, (zOn + zArka) / 2);
  // kasnak + ana kubbe
  const kz = (zOn + zArka) / 2;
  silindir(C, 4.3, 1.8, duvarM, 0, yukG + .35, kz, 16);
  for (let i = 0; i < 16; i++) { const a = i / 16 * PI * 2, w = kutu(C, .32, .8, .05, new THREE.MeshBasicMaterial({ color: new THREE.Color(0xffc070).multiplyScalar(1.6) }), Math.sin(a) * 4.31, yukG + .75, kz + Math.cos(a) * 4.31, { ry: a, cs: false }); }
  { const k = new THREE.Mesh(new THREE.SphereGeometry(4.5, 20, 10, 0, PI * 2, 0, PI / 2), kursun); k.position.set(0, yukG + 2.15, kz); k.castShadow = k.receiveShadow = true; C.add(k);
    silindir(C, .12, 1.2, alemM, 0, yukG + 6.6, kz, 6); const t = new THREE.Mesh(new THREE.TorusGeometry(.32, .07, 4, 10, PI * 1.5), alemM); t.position.set(0, yukG + 8.1, kz); t.rotation.z = PI * .75; C.add(t); }
  // köşe kubbecikleri
  for (const [x, z] of [[-4.8, zOn - 1.8], [4.8, zOn - 1.8], [-4.8, zArka + 1.8], [4.8, zArka + 1.8]]) {
    silindir(C, 1.2, .6, duvarM, x, yukG + .35, z, 10); const k = new THREE.Mesh(new THREE.SphereGeometry(1.3, 12, 6, 0, PI * 2, 0, PI / 2), kursun); k.position.set(x, yukG + .95, z); k.castShadow = true; C.add(k);
    silindir(C, .05, .5, alemM, x, yukG + 2.2, z, 5); }
  // son cemaat yeri: revaklı ön sundurma + 5 küçük kubbe
  const revZ = zOn + 2.6;
  kutu(C, xG * 2, .25, 2.6, tas, 0, 0, zOn + 1.3);
  kutu(C, xG * 2 + .2, .6, 2.8, duvarM, 0, 4.6, zOn + 1.4);
  for (let i = 0; i <= 5; i++) { const x = -xG + i * xG * 2 / 5; silindir(C, .22, 4.4, mat(0xb8b0a0), x, .25, revZ - .2, 8); kutu(C, .55, .25, .55, duvarM, x, 4.35, revZ - .2); }
  for (let i = 0; i < 5; i++) { const x = -xG + (i + .5) * xG * 2 / 5; const k = new THREE.Mesh(new THREE.SphereGeometry(1.05, 10, 5, 0, PI * 2, 0, PI / 2), kursun); k.position.set(x, 5.2, zOn + 1.3); k.castShadow = true; C.add(k);
    const kemer = new THREE.Mesh(new THREE.TorusGeometry(1.05, .14, 4, 12, PI), duvarM); kemer.position.set(x, 3.6, revZ - .2); C.add(kemer); }
  // taçkapı
  duz(C, 2.2, 3.8, new THREE.MeshBasicMaterial({ color: new THREE.Color(0xffb460).multiplyScalar(1.3) }), 0, 1.9 + .25, zOn + .02);
  kutu(C, 2.8, 4.6, .3, duvarM, 0, .25, zOn + .05).scale.set(1, 1, 1);
  duz(C, 2.0, 3.6, new THREE.MeshBasicMaterial({ color: new THREE.Color(0xffc477).multiplyScalar(1.5) }), 0, 2.05, zOn + .21);
  nokta(0, 2.4, zOn + 1.6, 0xffb060, 10, 9); havuz(0, zOn + 3.2, 6, 0xffa850, .5);
  // kandiller (revakta asılı)
  const kandiller = [];
  for (let i = 0; i < 5; i++) { const x = -xG + (i + .5) * xG * 2 / 5; kutu(C, .02, .8, .02, koyu, x, 2.9, revZ - .6, { cs: false });
    const m = new THREE.MeshBasicMaterial({ color: 0xffffff }); kutu(C, .22, .3, .22, m, x, 2.6, revZ - .6, { cs: false }); kandiller.push([m, hash(i * 5.1)]); }
  nokta(-3.9, 2.5, revZ, 0xffb46a, 5, 7); nokta(3.9, 2.5, revZ, 0xffb46a, 5, 7);
  // ---------- minareler + şerefeler ----------
  const serefeM = [];
  function minare(x, z) {
    kutu(C, 1.4, 1.2, 1.4, duvarM, x, 0, z);
    silindir(C, .62, 15, mat(0xa59d8e), x, 1.2, z, 10);
    for (const y of [9.2, 13.2]) { silindir(C, .95, .3, duvarM, x, y, z, 12); silindir(C, .98, .4, mat(0x9b9384), x, y + .3, z, 12);
      const m = new THREE.MeshBasicMaterial({ color: 0xffffff }); const h = new THREE.Mesh(new THREE.TorusGeometry(.82, .05, 3, 16), m); h.rotation.x = PI / 2; h.position.set(x, y + .75, z); C.add(h); serefeM.push(m); }
    silindir(C, .5, 1.2, mat(0xa59d8e), x, 16.2, z, 10);
    const k = new THREE.Mesh(new THREE.ConeGeometry(.68, 4.2, 10), kursun); k.position.set(x, 19.5, z); k.castShadow = true; C.add(k);
    silindir(C, .05, .9, alemM, x, 21.6, z, 5);
  }
  const mx = xG + 1.2, mz = zOn - .6; minare(-mx, mz); minare(mx, mz);
  // mahya: iki minare arasında ışıktan yazı
  const mahyaM = [];
  if (cfg.mahya) {
    // 5x7 ampul harfleri (gerçek mahya gibi tek tek ışık)
    const F5 = { A:'01110100011000111111100011000110001', B:'11110100011000111110100011000111110', C:'01110100011000010000100001000101110', Ç:'01110100011000010000100010111000100',
      D:'11110100011000110001100011000111110', E:'11111100001000011110100001000011111', F:'11111100001000011110100001000010000', G:'01110100011000010111100011000101111',
      Ğ:'01110000000111010000101111000101111', H:'10001100011000111111100011000110001', I:'01110001000010000100001000010001110', İ:'00100000000111000100001000010001110',
      K:'10001100101010011000101001001010001', L:'10000100001000010000100001000011111', M:'10001110111010110001100011000110001', N:'10001110011010110011100011000110001',
      O:'01110100011000110001100011000101110', Ö:'01010000000111010001100011000101110', P:'11110100011000111110100001000010000', R:'11110100011000111110101001001010001',
      S:'01111100001000001110000010000111110', Ş:'01111100000111000001111100010000100', T:'11111001000010000100001000010000100', U:'10001100011000110001100011000101110',
      Ü:'01010000001000110001100011000101110', V:'10001100011000110001100010101000100', Y:'10001100010101000100001000010000100', Z:'11111000010001000100010001000011111', ' ':'0'.repeat(35) };
    const harf = [...cfg.mahya.toLocaleUpperCase('tr')], n = harf.length * 6 - 1, sx = Math.min(.34, (mx * 2 - 1.6) / n), x0 = -sx * n / 2, pts = [];
    harf.forEach((h, i) => { const b = F5[h] || F5[' ']; for (let y = 0; y < 7; y++) for (let x = 0; x < 5; x++) if (b[y * 5 + x] === '1') {
      const X = x0 + (i * 6 + x) * sx, u = (X + mx) / (2 * mx); pts.push(X, 13.7 - y * sx - .25 * 4 * u * (1 - u), mz); } });
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(pts, 3));
    const m = new THREE.PointsMaterial({ color: new THREE.Color(0xffe0a0).multiplyScalar(2.2), size: 2 * H / 360, sizeAttenuation: false }); D.add(new THREE.Points(geo, m)); mahyaM.push(m);
    for (const y of [14.1, 11.6]) { const tel = []; for (let i = 0; i <= 20; i++) { const u = i / 20; tel.push(new THREE.Vector3(-mx + u * 2 * mx, y - .25 * 4 * u * (1 - u), mz)); } D.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(tel), new THREE.LineBasicMaterial({ color: 0x111318 }))); }
  }
  // ---------- revak (sol avlu kenarı) ----------
  const rx = -9.5;
  kutu(D, 2.6, .25, 14, tas, rx, 0, -.5);
  kutu(D, 2.8, .5, 14.2, duvarM, rx, 3.6, -.5);
  duz(D, 14, 3.6, mat(0x8a8274), rx - 1.3, 1.8, -.5, 0, PI / 2);
  for (let i = 0; i < 6; i++) { const z = -7.5 + i * 2.8; silindir(D, .18, 3.35, mat(0xb8b0a0), rx + 1.1, .25, z, 8); }
  for (let i = 0; i < 5; i++) { const z = -6.1 + i * 2.8; const k = new THREE.Mesh(new THREE.SphereGeometry(1.1, 10, 5, 0, PI * 2, 0, PI / 2), kursun); k.position.set(rx, 4.1, z); k.castShadow = true; D.add(k);
    const kemer = new THREE.Mesh(new THREE.TorusGeometry(1.25, .12, 4, 12, PI), duvarM); kemer.position.set(rx + 1.1, 2.4, z); kemer.rotation.y = PI / 2; D.add(kemer); }
  // revakta okuyan kişi: minder, rahle, kitap, fener
  const FX = rx + .2, FZ = -.9;
  kutu(D, 1.0, .12, .9, mat(0x7a2f2a), FX, .25, FZ);
  const F = new THREE.Group(); F.position.set(FX - .05, .37, FZ); F.rotation.y = PI / 2; D.add(F);
  const cubbe = mat(0x2f4a3a), ten = mat(0xd8a882), takke = mat(0xeeeae0), sakal = mat(0xb8b4ac);
  kutu(F, .6, .16, .5, cubbe, 0, 0, .05);
  for (const x of [-.18, .18]) kutu(F, .2, .12, .45, cubbe, x, 0, .3);
  const G = new THREE.Group(); G.position.set(0, .12, -.05); F.add(G);
  kutu(G, .42, .52, .28, cubbe, 0, 0, 0);
  const bas = new THREE.Group(); bas.position.set(0, .52, .02); G.add(bas);
  kutu(bas, .19, .21, .19, ten, 0, .02, 0); kutu(bas, .2, .07, .2, takke, 0, .2, 0); kutu(bas, .17, .1, .07, sakal, 0, -.04, .08);
  for (const s of [-1, 1]) { kutu(G, .1, .3, .12, cubbe, s * .25, .15, .05); kutu(G, .1, .1, .25, cubbe, s * .2, .12, .2); }
  // rahle (X biçimli) + açık kitap
  const ahsap = mat(0x6a4126);
  const rah = new THREE.Group(); rah.position.set(FX + .55, .37, FZ); D.add(rah);
  kutu(rah, .06, .35, .5, ahsap, -.06, 0, 0, { rz: .35 }); kutu(rah, .06, .35, .5, ahsap, .06, 0, 0, { rz: -.35 });
  const kitap = duz(rah, .5, .32, parlak(D_.kitap, 1.15), 0, .38, 0, -PI / 2 + .55, PI / 2);
  const sayfa = new THREE.Mesh(new THREE.PlaneGeometry(.23, .3), new THREE.MeshBasicMaterial({ color: 0xece2c8, side: THREE.DoubleSide })); sayfa.visible = false; rah.add(sayfa);
  // yer feneri
  kutu(D, .2, .3, .2, new THREE.MeshBasicMaterial({ color: new THREE.Color(0xffc070).multiplyScalar(2.2) }), FX + .55, .25, FZ + .6, { cs: false });
  const fener = nokta(FX + .6, .9, FZ + .5, 0xffb060, 4, 5); havuz(FX + .7, FZ + .4, 3, 0xffa040, .55);
  // ---------- şadırvan ----------
  const SX = 1.2, SZ = 1.0;
  silindir(D, 2.0, .25, tas, SX, 0, SZ, 8); silindir(D, 1.55, .75, duvarM, SX, .25, SZ, 8);
  const suM = new THREE.MeshStandardMaterial({ color: 0x1d3a5a, roughness: .15, metalness: .4, emissive: 0x0a1830 }); silindir(D, 1.4, .02, suM, SX, .95, SZ, 8);
  for (let i = 0; i < 8; i++) { const a = i / 8 * PI * 2 + PI / 8; silindir(D, .1, 2.4, mat(0xb8b0a0), SX + Math.cos(a) * 1.75, .25, SZ + Math.sin(a) * 1.75, 6); }
  { const k = new THREE.Mesh(new THREE.ConeGeometry(2.6, 1.3, 8), kursun); k.position.set(SX, 3.3, SZ); k.rotation.y = PI / 8; k.castShadow = true; D.add(k); silindir(D, .05, .7, alemM, SX, 3.9, SZ, 5); }
  kutu(D, 3.9, .2, 3.9, duvarM, SX, 2.55, SZ, { ry: PI / 8 });
  // musluk suyu: ince parlak çizgiler, titrer
  const sular = [];
  for (let i = 0; i < 8; i++) { const a = i / 8 * PI * 2, m = new THREE.MeshBasicMaterial({ color: 0xa8c8ff, transparent: true, opacity: .6 });
    const s = kutu(D, .025, .5, .025, m, SX + Math.cos(a) * 1.58, .3, SZ + Math.sin(a) * 1.58, { cs: false }); sular.push([m, hash(i * 7.7)]); }
  const sI = nokta(SX + .5, 2.2, SZ + .6, 0xffc890, 3, 6); havuz(SX, SZ, 7, 0xffb060, .25);
  { const m = new THREE.MeshBasicMaterial({ color: 0xffffff }); kutu(D, .18, .26, .18, m, SX, 2.0, SZ, { cs: false }); kandiller.push([m, .37]); }
  // ---------- servi ve çınar ----------
  function servi(x, z, h = 6) { silindir(D, .12, .6, mat(0x2a2018), x, 0, z, 5); const c = new THREE.Mesh(new THREE.ConeGeometry(.75, h, 7), mat(0x14281c)); c.position.set(x, .4 + h / 2, z); c.castShadow = true; D.add(c); }
  servi(10, -6, 7); servi(11.2, -3, 6); servi(-14, -10, 8); servi(-13, 7, 6.5); servi(9.5, 9, 7);
  { const x = 9.5, z = -12; silindir(D, .45, 4, mat(0x4a3a2a), x, 0, z, 8); const r_ = rnd(3);
    for (let i = 0; i < 7; i++) { const b = new THREE.Mesh(new THREE.IcosahedronGeometry(1.6 + r_() * .8, 0), mat(0x1f3a26)); b.position.set(x + (r_() - .5) * 3.4, 4.6 + r_() * 2.2, z + (r_() - .5) * 3.4); b.castShadow = true; D.add(b); } }
  // avlu duvarı (alçak) + kapı fenerleri
  kutu(D, .5, 1.2, 28, duvarM, 12.5, 0, -2); kutu(D, 26, 1.2, .5, duvarM, -1, 0, 12);
  // uzak mahalle: küçük evler, birkaç sıcak pencere
  if (cfg.mahalle) { const r_ = rnd(21); for (let i = 0; i < 26; i++) { const x = -40 + i * 3.4 + r_() * 1.5, z = -34 - r_() * 10, h = 3 + r_() * 5, w = 2.4 + r_() * 1.4;
      kutu(D, w, h, 3, mat(new THREE.Color().setHSL(.07, .15, .16 + r_() * .08)), x, 0, z); kutu(D, w + .3, .8, 3.3, mat(0x3a2622), x, h, z, { rz: 0 });
      if (r_() < .55) kutu(D, .5, .7, .05, new THREE.MeshBasicMaterial({ color: new THREE.Color(r_() < .8 ? 0xffc27a : 0x9fc8ff).multiplyScalar(1.2) }), x + (r_() - .5) * w * .6, h * (.35 + r_() * .4), z + 1.53, { cs: false }); } }
  // ---------- kedi (şadırvan basamağında) ----------
  const K = new THREE.Group(); K.position.set(SX + 1.4, .25, SZ + 1.3); K.rotation.y = 2.2; D.add(K);
  const kediM = mat(0xc58a4a); kutu(K, .16, .18, .26, kediM, 0, 0, 0);
  const kbas = new THREE.Group(); kbas.position.set(0, .22, .1); K.add(kbas); kutu(kbas, .14, .12, .12, kediM, 0, 0, 0); kutu(kbas, .04, .05, .03, kediM, -.045, .12, 0); kutu(kbas, .04, .05, .03, kediM, .045, .12, 0);
  const kuyruk = new THREE.Group(); kuyruk.position.set(0, .03, -.13); K.add(kuyruk); kutu(kuyruk, .04, .04, .3, kediM, 0, 0, -.15);
  // ---------- yağmur/kar (isteğe bağlı) ----------
  const yagis = cfg.ortam === 'yagmur' || cfg.ortam === 'kar' ? cfg.ortam : null; let yMat = null;
  if (yagis) {
    yMat = new THREE.ShaderMaterial({ uniforms: { t: { value: 0 }, yog: { value: 1 }, olcek: { value: H / 360 } },
      vertexShader: `attribute vec4 aP; uniform float t, yog, olcek; varying float vG; void main(){ float Hh=24.; float hiz=${yagis === 'kar' ? '.6+.3*fract(aP.y*7.1)' : '9.+3.*fract(aP.y*7.1)'};
        float y=mod(Hh*fract(aP.y*3.7)-t*hiz, Hh); vec3 P=vec3(aP.x${yagis === 'kar' ? '+sin(t*.9+aP.y*40.)*.35' : '-aP.w*.05'}, y+aP.w*.55, aP.z); vG=step(fract(aP.y*13.7), yog*.85);
        gl_PointSize=${yagis === 'kar' ? '(fract(aP.y*5.3)>.8?2.:1.)' : '1.'}*olcek; gl_Position=projectionMatrix*modelViewMatrix*vec4(P,1.); }`,
      fragmentShader: `varying float vG; void main(){ if(vG<.5) discard; gl_FragColor=vec4(.75,.82,1.,${yagis === 'kar' ? '.8' : '.45'}); }`, transparent: true, depthWrite: false });
    const rr = rnd(31), kar_ = yagis === 'kar', n = kar_ ? 6000 : 5000, aP = [], v = kar_ ? 1 : 2;
    for (let i = 0; i < n; i++) { const x = -1 + (rr() * 2 - 1) * 24, y = rr(), z = -4 + (rr() * 2 - 1) * 24; for (let k = 0; k < v; k++) aP.push(x, y, z, k); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(n * v * 3), 3)); g.setAttribute('aP', new THREE.Float32BufferAttribute(aP, 4));
    const l = kar_ ? new THREE.Points(g, yMat) : new THREE.LineSegments(g, yMat); l.frustumCulled = false; sahne.add(l);
  }
  // güvercinler/kuşlar yok; uçuşan sıcak tozlar (kandil ışığında)
  const tozG = new THREE.BufferGeometry(), TN = 60, tozP = new Float32Array(TN * 3); tozG.setAttribute('position', new THREE.BufferAttribute(tozP, 3));
  const toz = new THREE.Points(tozG, new THREE.PointsMaterial({ color: new THREE.Color(0xffd08a).multiplyScalar(1.6), size: H / 360, sizeAttenuation: false, transparent: true, opacity: .8 })); toz.frustumCulled = false; D.add(toz);

  // ---------- meal altyazısı (kameraya bağlı katman, piksel yazı) ----------
  const ALT = cfg.hudAltyazi ? ((cfg.tilavet && cfg.tilavet.altyazi) || cfg.altyazi || []) : [];
  const hc = document.createElement('canvas'); hc.width = W; hc.height = H; const hg = hc.getContext('2d');
  const htx = new THREE.CanvasTexture(hc); htx.colorSpace = THREE.SRGBColorSpace; htx.magFilter = htx.minFilter = THREE.NearestFilter; htx.generateMipmaps = false;
  const hm = new THREE.MeshBasicMaterial({ map: htx, transparent: true, depthTest: false, depthWrite: false, toneMapped: false });
  const hp = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), hm); hp.position.z = -1; hp.renderOrder = 999; kam.add(hp);
  let hSon = -2;
  function satirlar(txt, maks) { const k = txt.split(' '), out = []; let s_ = ''; for (const w of k) { const d = s_ ? s_ + ' ' + w : w; if (hg.measureText(d).width > maks && s_) { out.push(s_); s_ = w; } else s_ = d; } if (s_) out.push(s_); return out; }
  function hud(i) {
    hg.clearRect(0, 0, W, H); if (i < 0) { htx.needsUpdate = true; return; }
    const [, , etiket, yazi] = ALT[i], ol = H / 360, alt = cfg.dikey ? H * .7 : H - 22 * ol;
    hg.font = `${Math.round(12 * ol)}px Georgia, serif`; const L = satirlar('“' + yazi + '”', W * .8); const lh = Math.round(15 * ol);
    const y0 = alt - (L.length - 1) * lh;
    { const gw = Math.min(W * .86, Math.max(...L.map(l => hg.measureText(l).width)) + 40 * ol), gy0 = y0 - 30 * ol, gy1 = alt + 8 * ol; // yumuşak koyu zemin
      for (let k = 0; k < 6; k++) { const e = k * 4 * ol; hg.fillStyle = 'rgba(4,6,14,.07)'; hg.fillRect(W / 2 - gw / 2 + e, gy0 + e, gw - 2 * e, gy1 - gy0 - 2 * e); } }
    hg.textAlign = 'center'; hg.textBaseline = 'alphabetic';
    hg.font = `bold ${Math.round(9 * ol)}px Georgia, serif`; hg.fillStyle = 'rgba(0,0,0,.85)'; hg.fillText(etiket.toUpperCase(), W / 2 + 1, y0 - 16 * ol + 1); hg.fillStyle = '#d8b46a'; hg.fillText(etiket.toUpperCase(), W / 2, y0 - 16 * ol);
    hg.font = `${Math.round(12 * ol)}px Georgia, serif`;
    L.forEach((l, j) => { hg.fillStyle = 'rgba(0,0,0,.9)'; hg.fillText(l, W / 2 + 1, y0 + j * lh + 1); hg.fillStyle = '#e9e0c8'; hg.fillText(l, W / 2, y0 + j * lh); });
    const d = hg.getImageData(0, 0, W, H), v = d.data; for (let k = 3; k < v.length; k += 4) v[k] = v[k] > 140 ? 255 : v[k] > 25 ? Math.min(v[k], 110) : 0; hg.putImageData(d, 0, 0);
    htx.needsUpdate = true;
  }

  function ciz(t) {
    son.uniforms.zaman.value = t;
    { let i = -1; if (!cfg.kapak) for (let k = 0; k < ALT.length; k++) { if (t >= ALT[k][0] - .2 && t < (ALT[k + 1] ? ALT[k + 1][0] - .2 : ALT[k][1] + 1.5)) { i = k; break; } }
      if (i !== hSon) { hud(i); hSon = i; }
      const a_ = i < 0 ? 0 : Math.min(1, (t - ALT[i][0] + .2) / .5); hm.opacity = a_; }
    kameraT(t);
    if (cfg.kapak && cfg.thumb && cfg.thumb.kamera) { const v = cfg.thumb.kamera; kamera(v[0], v[1], v[2], v[3], v[4], v[5]); }
    hp.scale.set(kam.right - kam.left, kam.top - kam.bottom, 1);
    for (const [m, h] of kandiller) m.color.setRGB(1, .72, .4).multiplyScalar(2.2 + .25 * Math.sin(t * (1.1 + h) + h * 30) + .1 * Math.sin(t * 5.3 + h * 9));
    for (const [L, g, h] of isiklar) L.intensity = g * (1 + .04 * Math.sin(t * (1.3 + h) + h * 20));
    for (const m of serefeM) m.color.setRGB(1, .85, .55).multiplyScalar(2.4);
    for (const m of mahyaM) m.color.setRGB(1, .88, .62).multiplyScalar(2.2 + .15 * Math.sin(t * .8));
    for (const m of hav) m.material.uniforms.t.value = t;
    for (const [m, h] of sular) m.opacity = .45 + .25 * Math.sin(t * 9 + h * 40);
    if (yMat) { yMat.uniforms.t.value = t; yMat.uniforms.yog.value = cfg.kapak ? (cfg.thumb?.yagmur ?? .7) : egri(cfg.yagmur, t, .8); }
    // okuyan kişi: hafif öne-arkaya sallanma (tilavet), nefes; sayfa çevirme
    const sal = Math.sin(t * 2 * PI / 3.2);
    G.rotation.x = .12 + .07 * sal; bas.rotation.x = .25 + .04 * sal; G.scale.y = 1 + .01 * Math.sin(t * 2 * PI / 4.8);
    const SP = cfg.sayfa || 47, u = (t % SP) / 1.6;
    sayfa.visible = u < 1 && t > 2; if (sayfa.visible) { sayfa.position.set(0, .39, 0); sayfa.rotation.set(-PI / 2 + .55, PI / 2, 0, 'YXZ'); sayfa.rotateY(-PI * u); sayfa.translateX(.115); }
    // kedi
    kuyruk.rotation.y = .4 * Math.sin(t * 1.1); kuyruk.rotation.x = .5; kbas.rotation.y = .5 * sm(.5, .9, Math.sin(t * .19)) - .25;
    // toz zerrecikleri: fener ve revak çevresinde yavaş süzülür
    for (let i = 0; i < TN; i++) { const h = hash(i * 1.7), c = (t * (.02 + .03 * h) + h) % 1, bx = i % 2 ? FX + .8 : SX, bz = i % 2 ? FZ : SZ;
      tozP[i * 3] = bx + Math.sin(t * .3 + i) * 1.2 * h + (hash(i * 3.3) - .5) * 2; tozP[i * 3 + 1] = .4 + c * 3; tozP[i * 3 + 2] = bz + Math.cos(t * .25 + i * 2) * 1.2 * h + (hash(i * 5.1) - .5) * 2; }
    tozG.attributes.position.needsUpdate = true;
    komp.render();
  }
  return { canvas: r.domElement, ciz };
}
