// One Screw Left ortak maket takımı: malzemeler, tahta figürler, ışık, kamera, son işlem. Her şey t'ye bağlı.
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
export { THREE };
export const PI = Math.PI, W = 720, H = 1280;
export const rnd = s => () => { s = (Math.imul(s >>> 0, 1664525) + 1013904223) >>> 0; return s / 4294967296; };
export const sm = (a, b, x) => { const u = Math.min(1, Math.max(0, (x - a) / (b - a))); return u * u * (3 - 2 * u); };
export const lin = (a, b, x) => Math.min(1, Math.max(0, (x - a) / (b - a)));
export const mix = (a, b, u) => a + (b - a) * u;
export const egri = (k, t) => { if (t <= k[0][0]) return k[0][1]; for (let i = 1; i < k.length; i++) if (t <= k[i][0]) { const u = (t - k[i - 1][0]) / (k[i][0] - k[i - 1][0]); return mix(k[i - 1][1], k[i][1], u * u * (3 - 2 * u)); } return k[k.length - 1][1]; };
// video saniyesi → sahne saniyesi (cfg.zaman: [[sahne, video], ...]); hız yumuşak değişir (PCHIP), ses de aynısını kullanır
export const hizla = K => { const X = K.map(a => a[1]), Y = K.map(a => a[0]), n = X.length, h = [], d = [], m = []; for (let i = 0; i < n - 1; i++) { h[i] = X[i + 1] - X[i]; d[i] = (Y[i + 1] - Y[i]) / h[i]; } m[0] = d[0]; m[n - 1] = d[n - 2]; for (let i = 1; i < n - 1; i++) { const a = 2 * h[i] + h[i - 1], b = h[i] + 2 * h[i - 1]; m[i] = (a + b) / (a / d[i - 1] + b / d[i]); }
  return v => { v = Math.min(X[n - 1], Math.max(0, v)); let i = 0; while (i < n - 2 && v > X[i + 1]) i++; const s = (v - X[i]) / h[i], s2 = s * s, s3 = s2 * s; return (2 * s3 - 3 * s2 + 1) * Y[i] + (s3 - 2 * s2 + s) * h[i] * m[i] + (3 * s2 - 2 * s3) * Y[i + 1] + (s3 - s2) * h[i] * m[i + 1]; }; };
