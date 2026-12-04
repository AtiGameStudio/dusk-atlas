// Yağmurlu gece sokak köşesi: piksel izometrik maket.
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

// ---------- dokular ----------
const T = {
  tugla: doku(32, 32, (g, w, h) => { const r = rnd(3); g.fillStyle = '#2a1a18'; g.fillRect(0, 0, w, h);
    for (let y = 0; y < h; y += 4) { const off = (y / 4) % 2 ? 4 : 0; for (let x = -8; x < w; x += 8) { const v = .75 + r() * .4; g.fillStyle = `rgb(${118 * v | 0},${58 * v | 0},${46 * v | 0})`; g.fillRect(x + off, y, 7, 3); } } }),
  panel: doku(16, 16, (g, w, h) => { g.fillStyle = '#25392f'; g.fillRect(0, 0, w, h); g.fillStyle = '#1b2a23'; for (let x = 0; x < w; x += 4) g.fillRect(x, 0, 1, h); g.fillStyle = '#2f4a3c'; g.fillRect(0, 0, w, 1); }),
  asfalt: doku(64, 64, (g, w, h) => { const r = rnd(7); g.fillStyle = '#1a1e25'; g.fillRect(0, 0, w, h); for (let i = 0; i < 500; i++) { const v = 18 + r() * 22 | 0; g.fillStyle = `rgb(${v},${v + 3},${v + 9})`; g.fillRect(r() * w | 0, r() * h | 0, 1, 1); } }),
  kaldirim: doku(16, 16, (g, w, h) => { const r = rnd(11); g.fillStyle = '#4b5059'; g.fillRect(0, 0, w, h); for (let i = 0; i < 40; i++) { const v = 62 + r() * 18 | 0; g.fillStyle = `rgb(${v},${v + 2},${v + 8})`; g.fillRect(r() * w | 0, r() * h | 0, 1, 1); } g.fillStyle = '#30343b'; g.fillRect(0, 0, w, 1); g.fillRect(0, 0, 1, h); }),
  toprak: doku(32, 16, (g, w, h) => { const r = rnd(5); g.fillStyle = '#2b201b'; g.fillRect(0, 0, w, h); g.fillStyle = '#1e2229'; g.fillRect(0, 0, w, 2); g.fillStyle = '#3a2c24';
    for (let i = 0; i < 40; i++) g.fillRect(r() * w | 0, 3 + r() * (h - 3) | 0, 2, 1); g.fillStyle = '#17110e'; g.fillRect(0, h - 4, w, 4); }),
  vitrin: doku(64, 40, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#ffd59a'); gr.addColorStop(1, '#c9773c'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    g.fillStyle = '#6b3d22'; for (const y of [10, 18, 26]) g.fillRect(4, y, 26, 2);
    const r = rnd(21), renk = ['#e9e3c8', '#7fb07a', '#c55b48', '#e2b04a', '#5b6fa8'];
    for (const y of [10, 18, 26]) for (let x = 5; x < 29; x += 2 + (r() * 2 | 0)) { g.fillStyle = renk[r() * 5 | 0]; g.fillRect(x, y - 3, 1, 3); }
    g.fillStyle = '#fff6d8'; for (const x of [38, 50, 60]) { g.fillRect(x - 2, 3, 4, 2); g.fillStyle = '#3a2416'; g.fillRect(x, 0, 1, 3); g.fillStyle = '#fff6d8'; }
    g.fillStyle = '#4a2a19'; g.fillRect(34, 28, 30, 12); g.fillStyle = '#5e3822'; g.fillRect(34, 28, 30, 2);
    g.fillStyle = '#3b2419'; g.fillRect(46, 17, 6, 11); g.fillRect(47, 12, 4, 5);
    g.fillStyle = '#2a1a12'; g.fillRect(0, 0, w, 1); g.fillRect(31, 0, 2, h); }),
  kapi: doku(12, 32, (g, w, h) => { g.fillStyle = '#d78b4a'; g.fillRect(0, 0, w, h); g.fillStyle = '#ffd08a'; g.fillRect(2, 2, w - 4, 18); g.fillStyle = '#3a2416'; g.fillRect(0, 21, w, h - 21); g.fillRect(w - 3, 14, 1, 3); }),
  isikliPencere: doku(16, 20, (g, w, h) => { const gr = g.createRadialGradient(8, 10, 1, 8, 10, 12); gr.addColorStop(0, '#ffe0a8'); gr.addColorStop(1, '#d9873f'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    g.fillStyle = '#a8442f'; g.fillRect(0, 0, 3, h); g.fillRect(w - 3, 0, 3, h); g.fillStyle = '#3c2a1d'; g.fillRect(7, 0, 2, h); g.fillRect(0, 9, w, 1);
    g.fillStyle = '#2f4a26'; g.fillRect(4, 15, 3, 5); g.fillRect(3, 13, 2, 2); g.fillRect(6, 12, 2, 3); }),
  karanlikPencere: doku(16, 20, (g, w, h) => { g.fillStyle = '#0c1424'; g.fillRect(0, 0, w, h); g.fillStyle = '#1a2a46'; for (let i = 0; i < 6; i++) g.fillRect(9 + i, i * 2, 2, 2); g.fillStyle = '#05080f'; g.fillRect(7, 0, 2, h); g.fillRect(0, 9, w, 1); }),
  tente: doku(16, 4, (g, w, h) => { for (let x = 0; x < w; x++) { g.fillStyle = (x >> 1) % 2 ? '#d8c7a2' : '#8c2c2c'; g.fillRect(x, 0, 1, h); } }),
  neon: doku(14, 36, (g, w, h) => { g.fillStyle = '#120a14'; g.fillRect(0, 0, w, h); g.strokeStyle = '#ff4fa3'; g.lineWidth = 1; g.strokeRect(1.5, 1.5, w - 3, h - 3);
    g.fillStyle = '#7ff3ff'; g.font = 'bold 8px monospace'; g.textAlign = 'center'; ['C', 'A', 'F', 'E'].forEach((c, i) => g.fillText(c, w / 2, 10 + i * 7.5)); }),
  otomat: doku(16, 36, (g, w, h) => { g.fillStyle = '#dff6ff'; g.fillRect(0, 0, w, h); g.fillStyle = '#5ad1f0'; g.fillRect(0, 0, w, 5); const r = rnd(4), renk = ['#e04848', '#f0c040', '#40a060', '#3060d0', '#f08030'];
    for (let y = 7; y < 24; y += 4) for (let x = 2; x < 14; x += 2) { g.fillStyle = renk[r() * 5 | 0]; g.fillRect(x, y, 1, 3); }
    g.fillStyle = '#1b2330'; g.fillRect(2, 27, 12, 5); g.fillStyle = '#9fe8ff'; g.fillRect(13, 10, 2, 3); }),
  su: doku(32, 32, (g, w, h) => { const gr = g.createRadialGradient(16, 16, 2, 16, 16, 16); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(.7, 'rgba(255,255,255,.8)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); }),
  buhar: doku(16, 16, (g, w, h) => { const gr = g.createRadialGradient(8, 8, 0, 8, 8, 8); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); }),
};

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

// yansıma şeridi: ıslak zeminde ışığın kameraya doğru uzayan titrek yansıması
function yansimaMat(renk, kazanc) {
  return new THREE.ShaderMaterial({
    uniforms: { t: { value: 0 }, c: { value: new THREE.Color(renk) }, g: { value: kazanc } },
    vertexShader: 'varying vec2 vUv; void main(){ vUv=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
    fragmentShader: `uniform float t,g; uniform vec3 c; varying vec2 vUv;
    float h(float x){ return fract(sin(x*91.7)*43758.5453); }
    void main(){ float x=(vUv.x-.5)*2., y=vUv.y; float b=floor(y*22.);
      float w=(h(b+floor(t*5.))-.5)*.5*y;
      float a=(1.-smoothstep(.25,1.,abs(x+w)))*pow(1.-y,1.5)*(.45+.55*h(b*3.1+floor(t*7.)));
      gl_FragColor=vec4(c*a*g,1.); }`,
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
  });
}

export async function kur(cfg) {
  if (cfg.dikey) { W = 360; H = 640; } // Shorts: 360x640 → 3x = 1080x1920
  const r = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true });
  r.setPixelRatio(1); r.setSize(W, H, false); r.localClippingEnabled = true;
  r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFShadowMap;
  r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.7;
  const sahne = new THREE.Scene(); sahne.background = new THREE.Color(0x0a0f1c);
  const kam = new THREE.OrthographicCamera(-1, 1, 1, -1, .1, 400);
  let kamYon = KAM.az * PI / 180;
  function kamera(az, el, hx, hy, hz, z) {
    const a = az * PI / 180, e = el * PI / 180, d = 150; kamYon = a;
    kam.position.set(hx + Math.sin(a) * Math.cos(e) * d, hy + Math.sin(e) * d, hz + Math.cos(a) * Math.cos(e) * d); kam.lookAt(hx, hy, hz);
    const asp = W / H; kam.top = z; kam.bottom = -z; kam.left = -z * asp; kam.right = z * asp; kam.updateProjectionMatrix();
  }
  // kamera anahtar kareleri: [t, az, el, hx, hy, hz, zoom] — yumuşak geçiş, son kare = ilk kare (döngü)
  const KK = cfg.kamera || [[0, 42, 30, -1, 2.2, -1, 8.5]];
  function kameraT(t) {
    const T_ = cfg.sure; t = ((t % T_) + T_) % T_; let i = 0; while (i < KK.length - 1 && t > KK[i + 1][0]) i++;
    const a = KK[i], b = KK[Math.min(i + 1, KK.length - 1)], u = b[0] > a[0] ? (t - a[0]) / (b[0] - a[0]) : 0, k = u * u * (3 - 2 * u);
    const v = a.map((x, j) => x + (b[j] - x) * k); kamera(v[1], v[2], v[3], v[4], v[5], v[6]);
  }
  kameraT(0);
  const komp = new EffectComposer(r, new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType }));
  komp.addPass(new RenderPass(sahne, kam));
  komp.addPass(new UnrealBloomPass(new THREE.Vector2(W, H), .75, .45, .62));
  komp.addPass(new OutputPass());
  const son = new ShaderPass(PIKSEL); son.uniforms.boyut.value = new THREE.Vector2(W, H); komp.addPass(son);

  // ---------- ışık ----------
  sahne.add(new THREE.HemisphereLight(0x6078b8, 0x22242f, 2.8));
  const ay = new THREE.DirectionalLight(0x8fa5dd, 1.0); ay.position.set(-4, 10, 7); sahne.add(ay);
  const lamba = new THREE.SpotLight(0xffb468, 45, 0, .95, .65, 2); lamba.position.set(2.35, 3.95, .9); lamba.target.position.set(2.5, 0, 1.2);
  lamba.castShadow = true; lamba.shadow.mapSize.set(512, 512); lamba.shadow.bias = -.002; sahne.add(lamba, lamba.target);
  const dukkan = new THREE.PointLight(0xffa860, 9, 9, 2); dukkan.position.set(-3, 1.4, -.7); sahne.add(dukkan);
  const otomatI = new THREE.PointLight(0x7fe8ff, 3.5, 6, 2); otomatI.position.set(1.0, 1.2, -3.0); sahne.add(otomatI);
  const neonI = new THREE.PointLight(0xff4fa3, 3, 6, 2); neonI.position.set(.8, 4.3, -1.6); sahne.add(neonI);
  const ust = new THREE.PointLight(0xffb070, 1.5, 4, 2); ust.position.set(-3, 4.6, -.9); sahne.add(ust);

  // ---------- maket tabanı ----------
  const D = new THREE.Group(); sahne.add(D);
  // şehir zemini: ekranın her yerine uzanır (maket değil)
  duz(D, 90, 90, mat(0xffffff, { map: tekrar(T.asfalt, 22, 22), r: .3, m: .15 }), 0, .001, 0, -PI / 2);
  const kaldM = [mat(0x55585f), mat(0x55585f), mat(0xffffff, { map: T.kaldirim, r: .35, m: .1 }), mat(0x111111), mat(0x55585f), mat(0x55585f)];
  function kaldirim(x0, x1, z0, z1) {
    const m = kaldM.slice(); m[2] = mat(0xffffff, { map: tekrar(T.kaldirim, (x1 - x0) * 2, (z1 - z0) * 2), r: .35, m: .1 });
    const k = new THREE.Mesh(new THREE.BoxGeometry(x1 - x0, SW, z1 - z0), m); k.position.set((x0 + x1) / 2, SW / 2, (z0 + z1) / 2); k.receiveShadow = true; D.add(k);
  }
  kaldirim(-45, 2, -45, .5); kaldirim(6.5, 45, -45, .5); kaldirim(-45, 2, 6.5, 45); kaldirim(6.5, 45, 6.5, 45);
  // yol çizgileri ve yaya geçitleri
  const beyaz = mat(0xb9bcc0, { r: .4 });
  for (let x = -44; x < 1.5; x += 1.6) kutu(D, .8, .01, .1, beyaz, x, .002, 3.5, { cs: false });
  for (let x = 7.5; x < 44; x += 1.6) kutu(D, .8, .01, .1, beyaz, x, .002, 3.5, { cs: false });
  for (let z = -44; z < 0; z += 1.6) kutu(D, .1, .01, .8, beyaz, 4.25, .002, z, { cs: false });
  for (let z = 7.5; z < 44; z += 1.6) kutu(D, .1, .01, .8, beyaz, 4.25, .002, z, { cs: false });
  for (let x = 2.6; x < 6.2; x += .75) kutu(D, .38, .01, 1.0, beyaz, x, .002, -.4, { cs: false });
  for (let z = 1.0; z < 6.0; z += .75) kutu(D, 1.0, .01, .38, beyaz, 2.9, .002, z, { cs: false });

  // ---------- komşu binalar ve arka şehir ----------
  // cephe dokusu: duvar + pencere ızgarası; yanan pencereler emissiveMap ile parlar
  const binalar = [[-6, 0, -6, -1.5]], binaMat = [];
  function bina(x0, x1, z0, z1, h, duvar, seed, o = {}) {
    binalar.push([x0, x1, z0, z1]);
    const r_ = rnd(seed), kat = 2.8, pw = 1.6;
    const cephe = (gen) => {
      const nx = Math.max(1, Math.round(gen / pw)), ny = Math.max(1, Math.floor((h - (o.dukkan ? 3.2 : 0)) / kat)), px = 8, py = 14;
      const dw = nx * px, dh = Math.round(h / kat * py), harita = document.createElement('canvas'), isik = document.createElement('canvas');
      harita.width = isik.width = dw; harita.height = isik.height = dh; const g = harita.getContext('2d'), gi = isik.getContext('2d');
      g.fillStyle = duvar; g.fillRect(0, 0, dw, dh); gi.fillStyle = '#000'; gi.fillRect(0, 0, dw, dh);
      for (let i = 0; i < 60; i++) { g.fillStyle = 'rgba(0,0,0,.12)'; g.fillRect(r_() * dw | 0, r_() * dh | 0, 2, 1); }
      for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) {
        const x = i * px + 2, y = j * py + 3, yan = r_() < (o.isik ?? .3);
        g.fillStyle = '#0c1322'; g.fillRect(x, y, 4, 7); g.fillStyle = '#2a2f38'; g.fillRect(x - 1, y + 7, 6, 1);
        if (yan) { const c = ['#ffcf8a', '#ffb870', '#ffe2b0', '#9fd0ff'][r_() * 4 | 0]; g.fillStyle = c; gi.fillStyle = c; g.fillRect(x, y, 4, 7); gi.fillRect(x, y, 4, 7);
          if (r_() < .5) { g.fillStyle = gi.fillStyle = '#6b3b2a'; g.fillRect(x, y, 1, 7); gi.fillRect(x, y, 1, 7); } }
      }
      if (o.dukkan) { const y = dh - Math.round(3.2 / kat * py); g.fillStyle = '#20252d'; g.fillRect(0, y, dw, dh - y);
        for (let i = 0; i < nx; i++) { g.fillStyle = '#3a4048'; for (let k = 0; k < 10; k += 2) g.fillRect(i * px + 1, y + 4 + k, 6, 1); } }
      const tx = (c) => { const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.magFilter = t.minFilter = THREE.NearestFilter; t.generateMipmaps = false; return t; };
      return new THREE.MeshStandardMaterial({ map: tx(harita), emissiveMap: tx(isik), emissive: 0xffffff, emissiveIntensity: .75, roughness: .9, flatShading: true });
    };
    const ust_ = mat(0x2a2d33), yan_ = mat(new THREE.Color(duvar).multiplyScalar(.6));
    const m = new THREE.Mesh(new THREE.BoxGeometry(x1 - x0, h, z1 - z0), [cephe(z1 - z0), yan_, ust_, ust_, cephe(x1 - x0), yan_]);
    m.position.set((x0 + x1) / 2, SW + h / 2, (z0 + z1) / 2); m.castShadow = m.receiveShadow = true; D.add(m);
    kutu(D, x1 - x0 + .1, .35, z1 - z0 + .1, mat(0x3a3d44), (x0 + x1) / 2, SW + h, (z0 + z1) / 2);
    if (r_() < .6) kutu(D, .9, .6, .7, mat(0x7c8088), x0 + (x1 - x0) * r_(), SW + h + .35, z0 + (z1 - z0) * (.3 + .4 * r_()));
    binaMat.push([m.material[0], m.material[4], hash(seed * 1.37)]);
    return m;
  }
  bina(-13, -6.15, -7.5, -1.5, 8.6, '#41605e', 101, { dukkan: true, isik: .35 });
  bina(-21, -13.15, -6.5, -1.5, 6.2, '#6b5a48', 102, { dukkan: true, isik: .25 });
  bina(-30, -21.15, -7, -1.5, 11, '#4a4f63', 103, { isik: .3 });
  bina(-6, 0, -13.5, -6.15, 9.4, '#5a4a5e', 104, { isik: .35 });
  bina(-6, 0, -20, -13.65, 6.8, '#47585e', 105, { dukkan: true, isik: .3 });
  bina(-6, 0, -30, -20.15, 12, '#3f4659', 106, { isik: .3 });
  bina(-14, -6.15, -14, -7.65, 13, '#373c4c', 107, { isik: .3 }); bina(-24, -14.15, -16, -7.15, 16, '#30364a', 108, { isik: .25 });
  bina(-14, -6.15, -24, -14.15, 18, '#2d3345', 109, { isik: .22 }); bina(-34, -24.15, -26, -7.15, 21, '#2a3042', 110, { isik: .2 });
  // sokağın karşısı (sağ): arka/yan yüzleri görünür
  bina(8.5, 15, -9, -3, 7.5, '#5b4f45', 111, { isik: .3 }); bina(8.5, 16, -18, -9.15, 10, '#46505f', 112, { isik: .3 });
  bina(-20, -12, 8.5, 15, 3.6, '#5d4b3f', 113, { isik: .4 });
  // rögar
  silindir(D, .35, .02, mat(0x0f1115, { r: .3, m: .5 }), 4.6, 0, 3.4, 10);

  // ---------- bina ----------
  const B = new THREE.Group(); D.add(B);
  const govde = mat(0x2a1d1a);
  kutu(B, 6, 5.8, 4.5, govde, -3, SW, -3.75);
  const y0 = SW, y1 = SW + 3.2, yC = SW + 5.8;
  // cepheler: alt kat panel, üst kat tuğla (z yüzü x:-6..0 ; x yüzü z:-6..-1.5)
  duz(B, 6, 3.2, mat(0xffffff, { map: tekrar(T.panel, 12, 6) }), -3, y0 + 1.6, -1.499);
  duz(B, 4.5, 3.2, mat(0xffffff, { map: tekrar(T.panel, 9, 6) }), .001, y0 + 1.6, -3.75, 0, PI / 2);
  duz(B, 6, 2.6, mat(0xffffff, { map: tekrar(T.tugla, 4.6, 2) }), -3, y1 + 1.3, -1.499);
  duz(B, 4.5, 2.6, mat(0xffffff, { map: tekrar(T.tugla, 3.5, 2) }), .001, y1 + 1.3, -3.75, 0, PI / 2);
  const koyu = mat(0x1a1514), kenar = mat(0x3b3532);
  kutu(B, 6.1, .18, .12, kenar, -3, y1 - .05, -1.45); kutu(B, .12, .18, 4.6, kenar, .05, y1 - .05, -3.75);
  // çatı: korkuluk, su deposu, klima, anten
  kutu(B, 6, .45, .15, kenar, -3, yC, -1.575); kutu(B, .15, .45, 4.5, kenar, -.075, yC, -3.75);
  kutu(B, 6, .45, .15, kenar, -3, yC, -5.925); kutu(B, .15, .45, 4.5, kenar, -5.925, yC, -3.75);
  for (const [x, z] of [[-4.9, -4.9], [-4.1, -4.9], [-4.9, -4.1], [-4.1, -4.1]]) kutu(B, .08, .5, .08, koyu, x, yC, z);
  silindir(B, .6, 1, mat(0x6b7480, { r: .6 }), -4.5, yC + .5, -4.5, 10);
  kutu(B, 1, .6, .7, mat(0x8b8f96), -1.5, yC, -3.6); kutu(B, .8, .02, .5, koyu, -1.5, yC + .6, -3.6);
  kutu(B, .05, 1.8, .05, koyu, -.9, yC, -5.2); kutu(B, .6, .04, .04, koyu, -.9, yC + 1.5, -5.2); kutu(B, .4, .04, .04, koyu, -.9, yC + 1.2, -5.2);
  // yağmur borusu
  silindir(B, .06, yC + .3 - SW, mat(0x3d4148, { r: .5, m: .4 }), .1, SW, -1.6, 6);

  // pencere: yüz 'z' (u=x) ya da 'x' (u=z)
  const yer = (yuz, u, y, d) => yuz === 'z' ? [u, y, -1.5 + d] : [d, y, u];
  const ustCamlar = [];
  function pencere(yuz, u, y, w, h, isik) {
    const ry = yuz === 'z' ? 0 : PI / 2, [x, yy, z] = yer(yuz, u, y + h / 2, .02);
    const pm = duz(B, w, h, isik ? parlak(T.isikliPencere, 1.5) : mat(0xffffff, { map: T.karanlikPencere, r: .15, m: .3 }), x, yy, z, 0, ry); if (isik && yuz === 'z') ustCamlar.push(pm.material);
    const [sx, sy, sz] = yer(yuz, u, y - .08, .06);
    kutu(B, yuz === 'z' ? w + .2 : .16, .08, yuz === 'z' ? .16 : w + .2, kenar, sx, sy, sz);
    const [lx, ly, lz] = yer(yuz, u, y + h, .03);
    kutu(B, yuz === 'z' ? w + .1 : .08, .1, yuz === 'z' ? .08 : w + .1, kenar, lx, ly, lz);
  }
  pencere('z', -5, y1 + .65, 1, 1.3, false); pencere('z', -3, y1 + .65, 1, 1.3, true); pencere('z', -1, y1 + .65, 1, 1.3, false);
  pencere('x', -5, y1 + .65, 1, 1.3, true); pencere('x', -3, y1 + .65, 1, 1.3, false);
  // klima dış ünitesi
  kutu(B, .4, .45, .7, mat(0x9a9ea5), .2, y1 + .1, -4.2);
  // vitrin + kapı
  duz(B, 3.2, 2.0, parlak(T.vitrin, 1.35), -3, y0 + .55 + 1, -1.48);
  kutu(B, 3.4, .14, .14, koyu, -3, y0 + .45, -1.43); kutu(B, 3.4, .1, .1, koyu, -3, y0 + 2.55, -1.43);
  kutu(B, .1, 2.2, .1, koyu, -4.65, y0 + .45, -1.43); kutu(B, .1, 2.2, .1, koyu, -1.35, y0 + .45, -1.43); kutu(B, .06, 2.0, .06, koyu, -3, y0 + .55, -1.44);
  duz(B, .8, 2.1, parlak(T.kapi, 1.1), -.65, y0 + 1.05, -1.48);
  kutu(B, 1.0, .1, .1, koyu, -.65, y0 + 2.1, -1.43);
  // tabela
  const tabelaT = doku(48, 8, (g, w, h) => { g.fillStyle = '#20140e'; g.fillRect(0, 0, w, h); g.fillStyle = '#e8c27a'; g.font = 'bold 7px monospace'; g.textAlign = 'center'; g.fillText('NIGHT OWL', w / 2, 7); });
  kutu(B, 3.6, .45, .08, [koyu, koyu, koyu, koyu, parlak(tabelaT, .9), koyu], -3, y0 + 2.62, -1.44, { cs: false });
  // tente
  const tenteM = mat(0xffffff, { map: tekrar(T.tente, 3, 1), side: THREE.DoubleSide });
  const tente = kutu(B, 4.8, .05, 1.3, tenteM, -2.5, y0 + 2.95, -.88, { rx: .3 });
  kutu(B, 4.8, .22, .04, tenteM, -2.5, y0 + 2.58, -.25);
  // neon tabela (köşeden dışarı)
  const neonM = parlak(T.neon, 1.6);
  kutu(B, .7, 1.8, .12, [koyu, koyu, koyu, koyu, neonM, koyu], .45, y1 + .3, -1.9);
  kutu(B, .25, .05, .05, koyu, .12, y1 + 1.9, -1.9); kutu(B, .25, .05, .05, koyu, .12, y1 + .5, -1.9);
  // otomatlar
  const otomatM = parlak(T.otomat, .75);
  kutu(B, .6, 1.8, .8, [otomatM, koyu, mat(0xb03030), koyu, mat(0xc8c8c8), koyu], .3, SW, -3.5);
  kutu(B, .6, 1.8, .8, [otomatM, koyu, mat(0x2c4f9a), koyu, mat(0x2c4f9a), koyu], .3, SW, -2.65);
  // yan kapı (karanlık)
  duz(B, .9, 2, mat(0x151a22, { r: .3, m: .2 }), .002, SW + 1, -5.1, 0, PI / 2);

  // ---------- sokak eşyaları ----------
  const metal = mat(0x2b2f36, { r: .4, m: .6 });
  silindir(D, .07, 4.0, metal, 1.7, SW, .25, 6);
  kutu(D, .95, .07, .07, metal, 2.02, 4.08, .57, { ry: -PI / 4 });
  kutu(D, .42, .12, .28, metal, 2.35, 3.98, .9, { ry: -PI / 4 });
  const ampul = new THREE.Mesh(new THREE.PlaneGeometry(.3, .18), parlak(null, 4)); ampul.material.color.set(0xffd38a).multiplyScalar(4);
  ampul.rotation.set(PI / 2, 0, -PI / 4); ampul.position.set(2.35, 3.975, .9); D.add(ampul);
  // bank
  const ahsap = mat(0x6e4a32);
  kutu(D, 1.5, .06, .42, ahsap, -2.6, SW + .42, -.95); kutu(D, 1.5, .35, .05, ahsap, -2.6, SW + .55, -1.17, { rx: -.12 });
  for (const x of [-3.25, -1.95]) { kutu(D, .06, .42, .06, metal, x, SW, -.8); kutu(D, .06, .9, .06, metal, x, SW, -1.12); }
  // saksılar, çöp kutusu
  for (const x of [-5.25, -1.2]) { kutu(D, .38, .38, .38, mat(0x7a4b34), x, SW, -1.25); const b = new THREE.Mesh(new THREE.IcosahedronGeometry(.32, 0), mat(0x2f5a35)); b.position.set(x, SW + .62, -1.25); b.castShadow = true; D.add(b); }
  silindir(D, .24, .7, mat(0x3a4a3d, { r: .5, m: .3 }), 1.55, SW, -.95, 8);

  // su birikintileri
  const gol = mat(0x0b1220, { r: .05, m: .5, tr: true, dw: false });
  gol.alphaMap = T.su; gol.polygonOffset = true; gol.polygonOffsetFactor = -1;
  for (const [x, z, sx, sz, y] of [[3.3, 2.0, 2.2, 1.3, .004], [-3.6, 4.4, 2.6, 1.2, .004], [4.6, -2.8, 1.2, 2.0, .004], [.9, -.3, 1.1, .7, SW + .004]]) duz(D, sx, sz, gol, x, y, z, -PI / 2);

  // ---------- figür (bankta, eline kupa) ----------
  const F = new THREE.Group(); F.position.set(-2.35, SW + .45, -.95); D.add(F);
  const mont = mat(0xc99a2e), pant = mat(0x2d3448), ten = mat(0xe0b08a), bere = mat(0xb83a3a), ayak = mat(0x1b1b1f);
  kutu(F, .36, .15, .45, pant, 0, 0, .12);
  for (const x of [-.09, .09]) { kutu(F, .13, .45, .13, pant, x, -.45, .32); kutu(F, .14, .07, .2, ayak, x, -.45, .37); }
  const govdeG = new THREE.Group(); govdeG.position.set(0, .1, -.02); F.add(govdeG);
  kutu(govdeG, .38, .5, .24, mont, 0, 0, 0);
  const bas = new THREE.Group(); bas.position.set(0, .5, 0); govdeG.add(bas);
  kutu(bas, .24, .24, .24, ten, 0, .02, .01); kutu(bas, .26, .1, .26, bere, 0, .2, 0); kutu(bas, .25, .14, .06, mat(0x2a1c16), 0, .06, -.11);
  const kol = new THREE.Group(); kol.position.set(0, .42, 0); govdeG.add(kol);
  for (const s of [-1, 1]) { kutu(kol, .1, .34, .12, mont, s * .24, -.34, 0); kutu(kol, .1, .1, .3, mont, s * .15, -.36, .15); }
  kutu(kol, .08, .11, .08, mat(0xf2ece0), 0, -.33, .28);
  const buharlar = [];
  for (let i = 0; i < 4; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: T.buhar, transparent: true, depthWrite: false, opacity: .2 })); s.scale.setScalar(.08); kol.add(s); buharlar.push(s); }

  // ---------- ıslak zemin yansımaları ----------
  const yansimalar = [];
  function yansima(x, y, z, w, L, renk, g, par = D) {
    const geo = new THREE.PlaneGeometry(w, L); geo.translate(0, L / 2, 0); geo.rotateX(-PI / 2);
    const m = new THREE.Mesh(geo, yansimaMat(renk, g)); m.position.set(x, y, z); m.rotation.y = PI + kamYon; m.renderOrder = 2; par.add(m); yansimalar.push(m); return m;
  }
  // ---------- arabalar (ekran dışından gelip ekran dışına gider) ----------
  function araba(renk) {
    const A = new THREE.Group(); D.add(A); A.visible = false;
    const kaporta = mat(renk, { r: .3, m: .4 }), cam = mat(0x0b121c, { r: .1, m: .5 }), lastik = mat(0x111111);
    kutu(A, 3.4, .55, 1.5, kaporta, 0, .25, 0); kutu(A, 1.9, .5, 1.36, cam, .15, .8, 0); kutu(A, 1.7, .06, 1.3, kaporta, .15, 1.3, 0);
    for (const [x, z] of [[-1.1, .7], [1.1, .7], [-1.1, -.7], [1.1, -.7]]) { const w = new THREE.Mesh(new THREE.CylinderGeometry(.3, .3, .2, 8), lastik); w.rotation.x = PI / 2; w.position.set(x, .3, z); A.add(w); }
    const far = new THREE.MeshBasicMaterial({ color: new THREE.Color(0xfff2c8).multiplyScalar(4) }), stop = new THREE.MeshBasicMaterial({ color: new THREE.Color(0xff3030).multiplyScalar(2.5) });
    for (const z of [-.5, .5]) { kutu(A, .04, .12, .25, far, -1.71, .55, z, { cs: false }); kutu(A, .04, .1, .25, stop, 1.71, .55, z, { cs: false }); }
    const farI = new THREE.SpotLight(0xfff0d0, 30, 14, .5, .6, 2); farI.position.set(-1.8, .6, 0); farI.target.position.set(-6, 0, 0); A.add(farI, farI.target);
    return A;
  }
  const arabalar = [araba(0x2f6b6e), araba(0x8a3a32), araba(0xb8b2a2)];

  // ---------- sokak lambaları, ağaçlar, durak ----------
  function direk(x, z, dx, dz) {
    silindir(D, .07, 4.0, metal, x, SW, z, 6);
    const hx = x + dx * .9, hz = z + dz * .9;
    kutu(D, .95, .07, .07, metal, (x + hx) / 2, 4.05, (z + hz) / 2, { ry: Math.atan2(-dz, dx) });
    kutu(D, .38, .12, .38, metal, hx, 3.95, hz);
    const a = new THREE.Mesh(new THREE.PlaneGeometry(.28, .28), new THREE.MeshBasicMaterial({ color: new THREE.Color(0xffd38a).multiplyScalar(4) })); a.rotation.x = PI / 2; a.position.set(hx, 3.94, hz); D.add(a);
    const L = new THREE.SpotLight(0xffb468, 32, 0, .95, .7, 2); L.position.set(hx, 3.9, hz); L.target.position.set(hx, 0, hz); sahne.add(L, L.target);
    yansima(hx, (hx < 2 && hz < .5) || (hx > 6.5 || hz > 6.5) ? SW + .006 : .006, hz, 1.1, 3, 0xffb468, .45);
  }
  function agac(x, z, s = 1) {
    silindir(D, .1 * s, 1.6 * s, mat(0x3a2a20), x, SW, z, 6);
    for (const [ox, oy, oz, r] of [[0, 2.1, 0, .9], [.4, 1.8, .2, .6], [-.35, 2.5, -.1, .6]]) { const b = new THREE.Mesh(new THREE.IcosahedronGeometry(r * s, 0), mat(0x24452e)); b.position.set(x + ox * s, SW + oy * s, z + oz * s); b.castShadow = b.receiveShadow = true; D.add(b); }
    silindir(D, .45 * s, .05, mat(0x2a2018), x, SW, z, 8);
  }
  // durak (karşı kaldırım): çatı, arka cam, ışıklı reklam panosu
  {
    const x0 = -6.5, z0 = 8.8;
    kutu(D, 2.6, .08, 1.2, mat(0x3a3f47), x0, SW + 2.3, z0); kutu(D, .06, 2.3, .06, metal, x0 - 1.25, SW, z0 + .5); kutu(D, .06, 2.3, .06, metal, x0 + 1.25, SW, z0 + .5);
    kutu(D, 2.5, 1.8, .04, mat(0x6f8aa8, { tr: true, op: .25, r: .1 }), x0, SW + .4, z0 + .55);
    const pano = doku(16, 24, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#2b5c8a'); gr.addColorStop(1, '#e88a5c'); g.fillStyle = gr; g.fillRect(0, 0, w, h); g.fillStyle = '#fff3d8'; g.beginPath(); g.arc(8, 10, 4, 0, 7); g.fill(); g.fillStyle = '#1a2233'; g.fillRect(0, 17, w, 7); });
    kutu(D, .12, 1.8, 1.0, [parlak(pano, 1.4), koyu, koyu, koyu, koyu, koyu], x0 + 1.3, SW + .3, z0);
    kutu(D, 1.6, .06, .35, ahsap, x0, SW + .45, z0 + .3);
    yansima(x0 + 1.4, SW + .006, z0, .8, 2.0, 0xe8a070, .4);
    const dI = new THREE.PointLight(0xffc89a, 3, 5, 2); dI.position.set(x0 + 1.6, SW + 1.3, z0); sahne.add(dI);
  }
  direk(-9, .25, 0, 1); direk(-17, .25, 0, 1); direk(7.0, -7, -1, 0); direk(-12, 6.8, 0, -1); direk(7.2, 7.2, -.7, -.7);
  agac(-3.2, 9.0); agac(-10, 9.1, 1.1); agac(-15, 9.0, .9); agac(7.4, -2.2); agac(7.4, -12, 1.1); agac(9.5, 9, 1.2); agac(13, 8, 1);

  // ---------- yayalar (şemsiyeli) ----------
  function yaya(mont_, sem) {
    const g = new THREE.Group(); D.add(g); g.visible = false;
    const bacak = [];
    for (const s of [-1, 1]) { const p = new THREE.Group(); p.position.set(s * .09, .78, 0); g.add(p); kutu(p, .12, .78, .14, mat(0x23262e), 0, -.78, 0); kutu(p, .13, .07, .2, ayak, 0, -.78, .03); bacak.push(p); }
    kutu(g, .36, .55, .24, mat(mont_), 0, .76, 0); kutu(g, .22, .22, .22, ten, 0, 1.33, 0); kutu(g, .23, .08, .23, mat(0x2a1c16), 0, 1.5, 0);
    kutu(g, .03, .9, .03, metal, .12, 1.05, .1);
    const k = new THREE.Mesh(new THREE.ConeGeometry(.75, .35, 8), mat(sem, { r: .5 })); k.position.set(.12, 2.05, .1); k.castShadow = true; g.add(k);
    return { g, bacak };
  }
  const yayalar = [yaya(0x3a6ea5, 0x2b2f3a), yaya(0x8a4a6a, 0xc0504d), yaya(0x6b6b40, 0xd9c24a)];

  // ---------- kedi (otomatların yanında) ----------
  const K = new THREE.Group(); K.position.set(1.15, SW, -1.25); K.rotation.y = .6; D.add(K);
  const kediM = mat(0x2b2b30);
  kutu(K, .16, .2, .26, kediM, 0, 0, 0); const kbas = new THREE.Group(); kbas.position.set(0, .24, .08); K.add(kbas);
  kutu(kbas, .14, .12, .12, kediM, 0, 0, 0); kutu(kbas, .04, .05, .03, kediM, -.045, .12, 0); kutu(kbas, .04, .05, .03, kediM, .045, .12, 0);
  kutu(kbas, .02, .02, .01, new THREE.MeshBasicMaterial({ color: 0xb8ff7a }), -.03, .06, .061, { cs: false }); kutu(kbas, .02, .02, .01, new THREE.MeshBasicMaterial({ color: 0xb8ff7a }), .03, .06, .061, { cs: false });
  const kuyruk = new THREE.Group(); kuyruk.position.set(0, .03, -.13); K.add(kuyruk); kutu(kuyruk, .04, .04, .3, kediM, 0, 0, -.15);

  // ---------- pencerede hayat: TV ışığı, geçen gölge ----------
  const tvM = new THREE.MeshBasicMaterial({ color: 0x6a8cff }); duz(B, .9, 1.2, tvM, .025, y1 + 1.3, -3, 0, PI / 2);
  const golgeKisi = duz(B, .32, .85, new THREE.MeshBasicMaterial({ color: 0x3a2418 }), -3, y1 + 1.1, -1.475);

  yansima(-3, SW + .006, -1.4, 3.0, 2.0, 0xffa050, .55); yansima(-.65, SW + .006, -1.4, .7, 1.6, 0xff9a50, .4);
  yansima(2.35, .006, .9, 1.2, 3.2, 0xffb468, .6); yansima(.45, SW + .006, -1.8, .6, 2.6, 0xff4fa3, .55);
  yansima(.65, SW + .006, -3.05, 1.4, 2.2, 0x7fe8ff, .45); yansima(-3, SW + .006, -1.0, 1.0, 1.5, 0xffb070, .15);
  for (const A of arabalar) { yansima(-1.75, .006, 0, 1.4, 2.4, 0xfff0d0, .7, A); yansima(1.75, .006, 0, 1.2, 1.4, 0xff3030, .5, A); }

  // ---------- yağmur ----------
  const binada = (x, z) => x > -6 && x < 0 && z > -6 && z < -1.5;
  const tentede = (x, z) => x > -4.9 && x < -.1 && z > -1.5 && z < -.26;
  const kaldirimda = (x, z) => !((x > 2 && x < 6.5) || (z > .5 && z < 6.5));
  const icinde = (x, z) => binalar.some(([a, b, c, d]) => x > a && x < b && z > c && z < d);
  const ust_ = (x, z) => tentede(x, z) ? SW + 2.78 : kaldirimda(x, z) ? SW : 0;
  const yagmurMat = new THREE.ShaderMaterial({
    uniforms: { t: { value: 0 }, yog: { value: 1 }, lamba: { value: new THREE.Vector3(2.35, 3.9, .9) } },
    vertexShader: `attribute vec3 aP; attribute float aE; uniform float t, yog; uniform vec3 lamba; varying float vI; varying float vA; varying float vG;
      void main(){ float tepe=16., H=tepe-aP.z; float y=aP.z+mod(H*aP.y*7.13-t*9., H)+aE*.32;
        vec3 P=vec3(aP.x+(y-aP.z)*.12, y, position.z);
        vI=exp(-dot(P-lamba,P-lamba)/5.); vA=aE; vG=step(fract(aP.y*13.7), yog*.85);
        gl_Position=projectionMatrix*modelViewMatrix*vec4(P,1.); }`,
    fragmentShader: `varying float vI; varying float vA; varying float vG; void main(){ if(vG<.5) discard; vec3 c=mix(vec3(.5,.6,.85),vec3(1.,.78,.45)*1.6,vI); gl_FragColor=vec4(c,(.13+.4*vI)*(.3+.7*vA)); }`,
    transparent: true, depthWrite: false,
  });
  function yagmur(n, alan, seed, ic) {
    const rr = rnd(seed), pos = [], aP = [], aE = [];
    for (let i = 0; i < n; i++) {
      const x = -2 + (rr() * 2 - 1) * alan, z = -2 + (rr() * 2 - 1) * alan;
      const zemin = ust_(x, z), f = rr();
      for (const e of [0, 1]) { pos.push(0, 0, z); aP.push(x, f, zemin); aE.push(e); }
    }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    g.setAttribute('aP', new THREE.Float32BufferAttribute(aP, 3)); g.setAttribute('aE', new THREE.Float32BufferAttribute(aE, 1));
    const l = new THREE.LineSegments(g, yagmurMat); l.frustumCulled = false; sahne.add(l);
  }
  yagmur(4200, 17, 31);

  // halkalar (zemine düşen damlalar)
  const halkaMat = new THREE.ShaderMaterial({
    uniforms: { t: { value: 0 }, yog: { value: 1 } },
    vertexShader: `attribute float aF; uniform float t; varying vec2 vUv; varying float vC;
      float h(float x){ return fract(sin(x*78.23)*43758.5453); }
      void main(){ vUv=uv; float k=t*1.25+aF; vC=fract(k); float n=floor(k);
        vec3 p=position+vec3((h(n+aF*31.)-.5)*.9,0.,(h(n*1.7+aF*57.)-.5)*.9);
        gl_Position=projectionMatrix*modelViewMatrix*instanceMatrix*vec4(p,1.); }`,
    fragmentShader: `uniform float yog; varying vec2 vUv; varying float vC; void main(){ float d=length(vUv-.5); float r=.08+vC*.4;
      float a=(1.-smoothstep(0.,.05,abs(d-r)))*(1.-vC)*.13*yog; gl_FragColor=vec4(vec3(.6,.7,.9)*a,1.); }`,
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
  });
  {
    const rr = rnd(41), N = 900, geo = new THREE.PlaneGeometry(.36, .36).rotateX(-PI / 2), im = new THREE.InstancedMesh(geo, halkaMat, N), aF = new Float32Array(N), m4 = new THREE.Matrix4();
    for (let i = 0; i < N; i++) {
      let x, z, y; do { x = -2 + (rr() * 2 - 1) * 15; z = -2 + (rr() * 2 - 1) * 15; } while (icinde(x + .5, z + .5) || icinde(x - .5, z - .5) || icinde(x + .5, z - .5) || icinde(x - .5, z + .5) || (x < -.3 && x > -5.2 && z < -.1 && z > -1.6));
      y = kaldirimda(x, z) ? SW + .008 : .008; m4.makeTranslation(x, y, z); im.setMatrixAt(i, m4); aF[i] = rr() * 10;
    }
    geo.setAttribute('aF', new THREE.InstancedBufferAttribute(aF, 1)); im.frustumCulled = false; im.renderOrder = 3; D.add(im);
  }

  // tente damlası
  const damla = kutu(D, .035, .1, .035, new THREE.MeshBasicMaterial({ color: 0xbfd4ff }), 0, -5, 0, { cs: false });
  const sicrama = new THREE.Mesh(new THREE.PlaneGeometry(.5, .5).rotateX(-PI / 2), new THREE.ShaderMaterial({
    uniforms: { c: { value: 0 } }, vertexShader: 'varying vec2 vUv; void main(){ vUv=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
    fragmentShader: `uniform float c; varying vec2 vUv; void main(){ float d=length(vUv-.5), r=.06+c*.42; float a=(1.-smoothstep(0.,.05,abs(d-r)))*(1.-c)*.8; gl_FragColor=vec4(vec3(.7,.8,1.)*a,1.); }`,
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending })); sicrama.visible = false; D.add(sicrama);

  // rögar buharı
  const rogarBuhar = [];
  for (let i = 0; i < 9; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: T.buhar, transparent: true, depthWrite: false, color: 0xaab4c8 })); D.add(s); rogarBuhar.push(s); }

  // ---------- kare ----------
  const DUSUS = Math.sqrt((2.78 - .0) / 4.9);
  function ciz(t) {
    yagmurMat.uniforms.t.value = t; halkaMat.uniforms.t.value = t; son.uniforms.zaman.value = t;
    // zamanla değişim: yağmur yoğunluğu, komşu pencerelerin sönmesi, üst kat ışığı
    const yog = cfg.kapak ? (cfg.thumb.yagmur ?? .8) : egri(cfg.yagmur, t, 1); yagmurMat.uniforms.yog.value = yog; halkaMat.uniforms.yog.value = yog;
    const P = cfg.pencere || [0, 1e9];
    for (const [a, b, h] of binaMat) { const k = P[0] + h * (P[1] - P[0]), v = .75 * (1 - .8 * sm(k, k + 8, t)); a.emissiveIntensity = v; b.emissiveIntensity = v; }
    if (cfg.ustSon) { const v = 1 - sm(cfg.ustSon, cfg.ustSon + 6, t); ust.intensity = 1.5 * v; for (const m of ustCamlar) m.color.setScalar(1.5 * (.25 + .75 * v)); }
    for (const m of yansimalar) m.material.uniforms.t.value = t;
    // neon: yumuşak nabız
    const nb = 1 + .05 * Math.sin(t * 1.7) + .03 * Math.sin(t * 4.3); neonM.color.setScalar(1.6 * nb); neonI.intensity = 3 * nb;
    kameraT(t);
    if (cfg.kapak && cfg.thumb && cfg.thumb.kamera) { const v = cfg.thumb.kamera; kamera(v[0], v[1], v[2], v[3], v[4], v[5]); }
    for (const m of yansimalar) if (m.parent === D) m.rotation.y = PI + kamYon;
    // arabalar: [başlangıç, şerit(1: sağdan sola, -1: soldan sağa), renk sırası]
    let ax = 99;
    arabalar.forEach(A => A.visible = false);
    for (const [s0, ser, ri] of cfg.araba) { const u = t - s0; if (u < 0 || u > 18) continue; const A = arabalar[ri % arabalar.length], x = ser > 0 ? 26 - u * 3 : -26 + u * 3;
      A.visible = true; A.position.set(x, 0, ser > 0 ? 2.0 : 5.0); A.rotation.y = ser > 0 ? 0 : PI; if (ser > 0) ax = x;
      for (const c of A.children) if (c.isMesh && c.material.uniforms) c.rotation.y = PI + kamYon - A.rotation.y; }
    if (cfg.kapak) { arabalar.forEach(A => A.visible = false); ax = 99; }
    const yakin = ax < 90 ? 1 : 0;
    // yayalar: [başlangıç, z, yön, hız, sıra]
    yayalar.forEach(y => y.g.visible = false);
    for (const [s0, z, yon, hz, ri] of cfg.yaya) { const u = t - s0, x = -24 * yon + u * hz * yon; if (u < 0 || Math.abs(x) > 25) continue;
      const Y = yayalar[ri % yayalar.length]; Y.g.visible = true; Y.g.position.set(x, SW + Math.abs(Math.sin(u * hz * 3.2)) * .03, z); Y.g.rotation.y = yon > 0 ? PI / 2 : -PI / 2;
      const ad = Math.sin(u * hz * 3.2) * .45; Y.bacak[0].rotation.x = ad; Y.bacak[1].rotation.x = -ad; }
    if (cfg.kapak) yayalar.forEach(y => y.g.visible = false);
    // kedi: kuyruk sallar, ara sıra başını çevirir
    kuyruk.rotation.y = .5 * Math.sin(t * 1.3) + .2 * Math.sin(t * 3.1); kuyruk.rotation.x = .5;
    kbas.rotation.y = .6 * sm(.6, .9, Math.sin(t * .23)) - .3; kbas.rotation.x = .1 * Math.sin(t * .5);
    // TV ışığı ve pencerede geçen gölge
    const tv = .55 + .3 * hash(Math.floor(t * 3)) + .15 * Math.sin(t * 9); tvM.color.setRGB(.05 * tv, .09 * tv, .26 * tv);
    golgeKisi.position.x = -3 + .32 * Math.sin(t * .35); golgeKisi.visible = Math.sin(t * .11 + 1) > .2;
    // figür: nefes, bakış, kupadan yudum
    const nefes = Math.sin(t * 2 * PI / 4.6);
    govdeG.scale.y = 1 + .015 * nefes; govdeG.rotation.x = .1 + .015 * nefes;
    let bak = .25 * Math.sin(t * .11) + .12 * Math.sin(t * .37 + 1);
    if (yakin) { const hedef = Math.max(-.9, Math.min(.9, (ax - F.position.x) * -.12)); bak += (hedef - bak) * sm(5.5, 3, Math.abs(ax - F.position.x)); }
    bas.rotation.y = bak; bas.rotation.x = .08 * Math.sin(t * .21);
    let kalk = 0; for (const y_ of [].concat(cfg.yudum)) kalk = Math.max(kalk, sm(y_, y_ + 1.4, t) * (1 - sm(y_ + 3.2, y_ + 4.6, t)));
    kol.rotation.x = -.9 * kalk; bas.rotation.x -= .25 * kalk;
    buharlar.forEach((s, i) => { const c = (t * .35 + i / 4) % 1; s.position.set(Math.sin(c * 6 + i) * .03, -.24 + c * .35, .28); s.scale.setScalar(.06 + c * .1); s.material.opacity = .25 * (1 - c) * (1 - kalk); });
    // tente damlası
    damla.position.y = -5; sicrama.visible = false;
    cfg.damla.forEach((td, i) => {
      const u = t - td, x = -4.4 + hash(i + 1) * 3.6, z = -.24;
      if (u >= 0 && u < DUSUS) { damla.position.set(x, SW + 2.72 - 4.9 * u * u, z); }
      else if (u >= DUSUS && u < DUSUS + .7) { sicrama.visible = true; sicrama.position.set(x, SW + .01, z); sicrama.material.uniforms.c.value = (u - DUSUS) / .7; }
    });
    // rögar buharı
    rogarBuhar.forEach((s, i) => { const c = (t / 7 + i / rogarBuhar.length) % 1;
      s.position.set(4.6 + c * .9 + Math.sin(c * 5 + i) * .15, .1 + c * 2.4, 3.4 + c * .3); s.scale.setScalar(.4 + c * 1.3); s.material.opacity = .08 * Math.sin(c * PI); });
    komp.render();
  }
  return { canvas: r.domElement, ciz };
}
