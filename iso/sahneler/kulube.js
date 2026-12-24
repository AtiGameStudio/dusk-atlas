// Yağmurlu orman kulübesi: önü açık (kesit) piksel izometrik maket. İçeride şömine, koltukta kitap okuyan figür,
// halıda uyuyan kedi, lamba, kitaplık; camda yağmur. Dışarıda çam ormanı, yağmur, fener, su birikintileri.
// 640x360 çizilir, ffmpeg neighbor ile 1920x1080'e büyütülür. Her şey t'ye bağlı (kare kare kayıt aynı çıkar).
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';

let W = 640, H = 360; const PI = Math.PI;

// ---------- yardımcılar ----------
function rnd(seed) { let s = (seed >>> 0) || 1; return () => { s = (Math.imul(s, 1664525) + 1013904223) >>> 0; return s / 4294967296; }; }
const hash = x => { const s = Math.sin(x * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
const sm = (a, b, x) => { const u = Math.min(1, Math.max(0, (x - a) / (b - a))); return u * u * (3 - 2 * u); };
const gurultu = t => { const i = Math.floor(t), f = t - i, u = f * f * (3 - 2 * f); return hash(i) * (1 - u) + hash(i + 1) * u; };
function doku(w, h, fn, rep) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const g = c.getContext('2d'); g.imageSmoothingEnabled = false; fn(g, w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.magFilter = t.minFilter = THREE.NearestFilter; t.generateMipmaps = false;
  if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); }
  return t;
}
const egri = (k, t, v0) => { if (!k) return v0; if (t <= k[0][0]) return k[0][1]; for (let i = 1; i < k.length; i++) if (t <= k[i][0]) { const u = (t - k[i - 1][0]) / (k[i][0] - k[i - 1][0]); return k[i - 1][1] + (k[i][1] - k[i - 1][1]) * u * u * (3 - 2 * u); } return k[k.length - 1][1]; };
const tekrar = (t, rx, ry) => { const c = t.clone(); c.needsUpdate = true; c.wrapS = c.wrapT = THREE.RepeatWrapping; c.repeat.set(rx, ry); return c; };
function mat(c, o = {}) {
  return new THREE.MeshStandardMaterial({ color: c, roughness: o.r ?? .85, metalness: o.m ?? 0, map: o.map || null, emissive: o.e ?? 0, emissiveIntensity: o.ei ?? 1,
    flatShading: true, transparent: !!o.tr, opacity: o.op ?? 1, side: o.side ?? THREE.FrontSide, depthWrite: o.dw ?? true });
}
const parlak = (tex, k = 1, o = {}) => { const m = new THREE.MeshBasicMaterial({ map: tex, transparent: !!o.tr }); m.color.setScalar(k); return m; };
function kutu(p, w, h, d, m, x, y, z, o = {}) {
  const me = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); me.position.set(x, y + h / 2, z);
  me.rotation.set(o.rx || 0, o.ry || 0, o.rz || 0); me.castShadow = o.cs ?? true; me.receiveShadow = true; p.add(me); return me;
}
function duz(p, w, h, m, x, y, z, rx = 0, ry = 0) {
  const me = new THREE.Mesh(new THREE.PlaneGeometry(w, h), m); me.position.set(x, y, z); me.rotation.set(rx, ry, 0, 'YXZ'); me.receiveShadow = true; p.add(me); return me;
}
function silindir(p, r, h, m, x, y, z, n = 8, r2) { const me = new THREE.Mesh(new THREE.CylinderGeometry(r, r2 ?? r, h, n), m); me.position.set(x, y + h / 2, z); me.castShadow = me.receiveShadow = true; p.add(me); return me; }