export function tuval(w, h, fn) { const c = document.createElement('canvas'); c.width = w; c.height = h; fn(c.getContext('2d'), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t; }
// yazının arkasına kuru fırça lekesi (kenarı tüylü, uçları yırtık)
export function firca(g, x, y, w, h, renk = '#120f12', tohum = 3) { const r = rnd(tohum); g.fillStyle = renk; const n = Math.round(h / 5); for (let i = 0; i < n; i++) { const yy = y + (i + .5) / n * h, k = Math.abs(i / (n - 1) * 2 - 1), a = x + 14 + r() * 20 + k * k * 14, b = x + w - 10 - r() * 34 - k * k * 18; g.globalAlpha = k > .9 ? .7 : 1; g.beginPath(); g.moveTo(a, yy - 4); g.lineTo(b, yy - 4 - r() * 3); g.lineTo(b + r() * 16, yy); g.lineTo(b, yy + 4); g.lineTo(a, yy + 4 + r() * 3); g.lineTo(a - r() * 12, yy); g.fill(); } g.globalAlpha = 1; }
export const ahsap = (r0, g0, b0, tohum = 1) => tuval(256, 256, (g, w, h) => { const r = rnd(tohum); g.fillStyle = `rgb(${r0},${g0},${b0})`; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 150; i++) { const x = r() * w, a = r() * .16; g.strokeStyle = r() < .6 ? `rgba(50,22,5,${a})` : `rgba(255,235,200,${a * .7})`; g.lineWidth = .5 + r() * 1.8; g.beginPath(); g.moveTo(x, 0); g.bezierCurveTo(x + r() * 12 - 6, h * .3, x + r() * 12 - 6, h * .7, x + r() * 8 - 4, h); g.stroke(); } });
export const mat = (c, o = {}) => new THREE.MeshPhysicalMaterial({ color: c, roughness: o.r ?? .62, metalness: o.m ?? 0, map: o.map || null, emissive: o.e ?? 0, emissiveIntensity: o.ei ?? 1, clearcoat: o.cc ?? 0, clearcoatRoughness: .25, transparent: !!o.tr, opacity: o.op ?? 1, side: o.side ?? THREE.FrontSide, depthWrite: o.dw ?? true });
const gol = m => { m.castShadow = m.receiveShadow = true; return m; };
export const kutu = (p, w, h, d, m, x = 0, y = 0, z = 0) => { const e = gol(new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m)); e.position.set(x, y, z); p.add(e); return e; };
export const sil = (p, r1, r2, h, m, x = 0, y = 0, z = 0, n = r1 < .05 ? 16 : 56) => { const e = gol(new THREE.Mesh(new THREE.CylinderGeometry(r1, r2, h, n), m)); e.position.set(x, y, z); p.add(e); return e; };
export const kure = (p, r, m, x = 0, y = 0, z = 0) => { const e = gol(new THREE.Mesh(new THREE.SphereGeometry(r, r < .05 ? 16 : 64, r < .05 ? 10 : 44), m)); e.position.set(x, y, z); p.add(e); return e; };
// torna tahtası figür (yüzü yok); boy ~1 birim, tabanı y=0
let govdeG;
export function figur(p, renk, o = {}) {
  govdeG ??= new THREE.LatheGeometry([[0, 0], [.19, 0], [.2, .04], [.17, .3], [.13, .52], [.09, .6], [0, .6]].map(a => new THREE.Vector2(...a)), 56);
  const g = new THREE.Group(); g.add(gol(new THREE.Mesh(govdeG, mat(renk, { cc: .5, r: .45 })))); const bas = new THREE.Group(); bas.position.y = .73; g.add(bas);
  kure(bas, .155, mat(0xe2b987, { cc: .4, r: .5 }));
  if (o.sapka) { const s = gol(new THREE.Mesh(new THREE.SphereGeometry(.175, 56, 24, 0, PI * 2, 0, PI / 2), mat(o.sapka, { cc: .8, r: .3 }))); s.position.y = .02; bas.add(s); sil(bas, .215, .215, .025, s.material, 0, .03, .02); }
  if (o.lamba) { const l = kure(bas, .05, mat(0xfff0c0, { e: 0xffd890, ei: 5 }), 0, .1, .17); l.castShadow = false; g.lamba = l; }
  g.bas = bas; g.scale.setScalar(o.boy ?? 1); p.add(g); return g;
}
export function vida(p, x, y, z, s = 1, renk = 0xd6281a) { const g = new THREE.Group(); const b = sil(g, .16, .18, .07, mat(renk, { r: .3, cc: 1 }), 0, 0, 0, 32); b.rotation.x = PI / 2; kutu(g, .25, .045, .03, mat(0x1a0d0a), 0, 0, .035).rotation.z = .6; g.position.set(x, y, z); g.scale.setScalar(s); p.add(g); return g; }

const SON = { uniforms: { tDiffuse: { value: null }, derin: { value: null }, odak: { value: 10 }, acik: { value: 1 }, yk: { value: .1 }, uz: { value: 200 }, sn: { value: 0 }, px: { value: new THREE.Vector2(1 / W, 1 / H) } },
  vertexShader: 'varying vec2 u0; void main(){ u0=uv; gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.); }',
  fragmentShader: `uniform sampler2D tDiffuse,derin; uniform float odak,acik,yk,uz,sn; uniform vec2 px; varying vec2 u0;
  float z(vec2 p){ float d=texture2D(derin,p).x; return yk*uz/(uz-d*(uz-yk)); }
  float coc(float d){ return clamp(abs(d-odak)/d*acik,0.,1.)*9.; }
  float h(vec2 p){ return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453); }
  void main(){ float d0=z(u0),c0=coc(d0); vec3 s=texture2D(tDiffuse,u0).rgb; float n=1.; float a=h(u0*917.)*6.28;
    for(int i=1;i<30;i++){ float r=sqrt(float(i)/30.)*9.; a+=2.39996; vec2 p=u0+vec2(cos(a),sin(a))*r*px; float d=z(p),c=coc(d); if(d>d0) c=min(c,c0*1.5); float w=smoothstep(r-1.5,r+1.,c); s+=texture2D(tDiffuse,p).rgb*w; n+=w; }
    gl_FragColor=vec4(s/n,1.); }` };
const RENK = { uniforms: { tDiffuse: { value: null }, sn: { value: 0 } }, vertexShader: SON.vertexShader,
  fragmentShader: `uniform sampler2D tDiffuse; uniform float sn; varying vec2 u0; float h(vec2 p){ return fract(sin(dot(p,vec2(12.9898,78.233))+sn)*43758.5453); }
  void main(){ vec3 c=texture2D(tDiffuse,u0).rgb; vec2 q=(u0-.5)*vec2(.8,1.); c*=1.-dot(q,q)*.75; c=mix(c,c*c*(3.-2.*c),.35); c+=(h(floor(u0*vec2(720.,1280.)))-.5)*.022; gl_FragColor=vec4(c,1.); }` };
