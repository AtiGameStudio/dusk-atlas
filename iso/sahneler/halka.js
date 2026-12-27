// Halka: gece suyunda yayılan halkalar (Dusk, uyku hipnozu). Damlaların arası cfg.ara [ilk, son] sn boyunca açılır: göz yavaşladıkça ekran da yavaşlar.
// Ses yok sayılır (damla sesi YOK, ortam pad). cfg.inis [[t,1..0]] = ışık. Kapak yazısını sahne çizer (thumb.hazir).
export async function kur(cfg) {
  const W = 1280, H = 720, GW = 960, GH = 540;
  const out = document.createElement('canvas'); out.width = W; out.height = H;
  const c = out.getContext('2d');
  const gc = document.createElement('canvas'); gc.width = GW; gc.height = GH;
  const gl = gc.getContext('webgl2', { preserveDrawingBuffer: true, antialias: false });
  const INIS = cfg.inis || [[0, 1], [cfg.sure, .45]], ARA = cfg.ara || [7, 16];
  const egri = (k, t) => { if (t <= k[0][0]) return k[0][1]; for (let i = 1; i < k.length; i++) if (t <= k[i][0]) { const a = k[i - 1], b = k[i]; return a[1] + (b[1] - a[1]) * (t - a[0]) / (b[0] - a[0]); } return k[k.length - 1][1]; };
  const vs = `#version 300 es
in vec2 p; void main(){ gl_Position = vec4(p,0.,1.); }`;
  const fs = `#version 300 es
precision highp float;
uniform vec2 R; uniform float T, K; uniform vec3 G[6]; out vec4 o;
float h(vec2 p){ p = fract(p*vec2(123.34,456.21)); p += dot(p,p+45.32); return fract(p.x*p.y); }
float n2(vec2 p){ vec2 i=floor(p), f=fract(p); f=f*f*(3.-2.*f);
  return mix(mix(h(i),h(i+vec2(1,0)),f.x), mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x), f.y); }
vec3 gok(vec3 d){ // yansıyan gece göğü: alçakta geniş ılık ışık + üstte soğuk hale
  float y = max(d.y, 0.);
  vec3 c = mix(vec3(.05,.10,.16), vec3(.006,.012,.03), smoothstep(0., .7, y));
  vec3 a = normalize(vec3(0., .34, 1.)); float m = max(dot(normalize(d), a), 0.);
  c += vec3(.95,.80,.55) * (pow(m, 900.)*1.6 + pow(m, 60.)*.28 + pow(m, 9.)*.07);
  c += vec3(.10,.35,.42) * pow(max(dot(normalize(d), normalize(vec3(-.55,.5,1.))), 0.), 14.) * .35;
  return c;
}
void main(){
  vec2 p = (gl_FragCoord.xy - .5*R) / R.y;
  vec3 g = normalize(vec3(p.x, p.y - .62, 1.05));               // suya yukarıdan bakan kamera
  float u = 1.5 / -g.y; vec2 w = g.xz * u; vec3 col = vec3(0.);
  vec2 e = vec2(0.);                                              // yüzey eğimi
  for (int i=0;i<6;i++){
    float yas = G[i].z; if (yas < 0.) continue;
    vec2 q = w - G[i].xy; float r = length(q) + 1e-4, rr = r - yas*.17;
    float zarf = exp(-rr*rr/(.02 + .006*yas)) * exp(-yas*.055) * smoothstep(0., 1.2, yas) / (1. + r*.5);
    e += q/r * cos(rr*26.) * zarf * .20;
  }
  e += (vec2(n2(w*2.2 + T*.05), n2(w*2.2 + 9. - T*.043)) - .5) * .022;
  vec3 nrm = normalize(vec3(-e.x, 1., -e.y));
  vec3 y = reflect(g, nrm); float fr = .25 + .75*pow(1. - max(dot(-g, nrm), 0.), 3.);
  col = gok(y) * fr * 1.9 + vec3(.004,.010,.018);
  col += vec3(.35,.62,.70) * clamp(dot(e, vec2(.3,-1.)), 0., 1.) * .55;
  float pus = smoothstep(3., 9., u); col = mix(col, vec3(.022,.045,.07), pus*.7);
  col *= K * (1. - .5*smoothstep(.45, 1.1, length(p*vec2(.8,1.1))));
  col += (h(gl_FragCoord.xy + fract(T*7.)*100.) - .5) * .010;
  o = vec4(pow(max(col, 0.), vec3(.95)), 1.);
}`;
  const sh = (tp, src) => { const s = gl.createShader(tp); gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s)); return s; };
  const pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, vs)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, fs)); gl.linkProgram(pr); gl.useProgram(pr);
  const bf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, bf); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  const lp = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(lp); gl.vertexAttribPointer(lp, 2, gl.FLOAT, false, 0, 0);
  const U = n => gl.getUniformLocation(pr, n);
  const uR = U('R'), uT = U('T'), uK = U('K'), uG = U('G');
  const DAM = []; { let t = -14, i = 0; const r = n => { const x = Math.sin(n * 127.1 + 3.7) * 43758.5453; return x - Math.floor(x); }; while (t < cfg.sure + 60) { DAM.push([(r(i) - .5) * 1.5, 1.75 + r(i + .5) * 1.3, t]); const u = Math.min(1, Math.max(0, t / (cfg.sure * .6))); t += ARA[0] + (ARA[1] - ARA[0]) * u; i++; } }
  gl.viewport(0, 0, GW, GH);
  const th = cfg.thumb || {};

  function ciz(t) {
    if (cfg.kapak) t = th.t || 40;
    gl.uniform2f(uR, GW, GH); gl.uniform1f(uT, t);
    gl.uniform1f(uK, cfg.kapak ? (th.k || 1.6) : egri(INIS, t) * (.65 + .35 * Math.min(1, t / 6)));
    let j = DAM.findIndex(d => d[2] > t); if (j < 0) j = DAM.length; const G = new Float32Array(18).fill(-1); for (let i = 0; i < 6; i++) { const d = DAM[j - 1 - i]; if (d) G.set([d[0], d[1], t - d[2]], i * 3); }
    gl.uniform3fv(uG, G);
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
