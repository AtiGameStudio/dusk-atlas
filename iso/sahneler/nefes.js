// Nefes: derin uzayda yavaşça nefes alan ışık mandalası (frekans/meditasyon serisi). Yağmur yok, figür yok.
// Bulutsu (alan bükmeli fbm) + yıldız tozu + ince altın çizgili kutsal geometri; cfg.frekans.nefes sn'lik nefes döngüsü (sesle aynı faz).
// cfg.frekans.inis [[t,1..0]]: zamanla renk ısısı ve parlaklık iner (alacakaranlık moru → derin lacivert).
// 960x540 WebGL çizilir → 1280x720 2D tuvale; kapak modunda yazı tuvale çizilir (thumb.hazir).
export async function kur(cfg) {
  const W = 1280, H = 720, GW = 960, GH = 540;
  const out = document.createElement('canvas'); out.width = W; out.height = H;
  const c = out.getContext('2d');
  const gc = document.createElement('canvas'); gc.width = GW; gc.height = GH;
  const gl = gc.getContext('webgl2', { preserveDrawingBuffer: true, antialias: false });
  const F = cfg.frekans || {}, NEFES = F.nefes || 11, INIS = F.inis || [[0, 1], [cfg.sure, 1]];
  const egri = (k, t) => { if (t <= k[0][0]) return k[0][1]; for (let i = 1; i < k.length; i++) if (t <= k[i][0]) { const a = k[i - 1], b = k[i]; return a[1] + (b[1] - a[1]) * (t - a[0]) / (b[0] - a[0]); } return k[k.length - 1][1]; };
  const vs = `#version 300 es
in vec2 p; void main(){ gl_Position = vec4(p,0.,1.); }`;
  const fs = `#version 300 es
precision highp float;
uniform vec2 R; uniform float T, B, D, K, S; out vec4 o;
float h(vec2 p){ p = fract(p*vec2(123.34,456.21)); p += dot(p,p+45.32); return fract(p.x*p.y); }
float n2(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f);
  return mix(mix(h(i),h(i+vec2(1,0)),f.x), mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x), f.y); }
float fbm(vec2 p){ float s=0., a=.5; mat2 m=mat2(1.6,1.2,-1.2,1.6); for(int i=0;i<5;i++){ s+=a*n2(p); p=m*p; a*=.5; } return s; }
float cizgi(float d, float w){ return exp(-d*d/(w*w)); }
void main(){
  vec2 uv = (gl_FragCoord.xy - .5*R) / R.y;          // merkez 0, dikey -.5...5
  float t = T;
  // bulutsu: iki katman alan bükme, çok yavaş akış
  vec2 q = uv*1.6 + vec2(t*.004, -t*.0025);
  vec2 w = vec2(fbm(q + vec2(0., t*.003)), fbm(q + vec2(5.2, 1.3) - t*.002));
  float neb = fbm(q + 2.2*w);
  float neb2 = fbm(q*2.3 - 1.7*w + 9.);
  vec3 morA = vec3(.30,.12,.42), turA = vec3(.06,.30,.42), gulA = vec3(.55,.20,.30);
  vec3 morB = vec3(.10,.07,.30), turB = vec3(.03,.16,.30), gulB = vec3(.18,.10,.34);
  vec3 c1 = mix(morB, morA, D), c2 = mix(turB, turA, D), c3 = mix(gulB, gulA, D);
  vec3 col = vec3(.012,.012,.03);
  col += c1 * smoothstep(.3,.95,neb) * 1.25;
  col += c2 * smoothstep(.4,1.,neb2) * .95 * (.6+.4*w.x);
  col += c3 * pow(smoothstep(.55,1.05,neb*neb2*1.9), 2.) * .8;
  // toz şeritleri (karanlık damar)
  col *= .55 + .45*smoothstep(.25,.6,fbm(q*3.1 + w*2. + 3.));
  // yıldızlar: ızgara başına bir yıldız, yavaş pırıltı
  for (int L=0; L<2; L++){
    float sc = L==0 ? 90. : 210.;
    vec2 g = uv*sc + float(L)*13.7, id = floor(g), f = fract(g) - .5;
    float r = h(id); vec2 off = vec2(h(id+3.1), h(id+7.7)) - .5;
    float s = smoothstep(.9, 1., r) * cizgi(length(f - off*.7), L==0 ? .09 : .06);
    s *= .55 + .45*sin(t*(.3+r*.6) + r*40.);
    col += vec3(.85,.88,1.) * s * (L==0 ? 1.1 : .6);
  }
  // mandala: kutupsal, nefesle ölçeklenir
  float br = B, sk = (.94 + .08*br) * S;
  vec2 m = uv / sk; float r = length(m), a = atan(m.y, m.x);
  float ring = 0.;
  // ana gül eğrileri (iki katman, ters yönde dönüyor)
  float a1 = a + t*.012, a2 = a - t*.009;
  float g1 = .265 + .075*abs(cos(6.*a1)), g2 = .195 + .05*abs(cos(4.*a2 + 1.)), g3 = .375 + .012*cos(24.*a1);
  ring += cizgi(r - g1, .0028) + .8*cizgi(r - g2, .0024) + .55*cizgi(r - g3, .0018);
  // iç içe sabit çemberler + noktalı halka
  ring += .5*cizgi(r - .43, .0015) + .35*cizgi(r - .155, .0016);
  float nok = cizgi(r - .465, .006) * pow(max(0., cos(a1*36.)), 40.);
  ring += nok * 1.4;
  // ışınlar: 12 ince çizgi, iç ve dış çember arası
  float isin = pow(max(0., cos(a1*12.)), 900.) * smoothstep(.16,.2,r) * (1.-smoothstep(.40,.44,r));
  ring += isin * .45;
  // iç çiçek: üst üste binen 6 çember (hayat çiçeği gibi)
  float cic = 0.;
  for (int i=0;i<6;i++){ float aa = float(i)*1.0472 + t*.006; vec2 cc = .075*vec2(cos(aa), sin(aa)); cic += cizgi(length(m-cc) - .075, .0016); }
  ring += cic * .7;
  float merkez = exp(-r*r/.0025) * (.35 + .25*br);
  vec3 altin = mix(vec3(.75,.62,.95), vec3(1.,.80,.52), D);   // sonlara doğru soğuk lavanta
  float parla = (.55 + .45*br) * mix(.55, 1., D) * K;
  col += altin * ring * .55 * parla;
  col += altin * merkez * parla;
  // mandalanın etrafında yumuşak hale (nefesle)
  col += c1 * exp(-r*r/(.09+.04*br)) * .25 * parla;
  // vinyet + çok hafif gren
  col *= 1. - .55*smoothstep(.45, 1.05, length(uv*vec2(.9,1.15)));
  col += (h(gl_FragCoord.xy + fract(t*7.)*100.) - .5) * .012;
  o = vec4(pow(max(col, 0.), vec3(.92)), 1.);
}`;
  const sh = (tp, src) => { const s = gl.createShader(tp); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; };
  const pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, vs)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, fs)); gl.linkProgram(pr); gl.useProgram(pr);
  const bf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, bf); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  const lp = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(lp); gl.vertexAttribPointer(lp, 2, gl.FLOAT, false, 0, 0);
  const U = n => gl.getUniformLocation(pr, n);
  const uR = U('R'), uT = U('T'), uB = U('B'), uD = U('D'), uK = U('K'), uS = U('S');
  gl.viewport(0, 0, GW, GH);
  const th = cfg.thumb || {};

  function ciz(t) {
    if (cfg.kapak) t = th.t || 40;
    const br = 0.5 - 0.5 * Math.cos(2 * Math.PI * t / NEFES);
    const giris = Math.min(1, .65 + .35 * t / 3);  // ilk kare siyah olmasın (kalite kapısı: 3 sn siyah = KALDI)
    gl.uniform2f(uR, GW, GH); gl.uniform1f(uT, t); gl.uniform1f(uB, cfg.kapak ? .75 : br);
    gl.uniform1f(uD, cfg.kapak ? 1 : egri(INIS, t)); gl.uniform1f(uK, cfg.kapak ? 1.25 : giris); gl.uniform1f(uS, cfg.kapak ? .8 : 1);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    c.imageSmoothingQuality = 'high'; c.drawImage(gc, 0, 0, W, H);
    if (cfg.kapak && th.lines) {
      c.textAlign = 'center'; c.textBaseline = 'alphabetic';
      th.lines.forEach((l, i) => {
        c.font = `${l.bold ? 600 : 400} ${l.size * 2}px "Noto Serif", Georgia, serif`;
        if (c.letterSpacing !== undefined) c.letterSpacing = (l.spacing || 0) * 2 + 'px';
        c.shadowColor = 'rgba(0,0,0,.85)'; c.shadowBlur = 18;
        c.fillStyle = l.color || '#f4ead8'; c.fillText(l.text, W / 2, l.y * 2);
      });
      if (th.badge) {
        c.shadowBlur = 0; c.font = '600 26px "Noto Serif", Georgia, serif'; if (c.letterSpacing !== undefined) c.letterSpacing = '3px';
        const w = c.measureText(th.badge).width + 34; c.fillStyle = 'rgba(8,6,20,.75)'; c.fillRect(W - w - 26, H - 70, w, 46);
        c.fillStyle = '#f4ead8'; c.textAlign = 'center'; c.fillText(th.badge, W - w / 2 - 26, H - 37);
      }
    }
  }
  return { canvas: out, ciz };
}