// ---------- dokular ----------
const T = {
  // yatay kütük duvar
  kutuk: doku(32, 32, (g, w, h) => { const r = rnd(3); for (let y = 0; y < h; y += 4) { const v = .8 + r() * .3; g.fillStyle = `rgb(${92 * v | 0},${60 * v | 0},${38 * v | 0})`; g.fillRect(0, y, w, 4);
    g.fillStyle = 'rgba(255,220,170,.10)'; g.fillRect(0, y, w, 1); g.fillStyle = 'rgba(0,0,0,.35)'; g.fillRect(0, y + 3, w, 1);
    for (let i = 0; i < 3; i++) { g.fillStyle = 'rgba(40,24,14,.5)'; g.fillRect(r() * w | 0, y + 1 + (r() * 2 | 0), 2 + (r() * 3 | 0), 1); } } }),
  tahta: doku(32, 32, (g, w, h) => { const r = rnd(5); for (let x = 0; x < w; x += 4) { const v = .8 + r() * .3; g.fillStyle = `rgb(${120 * v | 0},${80 * v | 0},${50 * v | 0})`; g.fillRect(x, 0, 4, h);
    g.fillStyle = 'rgba(0,0,0,.3)'; g.fillRect(x + 3, 0, 1, h); const k = r() * h | 0; g.fillRect(x, k, 3, 1); } }),
  tas: doku(32, 32, (g, w, h) => { const r = rnd(9); g.fillStyle = '#2c2a2c'; g.fillRect(0, 0, w, h);
    for (let y = 0; y < h; y += 6) for (let x = -(y % 12 ? 5 : 0); x < w; x += 9 + (r() * 3 | 0)) { const v = .75 + r() * .35; g.fillStyle = `rgb(${110 * v | 0},${104 * v | 0},${98 * v | 0})`; g.fillRect(x, y, 8, 5); g.fillStyle = 'rgba(255,255,255,.08)'; g.fillRect(x, y, 8, 1); } }),
  hali: doku(32, 24, (g, w, h) => { g.fillStyle = '#7a2a26'; g.fillRect(0, 0, w, h); g.fillStyle = '#d9b26a'; g.fillRect(2, 2, w - 4, 1); g.fillRect(2, h - 3, w - 4, 1); g.fillRect(2, 2, 1, h - 4); g.fillRect(w - 3, 2, 1, h - 4);
    g.fillStyle = '#2f3f5e'; g.fillRect(5, 5, w - 10, h - 10); g.fillStyle = '#b8b09a'; for (let i = 0; i < 5; i++) { g.fillRect(w / 2 - i, h / 2 - 5 + i, i * 2 + 1, 1); g.fillRect(w / 2 - i, h / 2 + 5 - i, i * 2 + 1, 1); }
    g.fillStyle = '#9a3a32'; for (let x = 7; x < w - 7; x += 4) { g.fillRect(x, 7, 2, 1); g.fillRect(x, h - 8, 2, 1); } }),
  ekose: doku(16, 16, (g, w, h) => { g.fillStyle = '#8c2f2a'; g.fillRect(0, 0, w, h); g.fillStyle = '#5a1c1a'; for (const k of [3, 11]) { g.fillRect(k, 0, 2, h); g.fillRect(0, k, w, 2); } g.fillStyle = '#d8b068'; g.fillRect(7, 0, 1, h); g.fillRect(0, 7, w, 1); }),
  kitaplar: doku(32, 32, (g, w, h) => { const r = rnd(17), renk = ['#7a2e2a', '#2e4a6a', '#3e5a34', '#c9a25a', '#5a3a5e', '#8a6a3a', '#2a2a30'];
    g.fillStyle = '#3a2516'; g.fillRect(0, 0, w, h);
    for (const y of [1, 11, 21]) { for (let x = 1; x < w - 1;) { const bw = 1 + (r() * 2 | 0), bh = 6 + (r() * 3 | 0); if (r() < .12) { x += 2; continue; } g.fillStyle = renk[r() * renk.length | 0]; g.fillRect(x, y + 9 - bh, bw, bh); x += bw; } g.fillStyle = '#5e3c22'; g.fillRect(0, y + 9, w, 1); } }),
  orman: doku(64, 64, (g, w, h) => { const r = rnd(7); g.fillStyle = '#1b2a22'; g.fillRect(0, 0, w, h);
    for (let i = 0; i < 900; i++) { const v = r(); g.fillStyle = v < .4 ? '#22352a' : v < .7 ? '#162219' : v < .9 ? '#2b3a26' : '#3a3424'; g.fillRect(r() * w | 0, r() * h | 0, 1 + (r() * 2 | 0), 1); } }),
  patika: doku(16, 16, (g, w, h) => { const r = rnd(11); g.fillStyle = '#3a3026'; g.fillRect(0, 0, w, h); for (let i = 0; i < 40; i++) { const v = 50 + r() * 30 | 0; g.fillStyle = `rgb(${v + 10},${v + 4},${v - 4})`; g.fillRect(r() * w | 0, r() * h | 0, 1, 1); } }),
  buhar: doku(16, 16, (g, w, h) => { const gr = g.createRadialGradient(8, 8, 0, 8, 8, 8); gr.addColorStop(0, 'rgba(255,255,255,1)'); gr.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = gr; g.fillRect(0, 0, w, h); }),
  alev: doku(8, 16, (g, w, h) => { for (let y = 0; y < h; y++) { const u = y / h, gen = Math.round((w / 2) * Math.sin(Math.PI * Math.pow(u, .7)) * (1 - u * .2));
    g.fillStyle = u > .65 ? '#ffe9a0' : u > .35 ? '#ffb040' : '#ff6a20'; g.fillRect(w / 2 - gen, h - 1 - y, gen * 2, 1); } }),
};