// mürekkep: derinlikten kontur + iç çizgi, gölge lekesi, kuru fırça tarama, sınırlı renk. Desenler modele yapışıktır, titremez.
const MUREKKEP = { uniforms: { tDiffuse: { value: null }, derin: { value: null }, tik: { value: 0 }, tanF: { value: .2 }, murek: { value: new THREE.Color() }, golge: { value: new THREE.Color() }, isik: { value: new THREE.Color() }, kalin: { value: 1.5 }, ton: { value: .4 }, esik: { value: new THREE.Vector2(.07, .24) }, tara: { value: 1 }, kamW: { value: new THREE.Matrix4() }, kay: { value: 0 } }, vertexShader: SON.vertexShader,
  fragmentShader: `uniform sampler2D tDiffuse,derin; uniform mat4 kamW; uniform float kay; uniform float tanF,kalin,ton,tara; uniform vec2 esik; uniform vec3 murek,golge,isik; varying vec2 u0; const vec2 R=vec2(720.,1280.);
  float h(vec2 p){ p=fract(p*vec2(.1031,.1030)); p+=dot(p,p.yx+33.33); return fract((p.x+p.y)*p.x*37.); }
  float n(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y); }
  float z(vec2 u){ float d=texture2D(derin,u).x; return 160./(160.-d*159.); }
  vec3 P(vec2 u){ u=(floor(u*R*2.)+.5)/(R*2.); float d=z(u); return vec3((u*2.-1.-vec2(0.,2.*kay))*vec2(R.x/R.y,1.)*tanF*d,-d); }
  vec3 N(vec2 u,vec2 e){ vec3 c=P(u),a=P(u+vec2(e.x,0))-c,b=c-P(u-vec2(e.x,0)),k=P(u+vec2(0,e.y))-c,m=c-P(u-vec2(0,e.y)); return normalize(cross(abs(a.z)<abs(b.z)?a:b,abs(k.z)<abs(m.z)?k:m)); }
  // desen modele yapışık: dünya konumundan hesaplanır, uzaklığa göre iki ölçek arasında geçer
  vec2 yer; float olc; float dn(vec2 f,float o){ float k=floor(olc),g=olc-k; float a=exp2(-k)*60.; return mix(n(yer*f*a+o),n(yer*f*a*.5+o),g); }
  float L(vec3 c){ return dot(c,vec3(.3,.59,.11)); }
  float cizgi(vec2 u,vec2 q,vec2 e,float kuru){ float d=z(u),a=z(u+vec2(q.x,0)),b=z(u-vec2(q.x,0)),c=z(u+vec2(0,q.y)),g=z(u-vec2(0,q.y));
    float kont=smoothstep(.005,.016,max(abs(a+b-2.*d),abs(c+g-2.*d))/d); vec3 n0=N(u+q*vec2(.7,.7),e),n1=N(u-q*vec2(.7,.7),e),n2=N(u+q*vec2(.7,-.7),e),n3=N(u-q*vec2(.7,-.7),e); float ic=smoothstep(.4,.9,length(n0-n1)+length(n2-n3));
    float la=L(texture2D(tDiffuse,u+vec2(q.x,0)).rgb),lb=L(texture2D(tDiffuse,u-vec2(q.x,0)).rgb),lc=L(texture2D(tDiffuse,u+vec2(0,q.y)).rgb),lg=L(texture2D(tDiffuse,u-vec2(0,q.y)).rgb); return max(kont,kuru*max(ic*.85,.6*smoothstep(.11,.28,length(vec2(la-lb,lc-lg))))); }
  void main(){ vec2 px=u0*R, e=1./R;
    vec2 u=u0; float dd=z(u); vec3 wp=(kamW*vec4(P(u),1.)).xyz; yer=vec2(wp.x+wp.z*.71,wp.y+wp.z*.37); olc=log2(max(dd,1.)*tanF*60./640.)+0.;
    float kal=kalin*(.6+.9*dn(vec2(.03),1.))*clamp(17./dd,.5,1.15); vec2 q=e*kal;
    vec3 C=texture2D(tDiffuse,u).rgb; float l=L(C); float gok=step(95.,min(dd,min(min(z(u+vec2(q.x,0)),z(u-vec2(q.x,0))),min(z(u+vec2(0,q.y)),z(u-vec2(0,q.y))))));
    // kuru fırça: ışıklı yerde çizgi kopar, gölgede doludur
    float kuru=smoothstep(.2,.55,dn(vec2(.05,.035),9.)+.35*dn(vec2(.3),2.)-.55*l+.35);
    float cz=.25*(cizgi(u+e*vec2(.13,.38),q,e,kuru)+cizgi(u+e*vec2(-.38,.13),q,e,kuru)+cizgi(u+e*vec2(-.13,-.38),q,e,kuru)+cizgi(u+e*vec2(.38,-.13),q,e,kuru));
    // ton: 4 leke, sınırı fırça gibi pürüzlü
    float pur=(dn(vec2(.035),3.)-.5)*.07+(dn(vec2(.4,.08),4.)-.5)*.05; float lt=l+pur; float b4=lt*5.; float k=(floor(b4)+smoothstep(.38,.62,fract(b4)))/5.; vec3 D=C*mix(1.,clamp(k/max(l,.02),.55,1.6),.8);
    float ld=L(D); vec3 du=ld<.5?mix(golge,mix(golge,isik,.5),ld*2.):mix(mix(golge,isik,.5),isik,ld*2.-1.); D=mix(D,du,ton); D=clamp(mix(vec3(L(D)),D,1.18)*1.07,0.,1.);
    // tarama: gölgeye geçişte eğik fırça darbeleri, en koyuda düz mürekkep
    vec2 sk=yer; yer=vec2(sk.x*.82+sk.y*.57,-sk.x*.57+sk.y*.82); float dar=dn(vec2(.03,.24),0.)*.65+dn(vec2(.11,.5),5.)*.35; yer=sk; float gl=1.-smoothstep(esik.x,esik.y,l+pur*.6); float tr=smoothstep(.0,.12,gl*1.08-dar)*tara;
    D=mix(D,murek,tr*.88); D=mix(D,C+(n(px*vec2(.05,.4))-.5)*.03,gok); cz*=1.-gok;
    D=mix(D,murek,clamp(cz,0.,1.)*.96);
    D+=(n(px*.9)-.5)*.035+(n(px*vec2(.02,.4))-.5)*.02; vec2 v=(u0-.5)*vec2(.8,1.); D*=1.-dot(v,v)*.35; gl_FragColor=vec4(D,1.); }` };
