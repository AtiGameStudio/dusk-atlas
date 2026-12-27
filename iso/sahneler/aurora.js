// Aurora: donmuş göl, kuzey ışıkları, çam sırtı, sıcak kulübe ışığı, hafif kar. Yağmur yok.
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
const float UFUK = -.07;
vec3 gok(vec2 uv, float t, float d, float ref){
  float y = uv.y - UFUK;
  vec3 col = mix(vec3(.05,.11,.17), vec3(.008,.014,.04), smoothstep(0., .5, y));
  col = mix(col, mix(vec3(.16,.13,.22), col, .55+.45*(1.-d)), exp(-y*9.)*.6*d);   // ufukta alacakaranlık kalıntısı
  col += vec3(.85,.9,1.) * yildiz(uv, t) * (1.-ref*.5) * smoothstep(.0,.15,y);
  // kuzey ışıkları: 3 perde, yavaş dalgalanan alt kenar, dikey ışın dokusu
  float A = 0.;
  vec3 ac = vec3(0.);
  for (int i=0;i<3;i++){
    float fi = float(i);
    float x = uv.x*(1.1+.35*fi) + fi*3.7;
    float tab = .07 + .09*fi + .11*(fbm1(x*1.3 + t*.012 + fi) - .5) + .03*sin(x*2.2 + t*.03 + fi);
    float dy = y - tab;
    float perde = smoothstep(-.012, .02, dy) * exp(-max(dy,0.)/(.10+.04*fi));
    float isin = .45 + .55*pow(n2(vec2(x*28. + 3.*sin(t*.02+fi), t*.045 + fi*9.)), 2.);
    float yog = (.55 + .45*fbm1(x*.7 - t*.008 + fi*5.)) * smoothstep(.15,.55,fbm1(x*.45 + t*.004 + fi*2.));
    float a = perde * isin * yog * (fi==0.?1.:.6);
    vec3 renk = mix(vec3(.15,.95,.55), vec3(.55,.25,.85), smoothstep(.02, .22, dy + .05*fi));
    ac += renk * a; A += a;
  }
  col += ac * .95 * (.55 + .45*(1.-d*.6)) * (K > 1.01 ? 1.7 : 1.);
  return col;
}
float sirt(float x){ return UFUK + .035 + .11*fbm1(x*2.3 + 4.) + .05*fbm1(x*6.1); }
float camlar(float x){ // çam sırtı: kıyıdaki sivri ağaçlar
  float g = x*38., id = floor(g), f = fract(g) - .5 - (h1(id*3.1)-.5)*.35;
  float kume = .35 + .65*smoothstep(.2, .55, n1(x*2.6 + 1.3));                 // ağaç kümeleri ve boşluklar
  float hh = (.012 + .05*pow(h1(id*1.7+2.), 1.4)) * kume;
  float kat = 1. - .18*fract((1.-abs(f)*2.)*3.5);                     // çam katmanları (hafif basamak)
  float ince = .55 + .5*h1(id*7.3);
  return UFUK + max(hh*(1.-abs(f)*2./ince)*kat, 0.) + .003 + .004*n1(x*20.);
}
void main(){
  vec2 uv = (gl_FragCoord.xy - .5*R) / R.y; float t = T, d = D;
  vec3 col;
  if (uv.y > UFUK){
    col = gok(uv, t, d, 0.);
    float s = sirt(uv.x);
    if (uv.y < s) { float kar = smoothstep(.35, .75, fbm(vec2(uv.x*9., uv.y*16.))); col = mix(vec3(.03,.05,.09), vec3(.10,.14,.2), kar*smoothstep(UFUK, s, uv.y)*.8) * (.8+.3*d); col += vec3(.02,.06,.05)*.5; }
    if (uv.y < camlar(uv.x)) col = vec3(.008,.014,.022);
    // kulübe (sol kıyı): sıcak pencere
    vec2 kb = uv - vec2(-.52, UFUK + .006);
    if (abs(kb.x) < .032 && kb.y < .026 - abs(kb.x)*.6 && kb.y > 0.) col = vec3(.012,.016,.024);
    if (abs(kb.x-.016) < .003 && kb.y > .012 && kb.y < .03) col = vec3(.012,.016,.024);
    float pen = step(abs(kb.x+.008), .006) * step(abs(kb.y-.009), .005) + step(abs(kb.x-.012), .004) * step(abs(kb.y-.009), .005);
    col = mix(col, vec3(1.,.72,.38)*1.3, pen);
    col += vec3(1.,.6,.3) * exp(-dot(kb,kb)/.0012) * .10;
  } else {
    // donmuş göl: buz üstünde bulanık yansıma + kar lekeleri + çatlak çizgileri
    float yy = UFUK - uv.y; float der = yy / .43;
    vec2 m = vec2(uv.x + .006*(n2(vec2(uv.x*8., yy*40.)) - .5), UFUK + yy*(1. + .15*n2(uv*vec2(3., 30.))));
    vec3 ref = gok(m, t, d, 1.);
    if (m.y < camlar(m.x)) ref = vec3(.008,.014,.022);
    vec2 kb = m - vec2(-.52, UFUK + .008); ref += vec3(1.,.6,.3) * exp(-dot(kb*vec2(1.,.6),kb*vec2(1.,.6))/.0009) * .35;
    float buz = .45 + .25*fbm(uv*vec2(4., 14.));
    float kar = smoothstep(.55, .75, fbm(uv*vec2(3., 11.) + 2.)) * smoothstep(.0, .25, der);
    col = ref * buz * .9;
    col = mix(col, vec3(.13,.17,.24) * (.7+.3*d) + ref*.15, kar*.7);
    float cat = exp(-pow((fbm(uv*vec2(6., 20.)) - .5)*140., 2.)) * smoothstep(.05,.3,der);
    col += vec3(.25,.35,.45) * cat * .04;
  }
  // hafif kar taneleri (3 katman, yavaş)
  for (int L=0; L<3; L++){ float fl = float(L); float sc = 18. + fl*14.;
    vec2 g = uv*sc + vec2(sin(t*.15 + fl)*.8 + t*.05*(1.+fl), t*(.18 + .07*fl)*sc*.06);
    vec2 id = floor(g), f = fract(g) - .5; float r = h(id + fl*7.);
    vec2 off = vec2(h(id+1.3), h(id+5.1)) - .5;
    col += vec3(.75,.8,.9) * step(.86, r) * exp(-dot(f-off*.6, f-off*.6)/(.004 + fl*.0015)) * (.18 - fl*.04);
  }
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
    gl.uniform1f(uD, cfg.kapak ? 1 : egri(INIS, t)); gl.uniform1f(uK, cfg.kapak ? 1.05 : giris); gl.uniform1f(uS, 1);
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
