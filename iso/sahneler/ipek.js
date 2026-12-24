// İpek: şafak ışığında yavaşça akan ipek/ışık şeritleri (frekans serisi, odak). Yağmur yok, figür yok.
// Sabit merkez yok: göz bir yere takılmasın, çevresel görüş için sakin akış. cfg.frekans.inis [[t,0..1]] = renk sıcaklığı (gece mavisi → şafak altını).
// 960x540 WebGL → 1280x720 2D tuval; kapak modunda yazı (thumb.hazir).
export async function kur(cfg) {
  const W = 1280, H = 720, GW = 960, GH = 540;
  const out = document.createElement('canvas'); out.width = W; out.height = H;
  const c = out.getContext('2d');
  const gc = document.createElement('canvas'); gc.width = GW; gc.height = GH;
  const gl = gc.getContext('webgl2', { preserveDrawingBuffer: true, antialias: false });
  const F = cfg.frekans || {}, INIS = F.inis || [[0, 0], [cfg.sure, 1]];
  const egri = (k, t) => { if (t <= k[0][0]) return k[0][1]; for (let i = 1; i < k.length; i++) if (t <= k[i][0]) { const a = k[i - 1], b = k[i]; return a[1] + (b[1] - a[1]) * (t - a[0]) / (b[0] - a[0]); } return k[k.length - 1][1]; };
  const vs = `#version 300 es
in vec2 p; void main(){ gl_Position = vec4(p,0.,1.); }`;
  const fs = `#version 300 es
precision highp float;
uniform vec2 R; uniform float T, D, K; out vec4 o;
float h(vec2 p){ p = fract(p*vec2(123.34,456.21)); p += dot(p,p+45.32); return fract(p.x*p.y); }
float n2(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f);
  return mix(mix(h(i),h(i+vec2(1,0)),f.x), mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x), f.y); }
float fbm(vec2 p){ float s=0., a=.5; mat2 m=mat2(1.6,1.2,-1.2,1.6); for(int i=0;i<4;i++){ s+=a*n2(p); p=m*p; a*=.5; } return s; }
void main(){
  vec2 uv = gl_FragCoord.xy / R; vec2 p = (gl_FragCoord.xy - .5*R) / R.y;
  float t = T;
  // gök: alt sıcak, üst serin (D ile ısınır)
  vec3 ust = mix(vec3(.02,.03,.08), vec3(.10,.10,.20), D), alt = mix(vec3(.05,.06,.14), vec3(.42,.24,.20), D);
  vec3 col = mix(alt, ust, smoothstep(-.1, .9, uv.y));
  col += vec3(.06,.04,.08) * fbm(p*2. + vec2(t*.01, 0.));
  // şafak güneşi: saat boyunca ufuktan yavaşça yükselir (D), etrafında geniş ılık hale
  vec2 gs = vec2(.18, -.62 + .42*D); float gd = length(p - gs);
  vec3 gr = mix(vec3(.55,.35,.55), vec3(1.,.66,.38), D);
  col += gr * exp(-gd*gd/.11) * (.12 + .5*D);
  col += vec3(1.,.74,.5) * smoothstep(.06, .03, gd) * (.15 + .4*D) + vec3(1.,.6,.4) * exp(-gd*gd/.006) * (.1 + .25*D);
  col += gr * exp(-pow(p.y - (-.36), 2.)/.004) * (.05 + .2*D);   // ufuk pusu
  // ipek şeritleri: her biri yavaş dalgalanan bir eğri, ince parlak kenar + yumuşak gövde
  for (int i=0;i<7;i++){
    float fi = float(i), sp = .018 + .006*fi;
    float y0 = -.32 + fi*.105;
    float y = y0 + .10*sin(p.x*(1.3+.25*fi) + t*sp*3. + fi*1.7) + .05*sin(p.x*(2.9-.2*fi) - t*sp*2.1 + fi) + .04*(fbm(vec2(p.x*1.2 + t*sp, fi*3.1)) - .5);
    float d = p.y - y;
    float kal = .018 + .012*sin(p.x*1.7 + fi + t*.02);
    float govde = exp(-d*d/(kal*kal*6.)) * .22;
    float kenar = exp(-pow(d - kal, 2.)/(.0000045 + .000002*fi));
    vec3 renk = mix(vec3(.45,.55,.95), vec3(1.,.72,.45), clamp(D*.9 + .25*sin(fi*1.3) + .1, 0., 1.));
    renk = mix(renk, vec3(.85,.6,.9), .25*sin(fi*2.1 + t*.003)*.5 + .12);
    float isik = .6 + .4*sin(p.x*2. - t*.05*(1.+fi*.1) + fi*2.);
    col += renk * (govde + kenar*.55) * isik * K;
  }
  // havada asılı ince toz (çok yavaş yükselir)
  vec2 g = vec2(p.x*60., p.y*60. - t*.35); vec2 id = floor(g), f = fract(g) - .5;
  float r = h(id), s = smoothstep(.965, 1., r) * exp(-dot(f - (vec2(h(id+2.), h(id+5.)) - .5)*.6, f - (vec2(h(id+2.), h(id+5.)) - .5)*.6) / .02);
  col += vec3(1.,.9,.8) * s * .35 * (.5+.5*sin(t*.5 + r*50.)) * K;
  col *= 1. - .45*smoothstep(.5, 1.1, length(p*vec2(.85,1.2)));
  col += (h(gl_FragCoord.xy + fract(t*7.)*100.) - .5) * .012;
  o = vec4(pow(max(col, 0.), vec3(1.05)), 1.);
}`;
  const sh = (tp, src) => { const s = gl.createShader(tp); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; };
  const pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, vs)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, fs)); gl.linkProgram(pr); gl.useProgram(pr);
  const bf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, bf); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  const lp = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(lp); gl.vertexAttribPointer(lp, 2, gl.FLOAT, false, 0, 0);
  const U = n => gl.getUniformLocation(pr, n);
  const uR = U('R'), uT = U('T'), uD = U('D'), uK = U('K');
  gl.viewport(0, 0, GW, GH);
  const th = cfg.thumb || {};

  function ciz(t) {
    if (cfg.kapak) t = th.t || 40;
    gl.uniform2f(uR, GW, GH); gl.uniform1f(uT, t);
    gl.uniform1f(uD, cfg.kapak ? (th.d ?? .8) : egri(INIS, t)); gl.uniform1f(uK, cfg.kapak ? 1.2 : Math.min(1, t / 6));
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    c.imageSmoothingQuality = 'high'; c.drawImage(gc, 0, 0, W, H);
    if (cfg.kapak && th.lines) {
      c.textAlign = 'center'; c.textBaseline = 'alphabetic';
      th.lines.forEach(l => {
        c.font = `${l.bold ? 600 : 400} ${l.size * 2}px "Noto Serif", Georgia, serif`;
        if (c.letterSpacing !== undefined) c.letterSpacing = (l.spacing || 0) * 2 + 'px';
        c.shadowColor = 'rgba(0,0,0,.8)'; c.shadowBlur = 18;
        c.fillStyle = l.color || '#f6ecdc'; c.fillText(l.text, W / 2, l.y * 2);
      });
      if (th.badge) {
        c.shadowBlur = 0; c.font = '600 26px "Noto Serif", Georgia, serif'; if (c.letterSpacing !== undefined) c.letterSpacing = '3px';
        const w = c.measureText(th.badge).width + 34; c.fillStyle = 'rgba(10,8,20,.7)'; c.fillRect(W - w - 26, H - 70, w, 46);
        c.fillStyle = '#f6ecdc'; c.textAlign = 'center'; c.fillText(th.badge, W - w / 2 - 26, H - 37);
      }
    }
  }
  return { canvas: out, ciz };
}
