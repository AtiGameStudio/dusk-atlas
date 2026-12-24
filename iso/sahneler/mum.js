// Mum: karanlık taş bir nişte tek mum, yanında pirinç kâse; tütsü dumanı yavaşça kıvrılarak yükselir (frekans serisi, spiritüel).
// Işık mumun titremesiyle taş duvarda oynar. Figür yok. cfg.frekans.inis [[t,1..0]]: mum zamanla kısalır, ışık azalır.
// 960x540 WebGL → 1280x720 2D tuval; kapak modunda yazı (thumb.hazir).
export async function kur(cfg) {
  const W = 1280, H = 720, GW = 960, GH = 540;
  const out = document.createElement('canvas'); out.width = W; out.height = H;
  const c = out.getContext('2d');
  const gc = document.createElement('canvas'); gc.width = GW; gc.height = GH;
  const gl = gc.getContext('webgl2', { preserveDrawingBuffer: true, antialias: false });
  const F = cfg.frekans || {}, INIS = F.inis || [[0, 1], [cfg.sure, 1]];
  const egri = (k, t) => { if (t <= k[0][0]) return k[0][1]; for (let i = 1; i < k.length; i++) if (t <= k[i][0]) { const a = k[i - 1], b = k[i]; return a[1] + (b[1] - a[1]) * (t - a[0]) / (b[0] - a[0]); } return k[k.length - 1][1]; };
  const vs = `#version 300 es
in vec2 p; void main(){ gl_Position = vec4(p,0.,1.); }`;
  const fs = `#version 300 es
precision highp float;
uniform vec2 R; uniform float T, D, K, TT; out vec4 o;
float h(vec2 p){ p = fract(p*vec2(123.34,456.21)); p += dot(p,p+45.32); return fract(p.x*p.y); }
float n2(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f);
  return mix(mix(h(i),h(i+vec2(1,0)),f.x), mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x), f.y); }
float fbm(vec2 p){ float s=0., a=.5; mat2 m=mat2(1.6,1.2,-1.2,1.6); for(int i=0;i<5;i++){ s+=a*n2(p); p=m*p; a*=.5; } return s; }
float kutu(vec2 p, vec2 b){ vec2 d = abs(p) - b; return length(max(d,0.)) + min(max(d.x,d.y),0.); }
void main(){
  vec2 p = (gl_FragCoord.xy - .5*R) / R.y; float t = T;
  float tit = TT;                                    // titreme 0..1 (JS'den, yumuşak gürültü)
  float boy = mix(.10, .20, D);                      // mum boyu (zamanla kısalır)
  vec2 mumX = vec2(-.12, -.30);                      // mumun tabanı
  vec2 alev = mumX + vec2(.003*sin(t*1.3) + .004*(tit-.5), boy + .045);
  // taş niş: kemerli oyuk, dışı daha karanlık
  float nis = max(kutu(p - vec2(0., -.08), vec2(.42, .33)), -(p.y - .25)) ;
  float kemer = length((p - vec2(0., .25))*vec2(1., 1.25)) - .42;
  float ic = min(nis, max(kemer, -(p.y-.25)+0.));
  ic = p.y > .25 ? kemer : kutu(p - vec2(0., -.08), vec2(.42, .33));
  float tas = fbm(p*vec2(9., 14.) + 3.) * .6 + fbm(p*40.) * .4;
  // taş bloklar: yatay sıra derzleri
  float sy = p.y*6.2 + .15*fbm(p*3.), si = floor(sy), sira = abs(fract(sy) - .5);
  float gx = p.x*(2.6 + 1.6*h(vec2(si, 2.))) + h(vec2(si, 7.))*3. + .12*fbm(p*5. + si), gi = floor(gx);
  float derz = max(smoothstep(.44, .5, sira), smoothstep(.45, .5, abs(fract(gx) - .5)));
  float blokT = .75 + .5*h(vec2(gi, si));
  vec3 tasR = vec3(.21,.18,.155) * (.5 + .6*tas) * blokT * (1. - .55*derz);
  float isikMes = length((p - alev)*vec2(1., .8));
  float isik = (.9 + .25*(tit-.5)) * D * K / (1. + 14.*isikMes*isikMes);
  vec3 sicak = vec3(1., .62, .32);
  vec3 col = tasR * sicak * isik * 1.6;
  float icMask = smoothstep(.01, -.01, ic);
  col *= mix(.35, 1., icMask);                       // niş dışı duvar daha karanlık
  col += vec3(.012,.012,.02);
  // niş içi tavan gölgesi (yukarı doğru kararır)
  col *= mix(1., .55, smoothstep(-.1, .55, p.y) * icMask);
  // raf/taban taşı
  float raf = smoothstep(.006, 0., abs(p.y + .305) - .012) * step(abs(p.x), .44);
  col = mix(col, vec3(.26,.22,.19) * (.6 + .5*fbm(p*30.)) * sicak * isik * 2.2, raf);
  if (p.y < -.305) col *= .55 + .45*smoothstep(-.42, -.31, p.y);
  // mum gövdesi: krem balmumu, alevin altında içten parlayan üst kısım
  vec2 mq = p - (mumX + vec2(0., boy*.5));
  float mum = kutu(mq, vec2(.034, boy*.5));
  float mumM = smoothstep(.002, -.002, mum);
  float yan = .55 + .45*cos(mq.x/.034*1.4);
  float ust = smoothstep(-boy*.5, boy*.5, mq.y);
  vec3 balmumu = vec3(.86,.80,.70) * yan * (.18 + .55*D*K*(.35 + .65*ust)) + vec3(1.,.7,.4) * pow(ust, 6.) * .35 * K;
  col = mix(col, balmumu * mix(vec3(1.), sicak, .45), mumM);
  // fitil
  float fitil = smoothstep(.0025, 0., abs(p.x - alev.x + .001)) * step(mumX.y + boy, p.y) * step(p.y, mumX.y + boy + .022);
  col = mix(col, vec3(.05,.03,.02), fitil);
  // alev: damla şekli, mavi tabanlı, gürültüyle dalgalanır
  vec2 aq = p - alev; aq.x += .006*sin(aq.y*40. - t*6.)*smoothstep(-.02,.06,aq.y);
  float ay = aq.y / (.05 + .012*tit);
  float gen = .016 * (1. - smoothstep(-.6, 1., ay)) * smoothstep(-1.15, -.45, ay) * 1.6;
  float ad = length(vec2(aq.x / max(gen, .001), 0.)) ;
  float alevM = smoothstep(1., .55, ad) * step(-1.1, ay) * step(ay, 1.);
  vec3 alevR = mix(vec3(1.,.55,.18), vec3(1.,.95,.8), smoothstep(.0, .7, 1. - ad) * smoothstep(-.9, .2, ay));
  alevR = mix(vec3(.25,.35,.9), alevR, smoothstep(-1.05, -.75, ay));
  col = mix(col, alevR * 1.4, alevM * K);
  col += sicak * exp(-isikMes*isikMes/.004) * .35 * K + sicak * exp(-isikMes*isikMes/.05) * .08 * D * K;
  // pirinç kâse: sağda, mum ışığında parlayan kenar
  vec2 kq = p - vec2(.17, -.255);
  float kase = max(length(kq*vec2(1., 1.9)) - .1, kq.y - .03);
  float kaseM = smoothstep(.003, -.003, kase);
  float parl = pow(max(0., 1. - abs(kq.x + .04)/.05), 3.) * .8 + .25;
  vec3 piri = vec3(.55,.40,.2) * parl * (.25 + isik*1.1) * (.7 + .3*smoothstep(-.06, .03, kq.y));
  col = mix(col, piri, kaseM);
  float kenar = smoothstep(.006, 0., abs(length(vec2(kq.x, (kq.y - .03)*4.)) - .1)) * step(-.01, kq.y - .02);
  col += vec3(1.,.8,.5) * kenar * .35 * isik;
  // tütsü: kâsenin arkasındaki çubuktan yükselen duman (alan bükmeli, yukarı akan)
  vec2 ts = vec2(.30, -.18);
  float cub = smoothstep(.0018, 0., abs(p.x - ts.x - (p.y - ts.y)*.12)) * step(-.305, p.y) * step(p.y, ts.y);
  col = mix(col, vec3(.12,.06,.04), cub);
  col += vec3(1.,.3,.1) * exp(-dot(p-ts,p-ts)/.00002) * (.7+.3*sin(t*2.));
  float yuk = p.y - ts.y;
  if (yuk > 0.) {
    vec2 dq = vec2(p.x - ts.x, yuk);
    float kivr = fbm(vec2(dq.y*3. - t*.15, t*.03)) - .5;
    float x0 = kivr * .25 * yuk*2.2 + .05*sin(dq.y*6. - t*.4)*yuk;
    float gen2 = .004 + yuk*.06;
    float dm = exp(-pow(dq.x - x0, 2.)/(gen2*gen2));
    dm *= .6 + .8*fbm(vec2(dq.x*25., dq.y*12. - t*.6));
    dm *= smoothstep(.0, .05, yuk) * (1. - smoothstep(.35, .75, yuk));
    col += vec3(.6,.56,.55) * dm * (.07 + .3*isik);
  }
  // vinyet + gren
  col *= 1. - .6*smoothstep(.35, 1., length(p*vec2(.85,1.1)));
  col += (h(gl_FragCoord.xy + fract(t*7.)*100.) - .5) * .012;
  o = vec4(pow(max(col, 0.), vec3(.95)), 1.);
}`;
  const sh = (tp, src) => { const s = gl.createShader(tp); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; };
  const pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, vs)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, fs)); gl.linkProgram(pr); gl.useProgram(pr);
  const bf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, bf); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  const lp = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(lp); gl.vertexAttribPointer(lp, 2, gl.FLOAT, false, 0, 0);
  const U = n => gl.getUniformLocation(pr, n);
  const uR = U('R'), uT = U('T'), uD = U('D'), uK = U('K'), uTT = U('TT');
  gl.viewport(0, 0, GW, GH);
  const th = cfg.thumb || {};
  // titreme: deterministik yumuşak gürültü (t'ye bağlı)
  const hs = x => { const s = Math.sin(x * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s); };
  const yg = x => { const i = Math.floor(x), f = x - i, u = f * f * (3 - 2 * f); return hs(i) * (1 - u) + hs(i + 1) * u; };
  const titre = t => .5 * yg(t * 2.1) + .3 * yg(t * 5.3 + 9) + .2 * yg(t * 11.7 + 3);

  function ciz(t) {
    if (cfg.kapak) t = th.t || 40;
    gl.uniform2f(uR, GW, GH); gl.uniform1f(uT, t); gl.uniform1f(uTT, titre(t));
    gl.uniform1f(uD, cfg.kapak ? (th.d ?? 1) : egri(INIS, t)); gl.uniform1f(uK, cfg.kapak ? 1.1 : Math.min(1, t / 4));
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    c.imageSmoothingQuality = 'high'; c.filter = cfg.kapak ? 'brightness(1.5) contrast(1.12) saturate(1.15)' : 'none'; c.drawImage(gc, 0, 0, W, H); c.filter = 'none';
    if (cfg.kapak && th.lines) {
      c.textAlign = 'center'; c.textBaseline = 'alphabetic';
      th.lines.forEach(l => {
        c.font = `${l.bold ? 600 : 400} ${l.size * 2}px "Noto Serif", Georgia, serif`;
        if (c.letterSpacing !== undefined) c.letterSpacing = (l.spacing || 0) * 2 + 'px';
        c.shadowColor = 'rgba(0,0,0,.85)'; c.shadowBlur = 18;
        c.fillStyle = l.color || '#f6e8d2'; c.fillText(l.text, (l.x ? l.x * 2 : W / 2), l.y * 2);
      });
      if (th.badge) {
        c.shadowBlur = 0; c.font = '600 26px "Noto Serif", Georgia, serif'; if (c.letterSpacing !== undefined) c.letterSpacing = '3px';
        const w = c.measureText(th.badge).width + 34; c.fillStyle = 'rgba(12,8,6,.75)'; c.fillRect(W - w - 26, H - 70, w, 46);
        c.fillStyle = '#f6e8d2'; c.textAlign = 'center'; c.fillText(th.badge, W - w / 2 - 26, H - 37);
      }
    }
  }
  return { canvas: out, ciz };
}
