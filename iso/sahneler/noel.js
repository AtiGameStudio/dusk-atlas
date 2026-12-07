// Karlı Noel gecesi sokak köşesi: piksel izometrik maket (sokak.js'ten türedi).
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
  // karlı yol: ezilmiş kar, yer yer koyu çamur/asfalt
  asfalt: doku(64, 64, (g, w, h) => { const r = rnd(7); g.fillStyle = '#5c667a'; g.fillRect(0, 0, w, h); for (let i = 0; i < 700; i++) { const v = 80 + r() * 34 | 0; g.fillStyle = `rgb(${v},${v + 5},${v + 14})`; g.fillRect(r() * w | 0, r() * h | 0, 1 + (r() * 2 | 0), 1); }
    for (let i = 0; i < 90; i++) { const v = 45 + r() * 20 | 0; g.fillStyle = `rgb(${v},${v + 3},${v + 9})`; g.fillRect(r() * w | 0, r() * h | 0, 1 + (r() * 3 | 0), 1); } }),
  kaldirim: doku(16, 16, (g, w, h) => { const r = rnd(11); g.fillStyle = '#8e9ab0'; g.fillRect(0, 0, w, h); for (let i = 0; i < 50; i++) { const v = 130 + r() * 40 | 0; g.fillStyle = `rgb(${v},${v + 4},${v + 10})`; g.fillRect(r() * w | 0, r() * h | 0, 1, 1); } }),
  iz: doku(64, 8, (g, w, h) => { const r = rnd(13); g.clearRect(0, 0, w, h); for (let x = 0; x < w; x++) for (const y of [1, 6]) { if (r() < .85) { g.fillStyle = 'rgba(30,34,44,.7)'; g.fillRect(x, y, 1, 1); } } }),
  toprak: doku(32, 16, (g, w, h) => { const r = rnd(5); g.fillStyle = '#2b201b'; g.fillRect(0, 0, w, h); g.fillStyle = '#1e2229'; g.fillRect(0, 0, w, 2); g.fillStyle = '#3a2c24';
    for (let i = 0; i < 40; i++) g.fillRect(r() * w | 0, 3 + r() * (h - 3) | 0, 2, 1); g.fillStyle = '#17110e'; g.fillRect(0, h - 4, w, 4); }),
  vitrin: doku(64, 40, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); gr.addColorStop(0, '#ffd59a'); gr.addColorStop(1, '#c9773c'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    g.fillStyle = '#6b3d22'; for (const y of [10, 18, 26]) g.fillRect(4, y, 26, 2);
    const r = rnd(21), renk = ['#e9e3c8', '#7fb07a', '#c55b48', '#e2b04a', '#5b6fa8'];
    for (const y of [10, 18, 26]) for (let x = 5; x < 29; x += 2 + (r() * 2 | 0)) { g.fillStyle = renk[r() * 5 | 0]; g.fillRect(x, y - 3, 1, 3); }
    g.fillStyle = '#fff6d8'; for (const x of [38, 50, 60]) { g.fillRect(x - 2, 3, 4, 2); g.fillStyle = '#3a2416'; g.fillRect(x, 0, 1, 3); g.fillStyle = '#fff6d8'; }
    g.fillStyle = '#4a2a19'; g.fillRect(34, 28, 30, 12); g.fillStyle = '#5e3822'; g.fillRect(34, 28, 30, 2);
    g.fillStyle = '#3b2419'; g.fillRect(46, 17, 6, 11); g.fillRect(47, 12, 4, 5);
    // vitrinde küçük süslü ağaç
    g.fillStyle = '#1f4a2a'; for (let i = 0; i < 12; i++) g.fillRect(59 - (i >> 1), 14 + i, 1 + (i >> 1) * 2, 1);
    g.fillStyle = '#ffe27a'; g.fillRect(59, 12, 1, 2); for (const [x, y, c] of [[58, 18, '#e04848'], [61, 21, '#f0c040'], [56, 23, '#5ad1f0'], [60, 24, '#e04848']]) { g.fillStyle = c; g.fillRect(x, y, 1, 1); }
    g.fillStyle = '#2a1a12'; g.fillRect(0, 0, w, 1); g.fillRect(31, 0, 2, h);
    // camın alt köşelerinde kar birikintisi
    g.fillStyle = '#e8eef8'; for (let x = 0; x < w; x++) { const k = 2 + Math.round(1.5 * Math.sin(x * .4) + (x < 8 ? 8 - x : 0) / 2 + (x > w - 8 ? x - w + 8 : 0) / 2); g.fillRect(x, h - k, 1, k); } }),
  kapi: doku(12, 32, (g, w, h) => { g.fillStyle = '#d78b4a'; g.fillRect(0, 0, w, h); g.fillStyle = '#ffd08a'; g.fillRect(2, 2, w - 4, 18); g.fillStyle = '#3a2416'; g.fillRect(0, 21, w, h - 21); g.fillRect(w - 3, 14, 1, 3); }),
  isikliPencere: doku(16, 20, (g, w, h) => { const gr = g.createRadialGradient(8, 10, 1, 8, 10, 12); gr.addColorStop(0, '#ffe0a8'); gr.addColorStop(1, '#d9873f'); g.fillStyle = gr; g.fillRect(0, 0, w, h);
    g.fillStyle = '#a8442f'; g.fillRect(0, 0, 3, h); g.fillRect(w - 3, 0, 3, h); g.fillStyle = '#3c2a1d'; g.fillRect(7, 0, 2, h); g.fillRect(0, 9, w, 1);
    g.fillStyle = '#2f4a26'; g.fillRect(4, 15, 3, 5); g.fillRect(3, 13, 2, 2); g.fillRect(6, 12, 2, 3); }),
  karanlikPencere: doku(16, 20, (g, w, h) => { g.fillStyle = '#0c1424'; g.fillRect(0, 0, w, h); g.fillStyle = '#1a2a46'; for (let i = 0; i < 6; i++) g.fillRect(9 + i, i * 2, 2, 2); g.fillStyle = '#05080f'; g.fillRect(7, 0, 2, h); g.fillRect(0, 9, w, 1); }),
  tente: doku(16, 4, (g, w, h) => { for (let x = 0; x < w; x++) { g.fillStyle = (x >> 1) % 2 ? '#d8c7a2' : '#8c2c2c'; g.fillRect(x, 0, 1, h); } }),
  neon: doku(14, 36, (g, w, h) => { g.fillStyle = '#120a14'; g.fillRect(0, 0, w, h); g.strokeStyle = '#ff4646'; g.lineWidth = 1; g.strokeRect(1.5, 1.5, w - 3, h - 3);
    g.fillStyle = '#a8ffb8'; g.font = 'bold 8px monospace'; g.textAlign = 'center'; ['C', 'A', 'F', 'E'].forEach((c, i) => g.fillText(c, w / 2, 10 + i * 7.5)); }),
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