// boyanmış gökyüzü: kameraya bağlı perde, yatay/dikey dönüşte yavaş kayar. P: {ust, orta, alt, bulut, golge, kenar, gunes?}
export function gokyuzu(S, P, tohum = 5, esik = .5) {
  const N = 2048, tx = tuval(N, N, g => { const r = rnd(tohum), gr = g.createLinearGradient(0, 0, 0, N); gr.addColorStop(.56, P.ust); gr.addColorStop(.76, P.orta); gr.addColorStop(.97, P.alt); g.fillStyle = gr; g.fillRect(0, 0, N, N);
    if (P.gunes) { const [x, y, c] = P.gunes, q = g.createRadialGradient(x * N, y * N, 10, x * N, y * N, 900); q.addColorStop(0, c); q.addColorStop(.12, c); q.addColorStop(1, 'rgba(255,200,120,0)'); g.globalAlpha = .8; g.fillStyle = q; g.fillRect(0, 0, N, N); g.globalAlpha = 1; }
    for (let i = 0; i < 60; i++) { g.globalAlpha = .05 + r() * .12; g.fillStyle = P.bulut; const y = r() * N * .55, x = r() * N, w = 200 + r() * 700; g.beginPath(); g.ellipse(x, y, w, 3 + r() * 12, -.05, 0, 7); g.fill(); } g.globalAlpha = 1;
    const kume = (cx, cy, w, h, solgun) => { const T = []; const n = Math.round(w / 3.4), f1 = r() * 6, f2 = r() * 6; for (let i = 0; i < n; i++) { const u = r() * 2 - 1, tav = h * Math.sqrt(1 - u * u) * (.5 + .28 * Math.sin(u * 4 + f1) + .22 * Math.sin(u * 9 + f2)), y = -Math.pow(r(), .8) * tav, R = (24 + r() * 46) * (w / 480) * (1 - .4 * Math.abs(u)) * (1 + .35 * y / h); T.push([cx + u * w, cy + y, R]); } T.sort((a, b) => a[1] - b[1]);
      for (const o of [0, N, -N]) { g.save(); g.beginPath(); g.rect(-N, -N, N * 3, N + cy + 26 * (w / 520)); g.clip(); g.globalAlpha = solgun;
        for (const [x, y, R] of T) { g.fillStyle = P.kenar; g.beginPath(); g.arc(x + o - R * .1, y - R * .12, R * 1.07, 0, 7); g.fill(); }
        for (const [x, y, R] of T) { const d = (cy - y) / h; g.fillStyle = P.bulut; g.beginPath(); g.arc(x + o, y, R, 0, 7); g.fill(); g.fillStyle = P.golge; g.globalAlpha = solgun * Math.max(.12, .75 - d * .9); g.beginPath(); g.arc(x + o + R * .22, y + R * .32, R * .8, 0, 7); g.fill(); g.globalAlpha = solgun; } g.restore(); } g.globalAlpha = 1; };
    for (let i = 0; i < 9; i++) kume(r() * N, N * (.80 + r() * .1), 160 + r() * 200, 90 + r() * 90, .55); for (let i = 0; i < 4; i++) kume((i + .2 + r() * .5) * N / 4, N * (.60 + r() * .2), 300 + r() * 200, 260 + r() * 330, 1);
    const pus = g.createLinearGradient(0, N * .78, 0, N); pus.addColorStop(0, P.alt + '00'); pus.addColorStop(1, P.alt); g.fillStyle = pus; g.fillRect(0, N * .6, N, N * .4); });
  tx.wrapS = THREE.RepeatWrapping; tx.wrapT = THREE.ClampToEdgeWrapping; tx.repeat.set(.29, .45); const m = new THREE.Mesh(new THREE.PlaneGeometry(29, 48), new THREE.MeshBasicMaterial({ map: tx, toneMapped: false, transparent: true, fog: false })); m.position.z = -110; m.renderOrder = -50; S.kam.add(m);
  return (t, yaw, pitch, op = 1) => { tx.offset.set(yaw * .0065 + t * .0012, -.135 + Math.max(-.03, Math.min(.12, pitch * .004))); m.material.opacity = op; m.visible = op > 0; }; }
