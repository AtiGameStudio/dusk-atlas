// Fener: ay ışıklı gece denizi, kayalık, yavaşça dönen deniz feneri (cfg.fenerSn sn tur), bulutlar. Yağmur yok.
// 960x540 WebGL → 1280x720; cfg.frekans yoksa cfg.inis [[t,1..0]] alacakaranlık→gece; thumb.hazir kapak yazısı sahnede.
export async function kur(cfg) {
  const W = 1280, H = 720, GW = 960, GH = 540;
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
uniform vec2 R; uniform float T, B, D, K, S; out vec4 o;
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
const float UFUK = -.03;
const vec2 AY = vec2(.42, .27);
const vec2 FEN = vec2(-.50, .245);
vec3 gok(vec2 uv, float t, float d, float ref){
  float y = uv.y - UFUK;
  vec3 ust = mix(vec3(.012,.016,.04), vec3(.03,.04,.10), d), alt = mix(vec3(.05,.08,.15), vec3(.24,.17,.30), d);
  vec3 col = mix(alt, ust, smoothstep(0., .45, y));
  col += vec3(.85,.88,1.) * yildiz(uv, t) * smoothstep(.02,.2,y) * (1. - .6*d);
  float ay = length(uv - AY);
  col += vec3(1.,.97,.88) * smoothstep(.034,.03,ay) * 1.1 * (1.-ref);
  col += vec3(.55,.6,.75) * exp(-ay*ay/.02) * .35 + vec3(.3,.35,.5) * exp(-ay/.25) * .12;
  // bulutlar: yavaş akan, ay kenarında aydınlanan
  vec2 q = vec2(uv.x*1.3 + t*.006, uv.y*3.2);
  float b = fbm(q + vec2(0., t*.002)) * smoothstep(.0, .12, y) * (1.-smoothstep(.3, .5, y));
  float bul = smoothstep(.48, .78, b);
  vec3 bc = mix(vec3(.06,.07,.12), vec3(.42,.44,.55), exp(-ay*ay/.05)) * (.7+.3*fbm(q*3.));
  col = mix(col, bc, bul*.85);
  return col;
}
float kaya(float x){ // sol kayalık profil (ufkun üstü)
  float k = smoothstep(-.10, -.40, x);
  return UFUK - .01 + k*(.19 + .025*(fbm1(x*9.)-.5)) + .012*fbm1(x*25.)*k;
}
float kenar(float y){ float u = max(UFUK - y, 0.); return -.11 - u*.85 - .05*sin(u*9.)*u*2. + .06*(fbm1(y*14.)-.5) + .02*(fbm1(y*60.)-.5); } // suya inen kaya kenarı
void main(){
  vec2 uv = (gl_FragCoord.xy - .5*R) / R.y; float t = T, d = D;
  vec3 col;
  float faz = t*6.2832/S;
  float yon = sin(faz), on = cos(faz);
  float yy = UFUK - uv.y;
  if (uv.y > UFUK){
    col = gok(uv, t, d, 0.);
  } else {
    vec2 p = vec2(uv.x/(yy+.012), 1./(yy+.012)) * vec2(3.2, 2.6);
    float dal = fbm(p*vec2(.25,.35) + vec2(t*.02, -t*.22));
    float sp = n2(p*vec2(2.4,1.2) + vec2(t*.3, -t*.9)) * n2(p*vec2(1.4,2.2) - vec2(t*.2, t*.6));
    float pir = min(pow(sp, 4.)*6., 1.6);
    float uz = 1. - smoothstep(.0, .06, yy);   // ufka yakın: ince parıltı çizgisi
    vec3 deniz = mix(vec3(.015,.03,.06), vec3(.05,.09,.15), smoothstep(.35,.7,dal)) * (.8+.2*d);
    deniz += gok(vec2(uv.x, UFUK + yy*.7), t, d, 1.) * .16;
    float yol = exp(-pow((uv.x - AY.x)/(.018 + yy*.32), 2.));
    deniz += vec3(.95,.92,.8) * yol * (pir*.55*(1.-smoothstep(.15,.5,yy)*.5) + .035 + uz*.25);
    float fs = exp(-pow((uv.x - FEN.x - yon*.7*(.15+yy))/(.05+yy*.3), 2.)) * max(on, 0.) * exp(-yy*4.);
    deniz += vec3(1.,.85,.6) * fs * (pir*.3 + .03);
    col = deniz;
    // kaya kenarında köpük
    float ke = kenar(uv.y), dk = uv.x - ke;
    float kp = smoothstep(.03, .0, dk) * smoothstep(-.004, .004, dk) * (.35 + .65*pow(n2(vec2(uv.y*90., t*.9)), 2.)) * (.55 + .45*sin(t*.55 + uv.y*14.));
    col += vec3(.55,.6,.7) * kp * .45;
  }
  bool tas = (uv.y >= UFUK && uv.y < kaya(uv.x)) || (uv.y < UFUK && uv.x < kenar(uv.y));
  if (tas){
    float tx = fbm(uv*vec2(14., 22.));
    col = vec3(.016,.02,.032) + vec3(.07,.075,.1)*smoothstep(.5,.85,tx)*.4;
    col += vec3(.2,.22,.3) * smoothstep(.012, .0, abs(uv.y - kaya(uv.x))) * step(UFUK, uv.y) * .25;  // ay ışığında sırt
  }
  vec2 f = uv - FEN; float tab = kaya(FEN.x);
  float gen = .02 - (uv.y - tab)*.03;
  if (uv.y > tab - .01 && uv.y < FEN.y - .02 && abs(f.x) < gen){
    float serit = step(.5, fract((uv.y - tab)*12.));
    float isik = smoothstep(-gen, gen, f.x);
    col = mix(vec3(.16,.17,.22), vec3(.26,.08,.09), serit*.7) * (.35 + .55*isik);
  }
  if (abs(f.x) < .016 && f.y > -.02 && f.y < .008) col = vec3(1.,.82,.5) * (1.05 + .3*max(on,0.)) * (.85 + .15*step(.004, abs(f.x)));
  if (f.y >= .008 && f.y < .03 - abs(f.x)*1.2 && abs(f.x) < .02) col = vec3(.04,.04,.06);
  if (abs(f.x) < .026 && abs(f.y + .022) < .002) col = vec3(.03,.03,.05);
  vec2 bf = uv - FEN; float bx = yon;
  float along = bf.x * sign(bx + 1e-4);
  float isin = exp(-pow(bf.y/(.006 + .05*max(along,0.)), 2.)) * smoothstep(0., .04, along) * exp(-along/(.9*max(.15, abs(bx)))) * (.25 + .75*abs(bx));
  col += vec3(1.,.86,.62) * isin * .22;
  col += vec3(1.,.8,.5) * exp(-dot(bf,bf)/.0015) * (.18 + .25*max(on,0.)*max(on,0.));
  vec2 ev = uv - vec2(-.70, kaya(-.70) - .002);
  if (abs(ev.x) < .028 && ev.y > -.012 && ev.y < .018 - abs(ev.x)*.5) col = vec3(.02,.022,.03);
  col = mix(col, vec3(1.,.7,.38), step(abs(ev.x-.007), .006)*step(abs(ev.y-.003), .004));
  col *= K;
  col *= 1. - .45*smoothstep(.5, 1.1, length(uv*vec2(.85,1.2)));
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
    gl.uniform1f(uD, cfg.kapak ? 1 : egri(INIS, t)); gl.uniform1f(uK, cfg.kapak ? 1.05 : giris); gl.uniform1f(uS, (cfg.fenerSn || 24));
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
