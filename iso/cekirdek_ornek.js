// motor6 çekirdek: izometrik (ortografik) kamera + sinematik son işlem (bloom, renk, vinyet, gren).
// Her şey zamana (t) bağlı → kare kare kayıt takılmasız ve aynı.
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { GTAOPass } from 'three/addons/postprocessing/GTAOPass.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
export { THREE };
export const W = 1080, H = 1920, D2R = Math.PI / 180;

const SON = {
  uniforms: { tDiffuse: { value: null }, zaman: { value: 0 }, gren: { value: .05 }, vin: { value: .62 }, kirmizi: { value: 0 }, parlak: { value: 1 },
    odak: { value: .5 }, bant: { value: .16 }, bulanik: { value: 7 }, seviye: { value: 34 } },
  vertexShader: 'varying vec2 vUv; void main(){ vUv=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader: `uniform sampler2D tDiffuse; uniform float zaman,gren,vin,kirmizi,parlak,odak,bant,bulanik,seviye; varying vec2 vUv;
  float h(vec2 p){ return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453); }
  float bayer(vec2 p){ p=mod(floor(p),4.); float i=p.x+p.y*4.;
    return (i<1.?0.:i<2.?8.:i<3.?2.:i<4.?10.:i<5.?12.:i<6.?4.:i<7.?14.:i<8.?6.:i<9.?3.:i<10.?11.:i<11.?1.:i<12.?9.:i<13.?15.:i<14.?7.:i<15.?13.:5.)/16.; }
  vec3 orn(vec2 uv){ vec2 o=(uv-.5)*vec2(.0018,.001); return vec3(texture2D(tDiffuse,uv+o).r, texture2D(tDiffuse,uv).g, texture2D(tDiffuse,uv-o).b); }
  void main(){
    float d=smoothstep(bant, bant+.22, abs(vUv.y-odak)); float rad=d*bulanik;
    vec3 c=orn(vUv); float w=1.;
    if(rad>.3){ for(int i=0;i<16;i++){ float a=float(i)*2.39996+h(vUv)*6.28; float r=sqrt((float(i)+.5)/16.); c+=orn(vUv+vec2(cos(a),sin(a))*r*rad/vec2(1080.,1920.)); w+=1.; } c/=w; }
    float l=dot(c,vec3(.299,.587,.114));
    c=mix(vec3(l), c, 1.12);
    vec3 golge=vec3(.03,.034,.05), isik=vec3(1.06,.98,.88);
    c=golge*(1.-smoothstep(0.,.35,l))*.9 + c*mix(vec3(.95,1.,1.05), isik, smoothstep(.1,.8,l));
    vec2 p=(vUv-.5)*vec2(1.,1.55); float v=1.-smoothstep(.4,1.05,length(p));
    c*=mix(1.-vin,1.,v);
    c=mix(c, c*vec3(1.35,.5,.45)+vec3(.05,0.,0.), kirmizi*(1.-v));
    c*=parlak;
    vec2 px=floor(vUv*vec2(540.,960.));
    c+=(h(px+fract(zaman*7.13)*91.)-.5)*gren;
    c=floor(c*seviye+bayer(px))/seviye;
    gl_FragColor=vec4(max(c,0.),1.);
  }`
};

export function motor() {
  const cv = document.createElement('canvas'); cv.width = W; cv.height = H;
  const r = new THREE.WebGLRenderer({ canvas: cv, antialias: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
  r.setPixelRatio(1); r.setSize(W, H, false);
  r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap;
  r.toneMapping = THREE.AgXToneMapping; r.toneMappingExposure = .95;
  const sahne = new THREE.Scene(); sahne.background = new THREE.Color(0x010204);
  const kam = new THREE.OrthographicCamera(-1, 1, 1, -1, 1, 600); sahne.add(kam);
  const env = new THREE.PMREMGenerator(r).fromScene(new RoomEnvironment(), .04).texture;
  const rt = new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4 });
  const comp = new EffectComposer(r, rt);
  comp.addPass(new RenderPass(sahne, kam));
  const ao = new GTAOPass(sahne, kam, W, H); ao.updateGtaoMaterial({ radius: .9, distanceExponent: 1.4, thickness: 1.5, scale: 1.3, samples: 16 }); ao.updatePdMaterial({ lumaPhi: 10, depthPhi: 2, normalPhi: 3, radius: 6, rings: 2, samples: 16 }); ao.blendIntensity = 1; comp.addPass(ao);
  const bloom = new UnrealBloomPass(new THREE.Vector2(W, H), .85, .7, .78); comp.addPass(bloom);
  comp.addPass(new OutputPass());
  const son = new ShaderPass(SON); comp.addPass(son);
  const ileri = new THREE.Vector3(), sag = new THREE.Vector3(), yukari = new THREE.Vector3();
  const M = {
    r, cv, sahne, kam, env, comp, bloom, son, ao, zoom: 10, ileri, sag, yukari,
    kamera({ hedef = [0, 0, 0], az = 45, el = 32, zoom = 10 }) {
      const a = az * D2R, e = el * D2R, d = 200;
      kam.position.set(hedef[0] + Math.sin(a) * Math.cos(e) * d, hedef[1] + Math.sin(e) * d, hedef[2] + Math.cos(a) * Math.cos(e) * d);
      kam.lookAt(hedef[0], hedef[1], hedef[2]);
      const asp = W / H; kam.top = zoom; kam.bottom = -zoom; kam.left = -zoom * asp; kam.right = zoom * asp; kam.updateProjectionMatrix();
      kam.updateMatrixWorld(); M.zoom = zoom;
      kam.matrixWorld.extractBasis(sag, yukari, ileri); ileri.negate();
    },
    ciz(t) { son.uniforms.zaman.value = t; comp.render(); }
  };
  return M;
}

// ---- yardımcılar ----
export function mat(renk, o = {}) {
  return new THREE.MeshStandardMaterial({
    color: renk, roughness: o.r ?? .8, metalness: o.m ?? 0, emissive: o.e ?? 0, emissiveIntensity: o.ei ?? 1,
    map: o.map || null, emissiveMap: o.emap || null, side: o.side ?? THREE.FrontSide, transparent: o.op != null, opacity: o.op ?? 1,
    flatShading: !!o.flat, vertexColors: !!o.vc, envMap: o.env || null, envMapIntensity: o.envi ?? 1, depthWrite: o.dw ?? true
  });
}
export function ekle(par, geo, m, x = 0, y = 0, z = 0, o = {}) {
  const me = new THREE.Mesh(geo, m); me.position.set(x, y, z);
  if (o.rot) me.rotation.set(...o.rot); if (o.s) me.scale.set(...o.s);
  me.castShadow = o.cs ?? true; me.receiveShadow = o.rs ?? true; par.add(me); return me;
}
// y = taban
export const kutu = (par, w, h, d, m, x, y, z, o) => ekle(par, new THREE.BoxGeometry(w, h, d), m, x, y + h / 2, z, o);
export function grup(par, x = 0, y = 0, z = 0, rot) { const g = new THREE.Group(); g.position.set(x, y, z); if (rot) g.rotation.set(...rot); par.add(g); return g; }
export function doku(w, h, fn, tekrar) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; fn(c.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  if (tekrar) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...tekrar); }
  return t;
}
export const hash = x => { const s = Math.sin(x * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
export function rnd(seed) { let s = (seed >>> 0) || 1; return () => { s = (Math.imul(s, 1664525) + 1013904223) >>> 0; return s / 4294967296; }; }
const lerp = (a, b, t) => a + (b - a) * t;
export const smooth = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };
export const ara = (t, a, b) => Math.min(1, Math.max(0, (t - a) / (b - a)));
export const yumusak = x => x * x * (3 - 2 * x);
export function vnoise(x, z) {
  const xi = Math.floor(x), zi = Math.floor(z), xf = x - xi, zf = z - zi, u = xf * xf * (3 - 2 * xf), v = zf * zf * (3 - 2 * zf);
  const h = (a, b) => hash(a * 57.31 + b * 131.73);
  return lerp(lerp(h(xi, zi), h(xi + 1, zi), u), lerp(h(xi, zi + 1), h(xi + 1, zi + 1), u), v);
}
export function fbm(x, z, n = 4) { let s = 0, a = .5, f = 1; for (let i = 0; i < n; i++) { s += a * vnoise(x * f, z * f); f *= 2.03; a *= .5; } return s / (1 - Math.pow(.5, n)); }
// yazı dokusu (ekranlar, etiketler)
export function yaziDoku(w, h, arka, satirlar) {
  return doku(w, h, (g) => { g.fillStyle = arka; g.fillRect(0, 0, w, h); for (const s of satirlar) { g.fillStyle = s.renk || '#fff'; g.font = s.font || `bold ${h * .3}px Consolas, monospace`; g.textAlign = s.hiza || 'left'; g.fillText(s.yazi, s.x ?? 8, s.y); } });
}

// ---- akıcı hareket: zamanlı anahtar kareler, Catmull-Rom (hız sürekli; durup kalkma yok) ----
// keys: [[t, [değerler...]], ...]  → t anındaki değer dizisi
export function iz(keys, t, dur = false) {
  if (t <= keys[0][0]) return keys[0][1].slice();
  const n = keys.length; if (t >= keys[n - 1][0]) return keys[n - 1][1].slice();
  let i = 0; while (t > keys[i + 1][0]) i++;
  const [t1, p1] = keys[i], [t2, p2] = keys[i + 1], [t0, p0] = keys[i - 1] || keys[i], [t3, p3] = keys[i + 2] || keys[i + 1];
  const dt = t2 - t1, u = (t - t1) / dt, u2 = u * u, u3 = u2 * u;
  const h00 = 2 * u3 - 3 * u2 + 1, h10 = u3 - 2 * u2 + u, h01 = -2 * u3 + 3 * u2, h11 = u3 - u2;
  return p1.map((a, k) => {
    const m1 = !dur && i > 0 ? (p2[k] - p0[k]) / (t2 - t0) * dt : 0, m2 = !dur && i + 2 < n ? (p3[k] - p1[k]) / (t3 - t1) * dt : 0;
    return h00 * a + h10 * m1 + h01 * p2[k] + h11 * m2;
  });
}
// el kamerası hissi: yavaş, düşük genlikli sürüklenme
export const surukle = (t, s = 1) => [(fbm(t * .23, 3.1, 3) - .5) * s, (fbm(7.7, t * .21, 3) - .5) * s];