// karda ışık havuzu: yumuşak yuvarlak parıltı + ara ara yanıp sönen kar kristalleri
function yansimaMat(renk, kazanc) {
  return new THREE.ShaderMaterial({
    uniforms: { t: { value: 0 }, c: { value: new THREE.Color(renk) }, g: { value: kazanc } },
    vertexShader: 'varying vec2 vUv; void main(){ vUv=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
    fragmentShader: `uniform float t,g; uniform vec3 c; varying vec2 vUv;
    float h(vec2 p){ return fract(sin(dot(p,vec2(91.7,47.3)))*43758.5453); }
    void main(){ float d=length(vUv-.5)*2.; float a=pow(max(0.,1.-d),1.8);
      vec2 cel=floor(vUv*48.); float k=h(cel); float pr=step(.985,k)*(.5+.5*sin(t*(1.+k*3.)+k*40.));
      gl_FragColor=vec4(c*(a*.55+pr*a*2.5)*g,1.); }`,
    transparent: true, depthWrite: false, blending: THREE.AdditiveBlending,
  });
}

export async function kur(cfg) {
  if (cfg.dikey) { W = 360; H = 640; } // Shorts: 360x640 → 3x = 1080x1920
  const r = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true });
  r.setPixelRatio(1); r.setSize(W, H, false); r.localClippingEnabled = true;
  r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFShadowMap;
  r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.45;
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
  const lamba = new THREE.SpotLight(0xffb468, 26, 0, .95, .65, 2); lamba.position.set(2.35, 3.95, .9); lamba.target.position.set(2.5, 0, 1.2);
  lamba.castShadow = true; lamba.shadow.mapSize.set(512, 512); lamba.shadow.bias = -.002; sahne.add(lamba, lamba.target);
  const dukkan = new THREE.PointLight(0xffa860, 9, 9, 2); dukkan.position.set(-3, 1.4, -.7); sahne.add(dukkan);
  const otomatI = new THREE.PointLight(0x7fe8ff, 2.2, 6, 2); otomatI.position.set(1.0, 1.2, -3.0); sahne.add(otomatI);
  const neonI = new THREE.PointLight(0xff5040, 3, 6, 2); neonI.position.set(.8, 4.3, -1.6); sahne.add(neonI);
  const ust = new THREE.PointLight(0xffb070, 1.5, 4, 2); ust.position.set(-3, 4.6, -.9); sahne.add(ust);

  // ---------- maket tabanı ----------
  const D = new THREE.Group(); sahne.add(D);
  const camYesil = mat(0x1d3b2a), camKar = mat(0xb4bfd2, { r: .95 });
  function cam_(x, y, z, s) { // karlı çam: üst üste koniler, uçları karlı
    for (const [h, r, oy] of [[1.1, .95, .3], [.95, .75, 1.0], [.8, .52, 1.65]]) {
      const c = new THREE.Mesh(new THREE.ConeGeometry(r * s, h * s, 7), camYesil); c.position.set(x, y + (oy + h / 2) * s, z); c.castShadow = c.receiveShadow = true; D.add(c);
      const k = new THREE.Mesh(new THREE.ConeGeometry(r * s * .62, h * s * .4, 7), camKar); k.position.set(x, y + (oy + h * .8) * s, z); D.add(k); }
  }
  // şehir zemini: ekranın her yerine uzanır (maket değil)
  duz(D, 90, 90, mat(0xffffff, { map: tekrar(T.asfalt, 22, 22), r: .9 }), 0, .001, 0, -PI / 2);
  const KAR = mat(0xa8b4ca, { r: .95 });
  // tekerlek izleri
  for (const z of [2.0, 5.0]) duz(D, 90, .9, mat(0xffffff, { map: tekrar(T.iz, 30, 1), tr: true, dw: false }), 0, .003, z, -PI / 2);
  for (const x of [3.3, 5.3]) duz(D, .9, 90, mat(0xffffff, { map: tekrar(T.iz, 30, 1), tr: true, dw: false }), x, .003, 0, -PI / 2, PI / 2);
  const kaldM = [KAR, KAR, KAR, mat(0x111111), KAR, KAR];
  function kaldirim(x0, x1, z0, z1) {
    const m = kaldM.slice(); m[2] = mat(0xffffff, { map: tekrar(T.kaldirim, (x1 - x0) * 2, (z1 - z0) * 2), r: .95 });
    const k = new THREE.Mesh(new THREE.BoxGeometry(x1 - x0, SW, z1 - z0), m); k.position.set((x0 + x1) / 2, SW / 2, (z0 + z1) / 2); k.receiveShadow = true; D.add(k);
  }
  kaldirim(-45, 2, -45, .5); kaldirim(6.5, 45, -45, .5); kaldirim(-45, 2, 6.5, 45); kaldirim(6.5, 45, 6.5, 45);
  // yol çizgileri ve yaya geçitleri
  const beyaz = mat(0x9aa3b2, { r: .9 });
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
    kutu(D, x1 - x0 + .05, .18, z1 - z0 + .05, KAR, (x0 + x1) / 2, SW + h + .35, (z0 + z1) / 2);
    if (r_() < .6) { const cx = x0 + (x1 - x0) * r_(), cz = z0 + (z1 - z0) * (.3 + .4 * r_()); kutu(D, .9, .6, .7, mat(0x7c8088), cx, SW + h + .45, cz); kutu(D, .92, .1, .72, KAR, cx, SW + h + 1.05, cz); }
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
  kutu(B, 5.7, .14, 4.2, KAR, -3, yC, -3.75); silindir(B, .62, .1, KAR, -4.5, yC + 1.5, -4.5, 10); kutu(B, 1.02, .1, .72, KAR, -1.5, yC + .6, -3.6);
  for (const [x, z, w, d] of [[-3, -1.575, 6, .15], [-.075, -3.75, .15, 4.5], [-3, -5.925, 6, .15], [-5.925, -3.75, .15, 4.5]]) kutu(B, w + .02, .07, d + .02, KAR, x, yC + .45, z);
  kutu(B, .55, 1.3, .55, mat(0x5a3a30), -2.6, yC, -5.1); kutu(B, .65, .12, .65, mat(0x3a2a24), -2.6, yC + 1.3, -5.1); kutu(B, .6, .08, .6, KAR, -2.6, yC + 1.42, -5.1);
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
    kutu(B, yuz === 'z' ? w + .16 : .14, .05, yuz === 'z' ? .14 : w + .16, KAR, sx, sy + .08, sz);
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
  kutu(B, 4.7, .07, 1.2, KAR, -2.5, y0 + 3.0, -.9, { rx: .3 });
  kutu(B, 4.8, .22, .04, tenteM, -2.5, y0 + 2.58, -.25);
  // neon tabela (köşeden dışarı)
  const neonM = parlak(T.neon, 1.6);
  kutu(B, .7, 1.8, .12, [koyu, koyu, koyu, koyu, neonM, koyu], .45, y1 + .3, -1.9);
  kutu(B, .25, .05, .05, koyu, .12, y1 + 1.9, -1.9); kutu(B, .25, .05, .05, koyu, .12, y1 + .5, -1.9);
  // otomatlar
  const otomatM = parlak(T.otomat, .75);
  kutu(B, .6, 1.8, .8, [otomatM, koyu, mat(0xb03030), koyu, mat(0xc8c8c8), koyu], .3, SW, -3.5);
  kutu(B, .6, 1.8, .8, [otomatM, koyu, mat(0x2c4f9a), koyu, mat(0x2c4f9a), koyu], .3, SW, -2.65);
  kutu(B, .6, .07, 1.65, KAR, .3, SW + 1.8, -3.07);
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
  kutu(D, .38, .38, .38, mat(0x7a4b34), -1.2, SW, -1.25); cam_(-1.2, SW + .38, -1.25, .45);
  // kardan adam
  { const KA = new THREE.Group(); KA.position.set(-5.0, SW, -.55); KA.rotation.y = .5; D.add(KA);
    for (const [y, r] of [[.28, .3], [.72, .22], [1.05, .15]]) { const b = new THREE.Mesh(new THREE.IcosahedronGeometry(r, 1), KAR); b.position.y = y; b.castShadow = b.receiveShadow = true; KA.add(b); }
    kutu(KA, .03, .03, .14, mat(0xe07020), 0, 1.04, .19, { cs: false }); for (const x of [-.05, .05]) kutu(KA, .03, .03, .02, mat(0x111111), x, 1.09, .14, { cs: false });
    kutu(KA, .26, .07, .26, mat(0xb83a3a), 0, .86, 0); kutu(KA, .07, .22, .03, mat(0xb83a3a), .08, .66, .16, { rz: .2 });
    kutu(KA, .2, .03, .2, mat(0x1a1a1f), 0, 1.17, 0); kutu(KA, .13, .14, .13, mat(0x1a1a1f), 0, 1.2, 0);
    kutu(KA, .02, .4, .02, mat(0x4a3020), -.28, .55, 0, { rz: .9 }); kutu(KA, .02, .4, .02, mat(0x4a3020), .28, .55, 0, { rz: -.9 }); }
  silindir(D, .24, .7, mat(0x3a4a3d, { r: .5, m: .3 }), 1.55, SW, -.95, 8);

  // su birikintileri

  // ---------- figür (bankta, eline kupa) ----------
  const F = new THREE.Group(); F.position.set(-2.35, SW + .45, -.95); D.add(F);
  const mont = mat(0xc99a2e), pant = mat(0x2d3448), ten = mat(0xe0b08a), bere = mat(0xb83a3a), ayak = mat(0x1b1b1f);
  kutu(F, .36, .15, .45, pant, 0, 0, .12);
  for (const x of [-.09, .09]) { kutu(F, .13, .45, .13, pant, x, -.45, .32); kutu(F, .14, .07, .2, ayak, x, -.45, .37); }
  const govdeG = new THREE.Group(); govdeG.position.set(0, .1, -.02); F.add(govdeG);
  kutu(govdeG, .38, .5, .24, mont, 0, 0, 0); kutu(govdeG, .3, .09, .27, mat(0x2f6a4a), 0, .44, 0); kutu(govdeG, .08, .22, .03, mat(0x2f6a4a), .08, .22, .13);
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
    const geo = new THREE.PlaneGeometry(Math.max(w, L * .8) * 1.6, Math.max(w, L * .8) * 1.6); geo.rotateX(-PI / 2);
    const m = new THREE.Mesh(geo, yansimaMat(renk, g)); m.position.set(x, y, z); m.renderOrder = 2; par.add(m); yansimalar.push(m); return m;
  }
  // ---------- arabalar (ekran dışından gelip ekran dışına gider) ----------
  function araba(renk) {
    const A = new THREE.Group(); D.add(A); A.visible = false;
    const kaporta = mat(renk, { r: .3, m: .4 }), cam = mat(0x0b121c, { r: .1, m: .5 }), lastik = mat(0x111111);
    kutu(A, 3.4, .55, 1.5, kaporta, 0, .25, 0); kutu(A, 1.9, .5, 1.36, cam, .15, .8, 0); kutu(A, 1.7, .06, 1.3, kaporta, .15, 1.3, 0); kutu(A, 1.6, .08, 1.22, KAR, .15, 1.36, 0);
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
    const L = new THREE.SpotLight(0xffb468, 20, 0, .95, .7, 2); L.position.set(hx, 3.9, hz); L.target.position.set(hx, 0, hz); sahne.add(L, L.target);
    yansima(hx, (hx < 2 && hz < .5) || (hx > 6.5 || hz > 6.5) ? SW + .006 : .006, hz, 1.1, 3, 0xffb468, .45);
  }
  function agac(x, z, s = 1) { silindir(D, .1 * s, .6 * s, mat(0x3a2a20), x, SW, z, 6); cam_(x, SW + .5 * s, z, 1.25 * s); }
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
  agac(-10, 9.1, 1.1); agac(-15, 9.0, .9); agac(7.4, -2.2); agac(7.4, -12, 1.1); agac(9.5, 9, 1.2); agac(13, 8, 1);

  // ---------- Noel ışıkları: renkli ampuller, yavaş ve yumuşak yanıp söner (ani parlama yok) ----------
  const RENK = [0xff4040, 0x40d070, 0xffc040, 0x4080ff, 0xff8030], ampuller = [];
  function nampul(p, x, y, z, i) {
    const m = new THREE.MeshBasicMaterial({ color: 0xffffff }); const b = new THREE.Mesh(new THREE.BoxGeometry(.07, .09, .07), m); b.position.set(x, y, z); p.add(b);
    ampuller.push([m, new THREE.Color(RENK[i % RENK.length]), hash(i * 3.17 + x * 1.3 + z)]); }
  function dizi(p, a, b, n, sark, i0 = 0) { // a→b arası sarkan ışık dizisi
    const tel = []; for (let i = 0; i <= n; i++) { const u = i / n, x = a[0] + (b[0] - a[0]) * u, y = a[1] + (b[1] - a[1]) * u - sark * 4 * u * (1 - u), z = a[2] + (b[2] - a[2]) * u; tel.push(new THREE.Vector3(x, y, z)); if (i > 0 && i < n) nampul(p, x, y - .05, z, i0 + i); }
    p.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(tel), new THREE.LineBasicMaterial({ color: 0x15181c }))); }
  dizi(B, [-4.95, y0 + 2.5, -.22], [-.05, y0 + 2.5, -.22], 22, .12, 0);          // tente kenarı
  dizi(B, [-6, y1 - .1, -1.38], [0, y1 - .1, -1.38], 26, .1, 40);                // kat silmesi
  dizi(B, [.08, y1 - .1, -1.5], [.08, y1 - .1, -6], 20, .1, 80);
  dizi(D, [.1, y1 + .2, -1.5], [1.7, 3.85, .25], 10, .35, 110);                // binadan direğe
  dizi(B, [-6, yC + .5, -1.57], [0, yC + .5, -1.57], 18, .05, 130);             // çatı korkuluğu
  // kapıda çelenk
  { const c = new THREE.Mesh(new THREE.TorusGeometry(.2, .07, 5, 10), mat(0x1f4a2a)); c.position.set(-.65, y0 + 1.6, -1.44); B.add(c);
    kutu(B, .1, .1, .04, mat(0xc03030), -.65, y0 + 1.35, -1.4, { cs: false }); for (let i = 0; i < 6; i++) nampul(B, -.65 + Math.cos(i * 1.05) * .2, y0 + 1.6 + Math.sin(i * 1.05) * .2, -1.4, 160 + i); }
  // meydan Noel ağacı (karşı kaldırım)
  { const x = -.6, z = 8.6, s = 1.0, AG = new THREE.Group(); D.add(AG);
    silindir(AG, .14, .5, mat(0x3a2a20), x, SW, z, 6); kutu(AG, .7, .35, .7, mat(0x8c2c2c), x, SW, z); kutu(AG, .72, .06, .72, KAR, x, SW + .35, z);
    const kat = [[1.3, 1.25, .5], [1.15, 1.0, 1.4], [1.0, .75, 2.2], [.85, .5, 2.9]];
    for (const [h, r, oy] of kat) { const c = new THREE.Mesh(new THREE.ConeGeometry(r * s, h * s, 8), mat(0x1a3d28)); c.position.set(x, SW + oy + h / 2, z); c.castShadow = c.receiveShadow = true; AG.add(c);
      const k = new THREE.Mesh(new THREE.ConeGeometry(r * .6, h * .35, 8), camKar); k.position.set(x, SW + oy + h * .82, z); AG.add(k); }
    // spiral ışıklar
    for (let i = 0; i < 70; i++) { const u = i / 70, yy = .6 + u * 3.0, rr = 1.2 * (1 - u * .85) + .03, a = u * 5.5 * PI * 2; nampul(AG, x + Math.cos(a) * rr, SW + yy, z + Math.sin(a) * rr, 200 + i); }
    const yildiz = new THREE.Mesh(new THREE.OctahedronGeometry(.18, 0), new THREE.MeshBasicMaterial({ color: new THREE.Color(0xffe08a).multiplyScalar(3) })); yildiz.position.set(x, SW + 3.95, z); AG.add(yildiz);
    const agI = new THREE.PointLight(0xffc890, 6, 7, 2); agI.position.set(x + .8, SW + 2, z - .8); sahne.add(agI);
    yansima(x, SW + .006, z, 2.6, 2.6, 0xffc070, .5); }
  // bacadan duman
  const duman = [];
  for (let i = 0; i < 10; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: T.buhar, transparent: true, depthWrite: false, color: 0x9aa4b8 })); B.add(s); duman.push(s); }

  // ---------- yayalar (atkılı) ----------
  function yaya(mont_, sem) {
    const g = new THREE.Group(); D.add(g); g.visible = false;
    const bacak = [];
    for (const s of [-1, 1]) { const p = new THREE.Group(); p.position.set(s * .09, .78, 0); g.add(p); kutu(p, .12, .78, .14, mat(0x23262e), 0, -.78, 0); kutu(p, .13, .07, .2, ayak, 0, -.78, .03); bacak.push(p); }
    kutu(g, .36, .55, .24, mat(mont_), 0, .76, 0); kutu(g, .22, .22, .22, ten, 0, 1.33, 0); kutu(g, .23, .08, .23, mat(0x2a1c16), 0, 1.5, 0);
    kutu(g, .27, .09, .27, mat(sem), 0, 1.17, 0); kutu(g, .25, .1, .25, mat(sem), 0, 1.47, 0); kutu(g, .08, .08, .08, mat(0xeeeeee), 0, 1.57, 0);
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
  yansima(2.35, .006, .9, 1.2, 3.2, 0xffb468, .6); yansima(.45, SW + .006, -1.8, 1.2, 1.6, 0xff5040, .35);
  yansima(.65, SW + .006, -3.05, 1.4, 2.2, 0x7fe8ff, .45); yansima(-3, SW + .006, -1.0, 1.0, 1.5, 0xffb070, .15);
  for (const A of arabalar) { yansima(-3.2, .006, 0, 2.2, 2.4, 0xfff0d0, .55, A); yansima(2.2, .006, 0, 1.0, 1.0, 0xff3030, .35, A); }

  // ---------- yağmur ----------
  const binada = (x, z) => x > -6 && x < 0 && z > -6 && z < -1.5;
  const tentede = (x, z) => x > -4.9 && x < -.1 && z > -1.5 && z < -.26;
  const kaldirimda = (x, z) => !((x > 2 && x < 6.5) || (z > .5 && z < 6.5));
  const icinde = (x, z) => binalar.some(([a, b, c, d]) => x > a && x < b && z > c && z < d);
  const ust_ = (x, z) => tentede(x, z) ? SW + 2.78 : kaldirimda(x, z) ? SW : 0;
  // kar: noktalar, yavaş düşer + sallanır; lambaya yakın olanlar sıcak parlar
  const karMat = new THREE.ShaderMaterial({
    uniforms: { t: { value: 0 }, yog: { value: 1 }, lamba: { value: new THREE.Vector3(2.35, 3.9, .9) }, olcek: { value: H / 360 } },
    vertexShader: `attribute vec4 aP; uniform float t, yog, olcek; uniform vec3 lamba; varying float vI; varying float vG; varying float vB;
      void main(){ float tepe=14., Hh=tepe-aP.w; float hiz=.55+.35*fract(aP.y*7.1);
        float y=aP.w+mod(Hh*fract(aP.y*3.7)-t*hiz, Hh);
        float sx=sin(t*.9+aP.y*40.)*.35+sin(t*.37+aP.y*17.)*.25;
        vec3 P=vec3(aP.x+sx+(y-aP.w)*.06, y, aP.z+cos(t*.7+aP.y*23.)*.25);
        vI=exp(-dot(P-lamba,P-lamba)/6.); vG=step(fract(aP.y*13.7), yog*.85); vB=fract(aP.y*5.3);
        gl_PointSize=(vB>.8?2.:1.)*olcek;
        gl_Position=projectionMatrix*modelViewMatrix*vec4(P,1.); }`,
    fragmentShader: `varying float vI; varying float vG; varying float vB; void main(){ if(vG<.5) discard; vec3 c=mix(vec3(.78,.85,1.),vec3(1.,.85,.6)*1.5,vI); gl_FragColor=vec4(c,.55+.45*vB); }`,
    transparent: true, depthWrite: false,
  });
  function kar(n, alan, seed) {
    const rr = rnd(seed), aP = [];
    for (let i = 0; i < n; i++) { const x = -2 + (rr() * 2 - 1) * alan, z = -2 + (rr() * 2 - 1) * alan; aP.push(x, rr(), z, ust_(x, z)); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(n * 3), 3));
    g.setAttribute('aP', new THREE.Float32BufferAttribute(aP, 4));
    const l = new THREE.Points(g, karMat); l.frustumCulled = false; sahne.add(l);
  }
  kar(6000, 17, 31);

  // rögar buharı
  const rogarBuhar = [];
  for (let i = 0; i < 9; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: T.buhar, transparent: true, depthWrite: false, color: 0xaab4c8 })); D.add(s); rogarBuhar.push(s); }

  // ---------- kare ----------
    function ciz(t) {
    karMat.uniforms.t.value = t; son.uniforms.zaman.value = t;
    // zamanla değişim: yağmur yoğunluğu, komşu pencerelerin sönmesi, üst kat ışığı
    const yog = cfg.kapak ? (cfg.thumb.yagmur ?? .8) : egri(cfg.yagmur, t, 1); karMat.uniforms.yog.value = yog;
    const P = cfg.pencere || [0, 1e9];
    for (const [a, b, h] of binaMat) { const k = P[0] + h * (P[1] - P[0]), v = .75 * (1 - .8 * sm(k, k + 8, t)); a.emissiveIntensity = v; b.emissiveIntensity = v; }
    if (cfg.ustSon) { const v = 1 - sm(cfg.ustSon, cfg.ustSon + 6, t); ust.intensity = 1.5 * v; for (const m of ustCamlar) m.color.setScalar(1.5 * (.25 + .75 * v)); }
    for (const m of yansimalar) m.material.uniforms.t.value = t;
    // neon: yumuşak nabız
    const nb = 1 + .05 * Math.sin(t * 1.7) + .03 * Math.sin(t * 4.3); neonM.color.setScalar(1.6 * nb); neonI.intensity = 3 * nb;
    kameraT(t);
    if (cfg.kapak && cfg.thumb && cfg.thumb.kamera) { const v = cfg.thumb.kamera; kamera(v[0], v[1], v[2], v[3], v[4], v[5]); }
    // arabalar: [başlangıç, şerit(1: sağdan sola, -1: soldan sağa), renk sırası]
    let ax = 99;
    arabalar.forEach(A => A.visible = false);
    for (const [s0, ser, ri] of cfg.araba) { const u = t - s0; if (u < 0 || u > 18) continue; const A = arabalar[ri % arabalar.length], x = ser > 0 ? 26 - u * 3 : -26 + u * 3;
      A.visible = true; A.position.set(x, 0, ser > 0 ? 2.0 : 5.0); A.rotation.y = ser > 0 ? 0 : PI; if (ser > 0) ax = x;
    }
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
    // Noel ampulleri: her biri kendi yavaş ritminde nefes alır
    for (const [m, c, h] of ampuller) { const v = .55 + .45 * Math.sin(t * (.5 + h * .7) + h * 40); m.color.copy(c).multiplyScalar(1.2 + 2.3 * v); }
    duman.forEach((s, i) => { const c = (t / 9 + i / duman.length) % 1;
      s.position.set(-2.6 - c * 1.2 + Math.sin(c * 4 + i) * .15, SW + 5.8 + 1.6 + c * 3, -5.1 + c * .6); s.scale.setScalar(.35 + c * 1.4); s.material.opacity = .22 * Math.sin(c * PI); });
    // rögar buharı
    rogarBuhar.forEach((s, i) => { const c = (t / 7 + i / rogarBuhar.length) % 1;
      s.position.set(4.6 + c * .9 + Math.sin(c * 5 + i) * .15, .1 + c * 2.4, 3.4 + c * .3); s.scale.setScalar(.4 + c * 1.3); s.material.opacity = .08 * Math.sin(c * PI); });
    komp.render();
  }
  return { canvas: r.domElement, ciz };
}
