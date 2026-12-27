// Tünel: saf frekans serisi; halkalar nefesle (cfg.frekans.nefes || cfg.nefes sn).
// 960x540 WebGL → 1280x720; cfg.frekans yoksa cfg.inis [[t,1..0]] alacakaranlık→gece; thumb.hazir kapak yazısı sahnede.
export async function kur(cfg) {
  const W = cfg.dikey ? 720 : 1280, H = cfg.dikey ? 1280 : 720, GW = cfg.dikey ? 540 : 960, GH = cfg.dikey ? 960 : 540;
  const out = document.createElement('canvas'); out.width = W; out.height = H;
  const c = out.getContext('2d');
  const gc = document.createElement('canvas'); gc.width = GW; gc.height = GH;
  const gl = gc.getContext('webgl2', { preserveDrawingBuffer: true, antialias: false });
  const F = cfg.frekans || {}, NEFES = F.nefes || 11, INIS = cfg.inis || F.inis || [[0, 1], [cfg.sure, 1]];
  const egri = (k, t) => { if (t <= k[0][0]) return k[0][1]; for (let i = 1; i < k.length; i++) if (t <= k[i][0]) { const a = k[i - 1], b = k[i]; return a[1] + (b[1] - a[1]) * (t - a[0]) / (b[0] - a[0]); } return k[k.length - 1][1]; };
  const vs = `#version 300 es
in vec2 p; void main(){ gl_Position = vec4(p,0.,1.); }`;
  const fs = `#version 300 es
precision highp float;
uniform vec2 R; uniform float T, B, D, K, S, NK, YON, SP; uniform vec3 CA, CB, CC; out vec4 o;
float h(vec2 p){ p = fract(p*vec2(123.34,456.21)); p += dot(p,p+45.32); return fract(p.x*p.y); }
float h1(float x){ return fract(sin(x*127.1)*43758.5453); }
float n2(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f);
  return mix(mix(h(i),h(i+vec2(1,0)),f.x), mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x), f.y); }
float n1(float x){ float i=floor(x), f=fract(x); f=f*f*(3.-2.*f); return mix(h1(i),h1(i+1.),f); }
float fbm(vec2 p){ float s=0., a=.5; mat2 m=mat2(1.6,1.2,-1.2,1.6); for(int i=0;i<5;i++){ s+=a*n2(p); p=m*p; a*=.5; } return s; }
float fbm1(float x){ return .5*n1(x)+.25*n1(x*2.1+3.)+.125*n1(x*4.3+7.)+.0625*n1(x*8.7+1.); }
float yildiz(vec2 uv, float t){ float s=0.;
  for (int L=0; L<2; L++){ float sc = L==0 ? 80. : 190.; vec2 g = uv*sc + float(L)*13.7, id = floor(g), f = fract(g) - .5;
    float r = h(id); vec2 off = vec2(h(id+3.1), h(id+7.7)) - .5; float d = length(f - off*.7);
    s += smoothstep(.9,1.,r) * exp(-d*d/(L==0?.008:.004)) * (.6+.4*sin(t*(.3+r*.7)+r*40.)) * (L==0?1.:.55); }
  return s; }
// Tünel: koyu zeminde yavaşça içeri akan yumuşak ışık halkaları (eski delta videosunun dili), nefesle genişler.
void main(){
  vec2 uv = (gl_FragCoord.xy - .5*R) / R.y; float t = T, d = D;
  float br = .5 - .5*cos(6.2832*t/S);                      // S sn nefes
  vec2 m = uv + .02*vec2(sin(t*.031), cos(t*.023));         // merkez çok yavaş gezer
  float a = atan(m.y, m.x), r = length(m);
  if (NK > 2.5) { float sk = 6.2832/NK, aa = mod(a + t*.006, sk) - sk*.5; r = r*cos(aa)/cos(sk*.5); }  // çokgen halkalar (cfg.kenar)
  float z = .32/(r + .02);                                  // derinlik
  float akis = t*.11*YON;
  float hal = 0.;
  float u = z + akis;
  if (SP > .5) u = SP*a/6.2832 + 1.15*log(r + .015) - t*.075*YON;   // sarmal (cfg.sarmal = kol sayısı)
  float f = fract(u), id = SP > .5 ? 0. : floor(u);
  float kal = SP > .5 ? .15 + .03*br : .035 + .02*h1(id);
  hal += exp(-pow((f-.5)/kal, 2.)) * (.6 + .4*h1(id*3.3));
  float f2 = fract(u*2. + .25); hal += .35*exp(-pow((f2-.5)/.03, 2.));
  hal *= (.75 + .25*sin(a*3. + t*.05 + id) * sin(a*5. - t*.04)) * (K > 1.01 ? 1.6 : 1.);   // halkada yumuşak dalgalanma; kapakta parlak
  float sis = exp(-r*1.4);
  vec3 c1 = mix(CA, CB, .5+.5*sin(t*.004));
  vec3 c2 = CC;
  vec3 col = vec3(.004,.006,.02);
  float derin = smoothstep(.0, .12, r) * (1. - smoothstep(.75, 1.1, r));
  col += mix(c1, c2, .3*br) * hal * derin * (.55 + .45*br) * mix(.55, 1., d) * 1.1;
  col += c1 * exp(-r*r/.006) * (.25 + .2*br) * mix(.5,1.,d);   // merkezdeki ışık
  col += c1 * sis * .06;
  col += vec3(.8,.85,1.) * yildiz(uv*.7 + t*.001, t) * .25 * (1.-sis);
  col *= K;
  col *= 1. - .5*smoothstep(.45, 1.05, length(uv*vec2(.85,1.2)));
  col += (h(gl_FragCoord.xy + fract(t*7.)*100.) - .5) * .01;
  o = vec4(pow(max(col, 0.), vec3(.92)), 1.);
}`;
  const sh = (tp, src) => { const s = gl.createShader(tp); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; };
  const pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, vs)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, fs)); gl.linkProgram(pr); gl.useProgram(pr);
  const bf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, bf); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  const lp = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(lp); gl.vertexAttribPointer(lp, 2, gl.FLOAT, false, 0, 0);
  const U = n => gl.getUniformLocation(pr, n);
  const uR = U('R'), uT = U('T'), uB = U('B'), uD = U('D'), uK = U('K'), uS = U('S'), uN = U('NK'), uY = U('YON'), uA = U('CA'), uBb = U('CB'), uC = U('CC'), uSp = U('SP');
  const RN = cfg.renk || [[.10,.35,.95],[.30,.20,.85],[.15,.75,1.]];
  gl.viewport(0, 0, GW, GH);
  const th = cfg.thumb || {};

  function ciz(t) {
    if (cfg.kapak) t = th.t || 40;
    const br = 0.5 - 0.5 * Math.cos(2 * Math.PI * t / NEFES);
    const giris = Math.min(1, .65 + .35 * t / 3);  // ilk kare siyah olmasın (kalite kapısı: 3 sn siyah = KALDI)
    gl.uniform2f(uR, GW, GH); gl.uniform1f(uT, t); gl.uniform1f(uB, cfg.kapak ? .75 : br);
    gl.uniform1f(uD, cfg.kapak ? 1 : egri(INIS, t)); gl.uniform1f(uK, cfg.kapak ? (th.k || 1.05) : giris); gl.uniform1f(uS, cfg.nefes || 10); gl.uniform1f(uN, cfg.kenar || 0); gl.uniform1f(uY, cfg.yon || 1); gl.uniform1f(uSp, cfg.sarmal || 0); gl.uniform3fv(uA, RN[0]); gl.uniform3fv(uBb, RN[1]); gl.uniform3fv(uC, RN[2]);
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