// ---------- son işlem: kenar karartma + renk + dither ----------
const PIKSEL = {
  uniforms: { tDiffuse: { value: null }, zaman: { value: 0 }, boyut: { value: null } },
  vertexShader: 'varying vec2 vUv; void main(){ vUv=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader: `uniform sampler2D tDiffuse; uniform float zaman; uniform vec2 boyut; varying vec2 vUv;
  float bayer(vec2 p){ p=mod(floor(p),4.); float i=p.x+p.y*4.;
    return (i<1.?0.:i<2.?8.:i<3.?2.:i<4.?10.:i<5.?12.:i<6.?4.:i<7.?14.:i<8.?6.:i<9.?3.:i<10.?11.:i<11.?1.:i<12.?9.:i<13.?15.:i<14.?7.:i<15.?13.:5.)/16.; }
  void main(){
    vec3 c=texture2D(tDiffuse,vUv).rgb;
    vec2 q=(vUv-.5)*vec2(1.,.75); c*=1.-dot(q,q)*1.2;
    c=max(c, vec3(.016,.022,.03));
    float l=dot(c,vec3(.299,.587,.114)); c=mix(vec3(l),c,1.12);
    vec2 px=floor(vUv*boyut);
    c=floor(c*22.+bayer(px))/22.;
    gl_FragColor=vec4(c,1.);
  }`
};

// ıslak zeminde titrek ışık şeridi (kameraya döner)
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
// camda yağmur: koyu gece + aşağı kayan damlalar ve izleri + uzak çam siluetleri
function camMat() {
  return new THREE.ShaderMaterial({
    uniforms: { t: { value: 0 }, yog: { value: 1 } },
    vertexShader: 'varying vec2 vUv; void main(){ vUv=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
    fragmentShader: `uniform float t,yog; varying vec2 vUv;
    float h(float x){ return fract(sin(x*78.23)*43758.5453); }
    void main(){ vec2 p=floor(vUv*vec2(24.,30.))/vec2(24.,30.);
      vec3 c=mix(vec3(.05,.08,.14),vec3(.10,.15,.24),p.y);
      float s=.25+.12*sin(p.x*21.)+.08*sin(p.x*53.+1.); if(p.y<s) c=vec3(.03,.05,.07);
      float col=floor(vUv.x*24.); float hz=.12+.25*h(col); float k=fract(-t*hz+h(col*3.1)); float d=vUv.y-k;
      float dam=step(abs(d),.025)*step(h(col*7.7),.55+.4*yog);
      float iz=step(0.,d)*step(d,.25)*(1.-d/.25)*.35*step(h(col*7.7),.55+.4*yog);
      float sabit=step(.93,h(floor(vUv.x*24.)*13.+floor(vUv.y*30.)*7.))*.5;
      c+=vec3(.55,.65,.85)*(dam*.6+iz*.25+sabit*.25);
      gl_FragColor=vec4(c,1.); }`,
  });
}

export async function kur(cfg) {
  if (cfg.dikey) { W = 360; H = 640; }
  const r = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true });
  r.setPixelRatio(1); r.setSize(W, H, false);
  r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFShadowMap;
  r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.4;
  const sahne = new THREE.Scene(); sahne.background = new THREE.Color(0x0a121c); sahne.fog = new THREE.Fog(0x0a121c, 150, 175);
  const kam = new THREE.OrthographicCamera(-1, 1, 1, -1, .1, 400);
  function kamera(az, el, hx, hy, hz, z) {
    const a = az * PI / 180, e = el * PI / 180, d = 150;
    kam.position.set(hx + Math.sin(a) * Math.cos(e) * d, hy + Math.sin(e) * d, hz + Math.cos(a) * Math.cos(e) * d); kam.lookAt(hx, hy, hz);
    const asp = W / H; kam.top = z; kam.bottom = -z; kam.left = -z * asp; kam.right = z * asp; kam.updateProjectionMatrix();
  }
  const KK = cfg.kamera || [[0, 42, 30, 0, 1.4, 0, 6.5]];
  function kameraT(t) {
    const T_ = cfg.sure; t = ((t % T_) + T_) % T_; let i = 0; while (i < KK.length - 1 && t > KK[i + 1][0]) i++;
    const a = KK[i], b = KK[Math.min(i + 1, KK.length - 1)], u = b[0] > a[0] ? (t - a[0]) / (b[0] - a[0]) : 0, k = u * u * (3 - 2 * u);
    const v = a.map((x, j) => x + (b[j] - x) * k); kamera(v[1], v[2], v[3], v[4], v[5], v[6]);
  }
  kameraT(0);
  const komp = new EffectComposer(r, new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType }));
  komp.addPass(new RenderPass(sahne, kam));
  komp.addPass(new UnrealBloomPass(new THREE.Vector2(W, H), .7, .45, .65));
  komp.addPass(new OutputPass());
  const son = new ShaderPass(PIKSEL); son.uniforms.boyut.value = new THREE.Vector2(W, H); komp.addPass(son);

  // ---------- ışık ----------
  sahne.add(new THREE.HemisphereLight(0x5a7aa0, 0x1e2420, 3.4));
  const ay = new THREE.DirectionalLight(0x8aa6d6, 1.5); ay.position.set(-6, 12, 8); sahne.add(ay);
  const ates = new THREE.PointLight(0xff8a3c, 14, 9, 1.6); ates.position.set(-1.3, 1.0, -1.6); sahne.add(ates);
  const lambaI = new THREE.SpotLight(0xffc27a, 16, 0, .9, .7, 2); lambaI.position.set(-2.55, 2.15, .05); lambaI.target.position.set(-2.0, 0, -.6);
  lambaI.castShadow = true; lambaI.shadow.mapSize.set(512, 512); lambaI.shadow.bias = -.002; sahne.add(lambaI, lambaI.target);
  const fenerI = new THREE.PointLight(0xffb060, 6, 7, 2); fenerI.position.set(3.75, 2.0, 3.0); sahne.add(fenerI);

  const D = new THREE.Group(); sahne.add(D);
  const F0 = .35; // kulübe tabanı (taş temel üstü)

  // ---------- zemin ve orman ----------
  duz(D, 90, 90, mat(0xffffff, { map: tekrar(T.orman, 26, 26), r: .95 }), 0, 0, 0, -PI / 2);
  // patika (kapıdan sağ öne)
  for (let i = 0; i < 9; i++) { const u = i / 8; kutu(D, .5 + hash(i) * .2, .04, .4 + hash(i + 9) * .2, mat(0xffffff, { map: T.patika }), 3.5 + u * 4.5, 0, .6 + u * 3.2 + Math.sin(u * 4) * .4, { ry: hash(i * 3) }); }
  const camYesil = mat(0x1c3326), camKoyu = mat(0x14251c);
  function cam_(x, z, s, m = camYesil) {
    silindir(D, .12 * s, .5 * s, mat(0x3a2a20), x, 0, z, 6);
    for (const [h, rr, oy] of [[1.3, 1.0, .35], [1.1, .8, 1.1], [.95, .58, 1.8], [.7, .35, 2.4]]) {
      const c = new THREE.Mesh(new THREE.ConeGeometry(rr * s, h * s, 7), m); c.position.set(x, (oy + h / 2) * s, z); c.rotation.y = hash(x * 3 + z); c.castShadow = c.receiveShadow = true; D.add(c); }
  }
  const orr = rnd(77);
  for (let i = 0; i < 70; i++) { const a = orr() * PI * 2, d = 6 + orr() * 16; const x = Math.cos(a) * d - 1, z = Math.sin(a) * d - 1;
    if (x > 2 && z > 2) continue; // kameranın önünü kapatma
    cam_(x, z, .8 + orr() * .9, orr() < .5 ? camYesil : camKoyu); }
  cam_(4.6, -3.6, 1.15); cam_(-4.4, 3.2, 1.0); cam_(6.5, -1.2, .8); cam_(-1.5, 5.6, .7);
  for (const [x, z, s_] of [[-5.2, -4.2, 1.3], [-2.2, -5.0, 1.1], [1.4, -4.8, 1.25], [-5.6, -.6, 1.0], [3.6, -5.4, .9], [-6.4, 1.8, .9], [-3.6, -6.6, 1.4]]) cam_(x, z, s_, camKoyu);
  // kayalar, eğrelti
  for (const [x, z, s] of [[4.2, 1.6, .35], [-3.9, 1.8, .45], [2.4, 4.4, .3], [5.6, 2.6, .25]]) { const k = new THREE.Mesh(new THREE.DodecahedronGeometry(s, 0), mat(0x4a4d50)); k.position.set(x, s * .5, z); k.scale.y = .6; D.add(k); }
  const egrelti = mat(0x2e5a34);
  for (const [x, z] of [[3.6, -2.9], [-3.6, -.2], [4.4, .6], [1.2, 3.6], [-2.6, 3.3]]) for (let k = 0; k < 5; k++) kutu(D, .06, .04, .45, egrelti, x, .05, z, { ry: k * 1.25, rx: .5 });

  // ---------- kulübe ----------
  const B = new THREE.Group(); D.add(B);
  const X0 = -3, X1 = 3, Z0 = -2.5, Z1 = 2.5, YW = 3.0;
  // taş temel + döşeme
  kutu(B, X1 - X0 + .2, F0, Z1 - Z0 + .2, mat(0xffffff, { map: tekrar(T.tas, 4, .5) }), 0, 0, 0);
  duz(B, X1 - X0, Z1 - Z0, mat(0xffffff, { map: tekrar(T.tahta, 4, 3) }), 0, F0 + .001, 0, -PI / 2);
  // arka duvarlar (kütük), kesit: ön duvarlar yok, sadece alçak eşik
  const kutukM = (rx, ry) => mat(0xffffff, { map: tekrar(T.kutuk, rx, ry) });
  kutu(B, X1 - X0, YW, .25, kutukM(3, 2.4), 0, F0, Z0 - .125);
  kutu(B, .25, YW, Z1 - Z0 + .25, kutukM(2.6, 2.4), X0 - .125, F0, -.125 + .125);
  // kesit kenarları: kütük uçları görünsün
  const kesitM = mat(0x5a3a22);
  kutu(B, X1 - X0, .35, .25, kesitM, 0, F0, Z1 - .125); kutu(B, .25, .35, Z1 - Z0, kesitM, X1 - .125, F0, 0);
  for (const [x, z] of [[X1 - .125, Z0 - .125], [X1 - .125, Z1 - .125], [X0 - .125, Z1 - .125]]) kutu(B, .3, x === X1 - .125 && z === Z0 - .125 ? YW : .7, .3, kesitM, x, F0, z);
  // çatı saçağı (arka duvarlar boyunca eğimli, koyu ahşap)
  const cati = mat(0x2c2a2e, { r: .7 });
  kutu(B, X1 - X0 + 1.0, .14, 1.3, cati, 0, F0 + YW + .15, Z0 - .25, { rx: -.45 });
  kutu(B, 1.3, .14, Z1 - Z0 + 1.0, cati, X0 - .25, F0 + YW + .15, 0, { rz: .45 });
  kutu(B, X1 - X0, .2, .3, kesitM, 0, F0 + YW, Z0 - .1); kutu(B, .3, .2, Z1 - Z0, kesitM, X0 - .1, F0 + YW, 0);
  // tavan kirişleri

  // ---------- şömine (arka duvar, sol) ----------
  const tasM = mat(0xffffff, { map: tekrar(T.tas, 1.5, 2) });
  const SX = -1.3, SZ = Z0 + .3;
  kutu(B, 1.5, 1.4, .6, tasM, SX, F0, SZ);
  kutu(B, .8, YW - 1.4 + 1.3, .5, mat(0xffffff, { map: tekrar(T.tas, 1, 3) }), SX, F0 + 1.4, SZ - .05);   // baca (çatıdan çıkar)
  kutu(B, 1.7, .12, .72, mat(0x4a3424), SX, F0 + 1.4, SZ + .02);                                         // raf
  duz(B, .9, .8, new THREE.MeshBasicMaterial({ color: 0x0b0605 }), SX, F0 + .5, SZ + .301);              // ocak ağzı
  kutu(B, .8, .02, .3, mat(0x2a1a12), SX, F0 + .1, SZ + .2);
  for (const [x, ry] of [[-.15, .3], [.15, -.3]]) kutu(B, .55, .1, .12, mat(0x4a2e1c), SX + x, F0 + .12, SZ + .22, { ry, cs: false });
  // rafta eşyalar: mum, saat, kavanoz
  const mumAlev = [];
  for (const [x, h] of [[-.6, .22], [-.45, .16]]) { kutu(B, .07, h, .07, mat(0xe8dcc0), SX + x, F0 + 1.52, SZ + .1); const a = kutu(B, .04, .06, .04, new THREE.MeshBasicMaterial({ color: new THREE.Color(0xffd080).multiplyScalar(3) }), SX + x, F0 + 1.52 + h, SZ + .1, { cs: false }); mumAlev.push(a); }
  kutu(B, .22, .26, .1, mat(0x6a4a2a), SX + .2, F0 + 1.52, SZ + .05); kutu(B, .14, .14, .02, mat(0xe6dcc4), SX + .2, F0 + 1.6, SZ + .11, { cs: false });
  kutu(B, .1, .16, .1, mat(0x5a7a6a, { r: .2 }), SX + .55, F0 + 1.52, SZ + .1);
  // alevler (sprite) ve közler
  const alevler = [];
  for (let i = 0; i < 9; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: T.alev, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, color: new THREE.Color(1.25, 1.1, 1.0) })); B.add(s); alevler.push(s); }
  const ocakIc = duz(B, .86, .72, new THREE.MeshBasicMaterial({ color: 0xff7a30, transparent: true, opacity: .2, blending: THREE.AdditiveBlending, depthWrite: false }), SX, F0 + .45, SZ + .31);
  const kor = kutu(B, .55, .05, .2, new THREE.MeshBasicMaterial({ color: 0xff5020 }), SX, F0 + .17, SZ + .2, { cs: false });
  // bacadan duman (dışarıda)
  const duman = [];
  for (let i = 0; i < 9; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: T.buhar, transparent: true, depthWrite: false, color: 0x8a94a4 })); D.add(s); duman.push(s); }

  // ---------- pencereler (camda yağmur) ----------
  const camlar = [];
  function pencere(yuz, u, y, w, h) {
    const m = camMat(); camlar.push(m);
    const ic = yuz === 'z' ? [u, y + h / 2, Z0 + .005] : [X0 + .005, y + h / 2, u], ry = yuz === 'z' ? 0 : PI / 2;
    duz(B, w, h, m, ...ic, 0, ry);
    const cer = mat(0x3a2414);
    if (yuz === 'z') { kutu(B, w + .16, .08, .2, cer, u, y - .08, Z0 + .1); kutu(B, w + .16, .08, .08, cer, u, y + h, Z0 + .04); kutu(B, .06, h, .06, cer, u, y, Z0 + .04); kutu(B, w, .05, .05, cer, u, y + h / 2, Z0 + .04);
      kutu(B, .08, h, .08, cer, u - w / 2, y, Z0 + .04); kutu(B, .08, h, .08, cer, u + w / 2, y, Z0 + .04); }
    else { kutu(B, .2, .08, w + .16, cer, X0 + .1, y - .08, u); kutu(B, .08, .08, w + .16, cer, X0 + .04, y + h, u); kutu(B, .06, h, .06, cer, X0 + .04, y, u); kutu(B, .05, .05, w, cer, X0 + .04, y + h / 2, u);
      kutu(B, .08, h, .08, cer, X0 + .04, y, u - w / 2); kutu(B, .08, h, .08, cer, X0 + .04, y, u + w / 2); }
  }
  pencere('z', .9, F0 + 1.05, 1.3, 1.25);
  pencere('x', .9, F0 + 1.05, 1.3, 1.25);
  // pencere önünde saksı
  kutu(B, .2, .16, .2, mat(0x8a4a30), X0 + .14, F0 + .97, .55); for (let k = 0; k < 4; k++) kutu(B, .04, .18, .1, mat(0x3e6a3a), X0 + .14, F0 + 1.13, .55, { rx: .4, ry: k * 1.5, cs: false });
  // perde (sol pencere kenarı)
  kutu(B, .05, 1.5, .28, mat(0x6a7a5a), X0 + .1, F0 + .9, 1.7); kutu(B, .05, 1.5, .28, mat(0x6a7a5a), X0 + .1, F0 + .9, .1);

  // ---------- kitaplık (arka duvar, sağ) ----------
  kutu(B, 1.3, 2.2, .4, [mat(0x4a2e1a), mat(0x4a2e1a), mat(0x4a2e1a), mat(0x4a2e1a), mat(0xffffff, { map: T.kitaplar }), mat(0x4a2e1a)], 2.1, F0, Z0 + .2);
  // duvarda asılı kurutulmuş otlar + küçük resim
  for (let i = 0; i < 4; i++) kutu(B, .08, .32, .05, mat([0x6a7a3a, 0x8a6a3a, 0x5a6a4a, 0x7a5a3a][i]), -.2 + i * .14, F0 + 2.25, Z0 + .04, { cs: false });
  kutu(B, .7, .02, .02, mat(0x3a2414), -.0, F0 + 2.58, Z0 + .03, { cs: false });

  // ---------- halı, koltuk, sehpa, lamba ----------
  duz(B, 2.6, 1.9, mat(0xffffff, { map: T.hali }), -.6, F0 + .004, .1, -PI / 2);
  const KO = new THREE.Group(); KO.position.set(-2.1, F0, -.75); KO.rotation.y = PI / 4; B.add(KO);  // ateşe ve odaya dönük
  const koltukM = mat(0x5a6e4a), ayakM = mat(0x2a1a10);
  kutu(KO, .95, .38, .85, koltukM, 0, .12, 0); kutu(KO, .95, .7, .2, koltukM, 0, .5, -.38); kutu(KO, .16, .3, .85, koltukM, -.48, .5, 0); kutu(KO, .16, .3, .85, koltukM, .48, .5, 0);
  for (const [x, z] of [[-.4, -.35], [.4, -.35], [-.4, .35], [.4, .35]]) kutu(KO, .06, .12, .06, ayakM, x, 0, z);
  // figür: battaniyeli, kucağında kitap
  const FG = new THREE.Group(); FG.position.set(0, .5, .02); KO.add(FG);
  const kazak = mat(0xc9b48a), ten = mat(0xe0b08a), sac = mat(0x2a1c16), ekose = mat(0xffffff, { map: T.ekose });
  kutu(FG, .6, .16, .55, ekose, 0, 0, .12);                         // battaniyeli bacaklar
  kutu(FG, .6, .3, .12, ekose, 0, -.3, .42);
  const govde = new THREE.Group(); govde.position.set(0, .12, -.12); FG.add(govde);
  kutu(govde, .38, .48, .24, kazak, 0, 0, 0); kutu(govde, .3, .08, .26, mat(0xa89468), 0, .44, 0);
  const bas = new THREE.Group(); bas.position.set(0, .5, 0); govde.add(bas);
  kutu(bas, .24, .24, .24, ten, 0, .02, .01); kutu(bas, .26, .14, .26, sac, 0, .17, -.01); kutu(bas, .26, .2, .08, sac, 0, .02, -.11);
  for (const x of [-.05, .05]) kutu(bas, .03, .02, .01, mat(0x1a1210), x, .1, .13, { cs: false });
  const kol = new THREE.Group(); kol.position.set(0, .38, 0); govde.add(kol);
  for (const s of [-1, 1]) { kutu(kol, .1, .3, .12, kazak, s * .23, -.3, 0); kutu(kol, .1, .1, .26, kazak, s * .14, -.33, .14); }
  const kitap = new THREE.Group(); kitap.position.set(0, -.3, .3); kitap.rotation.x = -.7; kol.add(kitap);
  kutu(kitap, .3, .03, .22, mat(0x6a2a24), 0, 0, 0); kutu(kitap, .28, .02, .2, mat(0xf0e6cc), 0, .03, 0);
  const sayfa = new THREE.Group(); sayfa.position.set(0, .05, 0); kitap.add(sayfa); kutu(sayfa, .14, .005, .19, mat(0xfaf2dc), .07, 0, 0, { cs: false });
  // sehpa + demlik + kupa
  kutu(B, .4, .5, .4, mat(0x5a3a22), -2.55, F0, -1.35);
  const SH = [-2.55, F0 + .5, -1.35];
  kutu(B, .2, .16, .2, mat(0x2e4a5a, { r: .4 }), SH[0] - .1, SH[1], SH[2] - .08); kutu(B, .06, .04, .06, mat(0x2e4a5a), SH[0] - .1, SH[1] + .16, SH[2] - .08); kutu(B, .1, .03, .03, mat(0x2e4a5a), SH[0] + .04, SH[1] + .1, SH[2] - .08);
  kutu(B, .08, .1, .08, mat(0xe8e0cc), SH[0] + .12, SH[1], SH[2] + .1);
  const buharlar = [];
  for (let i = 0; i < 4; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: T.buhar, transparent: true, depthWrite: false, opacity: .2 })); B.add(s); buharlar.push(s); }
  // ayaklı lamba
  silindir(B, .14, .04, mat(0x2a2a2a), -2.55, F0, .05, 8); silindir(B, .025, 1.75, mat(0x2a2a2a, { m: .5, r: .4 }), -2.55, F0, .05, 6);
  const abajur = silindir(B, .14, .26, new THREE.MeshBasicMaterial({ color: new THREE.Color(0xffd8a0).multiplyScalar(1.6) }), -2.55, F0 + 1.72, .05, 8, .22);
  // kedi: halıda kıvrılmış uyuyor
  const K = new THREE.Group(); K.position.set(-.35, F0, .55); K.rotation.y = .4; K.scale.setScalar(1.3); B.add(K);
  const kediM = mat(0x8a8a94), kediA = mat(0xf2eee6);
  const kgov = kutu(K, .34, .14, .26, kediM, 0, 0, 0); kutu(K, .2, .12, .18, kediM, -.17, 0, .1); kutu(K, .08, .06, .1, kediA, -.24, 0, .17, { cs: false });
  for (const x of [-.22, -.13]) kutu(K, .04, .05, .03, kediM, x, .12, .1);
  kutu(K, .36, .05, .05, kediM, .02, 0, .16, { ry: .3 }); for (let i = 0; i < 3; i++) kutu(K, .06, .02, .2, mat(0x55555e), -.08 + i * .1, .14, 0, { cs: false });
  // yer yastığı, sepet odun
  kutu(B, .5, .14, .5, mat(0x7a4a6a), .5, F0, -.2, { ry: .3 });
  kutu(B, .55, .3, .35, mat(0x6a4a2a), -.25, F0, -2.05); for (let i = 0; i < 5; i++) kutu(B, .5, .09, .09, mat(0x5a3a22), -.25, F0 + .28 + (i % 2) * .07, -2.15 + i * .06, { ry: .1 * i, cs: false });
  // yatak köşesi (sağ arka): yorgan
  kutu(B, 1.2, .35, 1.8, mat(0x4a2e1a), 2.2, F0, -.6 + .2); kutu(B, 1.15, .14, 1.4, mat(0x9aa8c0), 2.2, F0 + .35, .0); kutu(B, .9, .14, .35, mat(0xe8e0d0), 2.2, F0 + .35, -.9 + .1);

  // ---------- dışarı: fener direği, odun yığını, varil ----------
  const metal = mat(0x2b2f36, { r: .4, m: .6 });
  silindir(D, .06, 2.2, mat(0x3a2414), 3.75, 0, 3.0, 6); kutu(D, .5, .06, .06, mat(0x3a2414), 3.75, 2.15, 3.0 - .2 + .2);
  const fenerG = new THREE.Group(); fenerG.position.set(3.75, 2.15, 3.0); D.add(fenerG);
  kutu(fenerG, .03, .15, .03, metal, 0, -.15, 0, { cs: false });
  kutu(fenerG, .2, .28, .2, new THREE.MeshBasicMaterial({ color: new THREE.Color(0xffc070).multiplyScalar(2.6) }), 0, -.45, 0, { cs: false });
  kutu(fenerG, .26, .05, .26, metal, 0, -.18, 0, { cs: false }); kutu(fenerG, .26, .04, .26, metal, 0, -.47, 0, { cs: false });
  for (let i = 0; i < 4; i++) for (let k = 0; k < 3; k++) kutu(D, .7, .16, .16, mat([0x6a4a2a, 0x5a3a22, 0x7a5a34][(i + k) % 3]), 3.55, .16 * i + .02, -1.2 + k * .2 + (i % 2) * .08, { ry: PI / 2 + .05 * k });
  kutu(D, 1.2, .06, .9, mat(0x3a3f46), 3.55, .66, -1.0, { rx: .15 });
  silindir(D, .25, .6, mat(0x5a4a3a), 3.4, 0, 1.5, 10); // yağmur varili
  const varilSu = duz(D, .44, .44, mat(0x1a2a3a, { r: .1, m: .3 }), 3.4, .58, 1.5, -PI / 2);

  // ---------- ıslak zemin yansımaları ----------
  const yansimalar = [];
  function yansima(x, y, z, w, L, renk, g) {
    const geo = new THREE.PlaneGeometry(Math.max(w, L * .8) * 1.6, Math.max(w, L * .8) * 1.6); geo.rotateX(-PI / 2);
    const m = new THREE.Mesh(geo, yansimaMat(renk, g)); m.position.set(x, y, z); m.renderOrder = 2; D.add(m); yansimalar.push(m); return m;
  }
  yansima(3.75, .01, 3.0, 1.3, 3, 0xffb060, .55);
  // su birikintileri (koyu, parlak)
  for (const [x, z, s] of [[4.6, 2.2, .9], [2.0, 3.6, .7], [5.4, .2, .6], [-1.0, 3.8, .8]]) { const p = duz(D, s * 1.6, s, mat(0x16202c, { r: .05, m: .4 }), x, .006, z, -PI / 2); p.rotation.z = hash(x) * 2; }

  // ---------- yağmur ----------
  const kulubede = (x, z) => x > X0 - 1.0 && x < X1 + .2 && z > Z0 - 1.0 && z < Z1 + .2;
  const ust_ = (x, z) => kulubede(x, z) ? F0 + YW + .5 : 0;
  const yagmurMat = new THREE.ShaderMaterial({
    uniforms: { t: { value: 0 }, yog: { value: 1 }, lamba: { value: new THREE.Vector3(3.75, 1.7, 3.0) } },
    vertexShader: `attribute vec3 aP; attribute float aE; attribute float aS; uniform float t, yog; uniform vec3 lamba; varying float vS; varying float vI; varying float vA; varying float vG;
      void main(){ float tepe=16., H=tepe-aP.z; float y=aP.z+mod(H*aP.y*7.13-t*9., H)+aE*.32;
        vec3 P=vec3(aP.x+(y-aP.z)*.1, y, position.z);
        vI=exp(-dot(P-lamba,P-lamba)/5.); vA=aE; vS=aS; vG=step(fract(aP.y*13.7), yog*.85);
        gl_Position=projectionMatrix*modelViewMatrix*vec4(P,1.); }`,
    fragmentShader: `varying float vI; varying float vA; varying float vG; varying float vS; void main(){ if(vG<.5) discard; vec3 c=mix(vec3(.45,.58,.8),vec3(1.,.78,.45)*1.6,vI); gl_FragColor=vec4(c,(.13+.4*vI)*(.3+.7*vA)*vS); }`,
    transparent: true, depthWrite: false,
  });
  {
    const rr = rnd(31), pos = [], aP = [], aE = [], aS = [], n = 4200, alan = 16;
    for (let i = 0; i < n; i++) { const x = (rr() * 2 - 1) * alan, z = (rr() * 2 - 1) * alan; if (kulubede(x, z)) continue; const f = rr();
      const on = x > X0 - 1 && z > Z0 - 1 && (cfg.onYagmur !== undefined || (x < X1 + 6 && z < Z1 + 6)) ? (cfg.onYagmur ?? .35) : 1; // kesitin önündekiler odayı örtmesin (Shorts yakın plan: 0)
      for (const e of [0, 1]) { pos.push(0, 0, z); aP.push(x, f, ust_(x, z)); aE.push(e); aS.push(on); } }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    g.setAttribute('aP', new THREE.Float32BufferAttribute(aP, 3)); g.setAttribute('aE', new THREE.Float32BufferAttribute(aE, 1)); g.setAttribute('aS', new THREE.Float32BufferAttribute(aS, 1));
    const l = new THREE.LineSegments(g, yagmurMat); l.frustumCulled = false; sahne.add(l);
  }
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
    const rr = rnd(41), N = 700, geo = new THREE.PlaneGeometry(.36, .36).rotateX(-PI / 2), im = new THREE.InstancedMesh(geo, halkaMat, N), aF = new Float32Array(N), m4 = new THREE.Matrix4();
    for (let i = 0; i < N; i++) { let x, z; do { x = (rr() * 2 - 1) * 14; z = (rr() * 2 - 1) * 14; } while (kulubede(x, z));
      m4.makeTranslation(x, .008, z); im.setMatrixAt(i, m4); aF[i] = rr() * 10; }
    geo.setAttribute('aF', new THREE.InstancedBufferAttribute(aF, 1)); im.frustumCulled = false; im.renderOrder = 3; D.add(im);
  }
  // saçaktan damla (cfg.damla zamanlarında): kesit köşesinden
  const damla = kutu(D, .035, .1, .035, new THREE.MeshBasicMaterial({ color: 0xbfd4ff }), 0, -5, 0, { cs: false });

  // ---------- kare ----------
  function ciz(t) {
    yagmurMat.uniforms.t.value = t; halkaMat.uniforms.t.value = t; son.uniforms.zaman.value = t;
    const yog = cfg.kapak ? (cfg.thumb?.yagmur ?? .9) : egri(cfg.yagmur, t, 1);
    yagmurMat.uniforms.yog.value = yog; halkaMat.uniforms.yog.value = yog;
    for (const m of camlar) { m.uniforms.t.value = t; m.uniforms.yog.value = yog; }
    for (const m of yansimalar) m.material.uniforms.t.value = t;
    kameraT(t);
    if (cfg.kapak && cfg.thumb && cfg.thumb.kamera) { const v = cfg.thumb.kamera; kamera(v[0], v[1], v[2], v[3], v[4], v[5]); }
    // ateş: yumuşak titreme (ani parlama yok)
    const tit = .82 + .12 * gurultu(t * 3.1) + .06 * gurultu(t * 7.3 + 10);
    const atesSon = cfg.atesSon ? 1 - .55 * sm(cfg.atesSon, cfg.atesSon + 600, t) : 1;   // gece ilerledikçe ateş kora döner
    ates.intensity = 14 * tit * atesSon; ates.position.x = SX + .08 * (gurultu(t * 2) - .5);
    kor.material.color.setRGB(1.0 * (.7 + .3 * tit), .32 * tit, .1); ocakIc.material.opacity = (.14 + .12 * tit) * atesSon;
    alevler.forEach((s, i) => { const f = hash(i * 7.1), c = (t * (.9 + f * .6) + f) % 1;
      const yuk = (.28 + .22 * gurultu(t * 4 + i * 3)) * atesSon;
      s.position.set(SX - .3 + (i / 8) * .6 + .04 * Math.sin(t * 3 + i), F0 + .2 + yuk * .7, SZ + .32);
      s.scale.set(.24 + .08 * gurultu(t * 5 + i), yuk * 1.7 + .08, 1); s.material.opacity = .85 * (1 - c * .4); });
    mumAlev.forEach((a, i) => { a.scale.y = .85 + .3 * gurultu(t * 4 + i * 9); });
    lambaI.intensity = cfg.lambaSon ? 16 * (1 - sm(cfg.lambaSon, cfg.lambaSon + 8, t)) : 16;
    abajur.material.color.setScalar(cfg.lambaSon ? .4 + 1.2 * (1 - sm(cfg.lambaSon, cfg.lambaSon + 8, t)) : 1.6).multiply(new THREE.Color(0xffd8a0));
    // fener: rüzgârda hafif sallanır
    fenerG.rotation.z = .06 * Math.sin(t * .9) + .03 * Math.sin(t * 2.1); fenerG.rotation.x = .04 * Math.sin(t * .7 + 1);
    fenerI.intensity = 6 * (.92 + .08 * gurultu(t * 2.5));
    // figür: nefes, okur, sayfa çevirir (cfg.yudum zamanlarında), ara sıra pencereye bakar
    const nefes = Math.sin(t * 2 * PI / 4.8);
    govde.scale.y = 1 + .015 * nefes; govde.rotation.x = .12 + .015 * nefes;
    let bak = .1 * Math.sin(t * .13); let egil = .35;
    const pBak = (Math.sin(t * .021 + 2) > .93) ? 1 : 0; bak += -.9 * pBak; egil -= .3 * pBak;
    bas.rotation.y = bak; bas.rotation.x = egil + .03 * Math.sin(t * .4);
    let cev = 0; for (const y_ of [].concat(cfg.yudum || [])) cev = Math.max(cev, sm(y_, y_ + 1.2, t));
    let sonCev = 0; for (const y_ of [].concat(cfg.yudum || [])) if (t >= y_) sonCev = y_;
    sayfa.rotation.z = t >= sonCev && t < sonCev + 1.2 ? -PI * sm(sonCev, sonCev + 1.2, t) : 0;
    // kedi: yavaş nefes, kulak seğirmesi
    kgov.scale.y = 1 + .06 * Math.sin(t * 2 * PI / 3.2);
    // kupa buharı
    buharlar.forEach((s, i) => { const c = (t * .3 + i / 4) % 1; s.position.set(SH[0] + .12 + Math.sin(c * 6 + i) * .03, SH[1] + .12 + c * .4, SH[2] + .1); s.scale.setScalar(.06 + c * .12); s.material.opacity = .22 * (1 - c); });
    // baca dumanı
    duman.forEach((s, i) => { const c = (t / 10 + i / duman.length) % 1;
      s.position.set(SX + c * 1.3 + Math.sin(c * 4 + i) * .15, F0 + YW + 1.2 + c * 3, SZ - .05 + c * .5); s.scale.setScalar(.35 + c * 1.5); s.material.opacity = .2 * Math.sin(c * PI); });
    // saçak damlası (kesit köşesi, x=X1+.3, z=Z0-.6)
    damla.position.y = -5;
    for (const td of [].concat(cfg.damla || [])) { const u = t - td; if (u >= 0 && u < .55) { damla.position.set(X1 + .3, F0 + YW + .1 - 4.9 * u * u * 2.6, Z0 - .7); if (damla.position.y < 0) damla.position.y = -5; } }
    varilSu.material.color.setRGB(.09 + .03 * Math.sin(t * 6), .13, .18);
    komp.render();
  }
  return { canvas: r.domElement, ciz };
}