export function kur0(o = {}) {
  const r = new THREE.WebGLRenderer({ antialias: false, preserveDrawingBuffer: true }); const CW = o.cizgi ? 1080 : W, CH = o.cizgi ? 1920 : H; r.setPixelRatio(1); r.setSize(CW, CH, false);
  r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap; r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = o.poz ?? 1;
  const s = new THREE.Scene(); s.background = new THREE.Color(o.fon ?? 0x20303a); const pm = new THREE.PMREMGenerator(r); s.environment = pm.fromScene(new RoomEnvironment(), .04).texture; s.environmentIntensity = o.cevre ?? .35;
  const kam = new THREE.PerspectiveCamera(o.fov ?? 24, W / H, 1, 160); s.add(kam); if (o.kay) kam.setViewOffset(W, H, 0, H * o.kay, W, H); // görüntüyü yukarı kaydır (altta yazıya yer)
  const gunes = new THREE.DirectionalLight(o.gunesRenk ?? 0xffe2b8, o.gunes ?? 3); gunes.position.set(...(o.yon ?? [-9, 16, 14])); gunes.castShadow = true; gunes.shadow.mapSize.set(2048, 2048); const b = o.golgeB ?? 14; Object.assign(gunes.shadow.camera, { left: -b, right: b, top: b, bottom: -b, near: 1, far: 70 }); gunes.shadow.bias = -.0006; gunes.shadow.normalBias = .03; gunes.shadow.radius = 5; s.add(gunes, gunes.target);
  const rt = new THREE.WebGLRenderTarget(CW, CH, { type: THREE.HalfFloatType, samples: 4 }), dt = new THREE.WebGLRenderTarget(W * 2, H * 2); dt.depthTexture = new THREE.DepthTexture(W * 2, H * 2); dt.depthTexture.type = THREE.FloatType; const ck = o.cizgi;
  const k = new EffectComposer(r, rt); k.addPass(new RenderPass(s, kam)); const dof = new ShaderPass(SON); dof.uniforms.derin.value = dt.depthTexture; dof.uniforms.yk.value = 1; dof.uniforms.uz.value = 160; if (!ck) k.addPass(dof);
  k.addPass(new UnrealBloomPass(new THREE.Vector2(W / 2, H / 2), .28, .5, .95)); k.addPass(new OutputPass()); const son = new ShaderPass(ck ? MUREKKEP : RENK); if (ck) { const u = son.uniforms; u.derin.value = dt.depthTexture; u.kay.value = o.kay ?? 0; u.tanF.value = Math.tan(kam.fov * PI / 360); const h = x => new THREE.Vector3(...[16, 8, 0].map(i => ((x >> i) & 255) / 255)); u.murek.value = h(ck.murek ?? 0x14161c); u.golge.value = h(ck.golge ?? 0x1d3a44); u.isik.value = h(ck.isik ?? 0xffe9c4); for (const a of ['kalin', 'ton', 'tara']) if (a in ck) u[a].value = ck[a]; if (ck.esik) u.esik.value.set(...ck.esik); } k.addPass(son);
  // net kalması gereken yazılar: son işlemden sonra üstüne çizilir (birim: ekran yüksekliği 2)
  const ust = new THREE.Scene(), uk = new THREE.OrthographicCamera(-W / H, W / H, 1, -1, -1, 1);
  // yazı levhası: L = [[t0, t1, "satır", y]]
  const YAZI = "Bahnschrift, 'Barlow Condensed', 'DejaVu Sans Condensed', sans-serif";
  // Shorts güvenli alanı: altta ~%25 (kanal adı, açıklama) ve sağda ~140 px (düğmeler) boş kalır → levha merkezi -.40
  function levhalar(L) { const ms = L.map(([a, b, y, ...satir]) => { y += .32; const c = document.createElement('canvas'); c.width = 1024; c.height = 90 * satir.length + 60; const g = c.getContext('2d'); g.font = `700 62px ${YAZI}`; const w = Math.min(1012, Math.max(...satir.map(x => g.measureText(x).width)) + 120); firca(g, (1024 - w) / 2, 4, w, c.height - 8, '#120f12', Math.round(a * 10) + 3); g.textAlign = 'center'; g.textBaseline = 'middle'; satir.forEach((x, i) => { g.fillStyle = i ? '#e6c889' : '#fff1d0'; g.fillText(x, 512, 78 + i * 88); });
      const tx = new THREE.CanvasTexture(c); tx.colorSpace = THREE.SRGBColorSpace; const m = new THREE.Mesh(new THREE.PlaneGeometry(.86, .86 * c.height / 1024), new THREE.MeshBasicMaterial({ map: tx, transparent: true, depthTest: false, toneMapped: false })); m.position.set(0, y, 0); ust.add(m); return [a, b, y, m]; });
    return t => ms.forEach(([a, b, y, m]) => { const v = sm(a, a + .25, t) * (1 - sm(b - .25, b, t)); m.visible = v > 0; m.material.opacity = v; m.position.y = y - (1 - sm(a, a + .3, t)) * .04; }); }
  // kamera anahtarları: [t, hedefX,Y,Z, uzaklık, yatay°, dikey°]; Catmull benzeri yumuşak geçiş
  function kamera(K, t, odakEk = 0, sars = 0) { const v = [1, 2, 3, 4, 5, 6].map(i => egri(K.map(a => [a[0], a[i]]), t)); const a = v[4] * PI / 180, e = v[5] * PI / 180;
    const n = f => (Math.sin(t * f) + Math.sin(t * f * 1.7 + 2)) * .5; const x = v[0] + n(31) * sars, y = v[1] + n(37) * sars;
    kam.position.set(x + Math.sin(a) * Math.cos(e) * v[3], y + Math.sin(e) * v[3], v[2] + Math.cos(a) * Math.cos(e) * v[3]); kam.lookAt(x, y, v[2]); kamera.yaw = v[4]; kamera.pitch = v[5]; dof.uniforms.odak.value = v[3] + odakEk; }
  function ciz(t, acik = 1) { if (ck) { kam.updateMatrixWorld(); son.uniforms.kamW.value.copy(kam.matrixWorld); } else son.uniforms.sn.value = Math.floor(t * 24) % 97; dof.uniforms.acik.value = acik; r.setRenderTarget(dt); r.render(s, kam); r.setRenderTarget(null); k.render(); if (ust.children.length) { r.setRenderTarget(null); r.autoClear = false; r.toneMapping = THREE.NoToneMapping; r.shadowMap.autoUpdate = false; r.render(ust, uk); r.shadowMap.autoUpdate = true; r.toneMapping = THREE.ACESFilmicToneMapping; r.autoClear = true; } }
  return { r, ust, levhalar, sahne: s, kam, gunes, kamera, ciz, canvas: r.domElement };
}
