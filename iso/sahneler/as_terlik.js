// Asecko Studio · Bu ne? Terlik: 356 kare = 356 kesit. Acemi yapay zeka her kesite emin emin yanlış isim verir, üst üste konunca anne terliği çıkar.
import { W, H, yeni, yazi, sm, kl, mix } from './dv_2d.js';
const FS = `precision highp float;uniform float z0,mod_,kes,aci,yuks,uzak,egim,hz;
float sm_(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float kap(vec3 p,vec3 a,vec3 b,float r){vec3 q=p-a,c=b-a;return length(q-c*clamp(dot(q,c)/dot(c,c),0.,1.))-r;}
float kutu(vec3 p,vec3 b,float r){vec3 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
float halka(vec3 p,vec2 e,float R,float r){float z=p.z-dot(p.xy,e);return length(vec2(length(p.xy)-R,z))-r;}
float taban(vec2 q){q.x=abs(q.x);float h=30.5,r1=6.1,r2=8.9,b=(r1-r2)/h,a=sqrt(1.-b*b),k=dot(q,vec2(-b,a));if(k<0.)return length(q)-r1;if(k>a*h)return length(q-vec2(0.,h))-r2;return dot(q,vec2(a,b))-r1;}
float f(vec3 p){float R=length(p.xy),an=atan(p.y,p.x),fl=1.-smoothstep(0.,11.,p.z);
float kol=max((R-(6.9+4.2*fl*fl+cos(an*9.)*(.35+1.9*fl)))*.6,abs(p.z-5.5)-5.5);
vec3 e=p;e.y*=1.18;float d=min(kol,kap(e,vec3(0.,0.,5.),vec3(0.,.6,25.),mix(5.5,4.5,smoothstep(8.,22.,p.z)))*.85);
d=min(d,halka(p-vec3(1.2,0.,14.6),vec2(.10,.05),7.1,.75));d=min(d,halka(p-vec3(-1.1,.5,17.3),vec2(-.12,.08),7.1,.75));d=min(d,halka(p-vec3(.6,-.8,20.2),vec2(.05,-.14),7.0,.75));
float el=sm_(kap(e,vec3(0.,.6,22.),vec3(0.,4.,27.),4.6)*.85,kutu(p-vec3(0.,4.9,33.6),vec3(8.2,3.0,8.2),2.9),3.);
for(int i=0;i<4;i++){float z=27.6+float(i)*4.05,s=i==0?-1.5:0.;float g=min(kap(p,vec3(7.6,3.5,z),vec3(8.4,-3.2,z),2.0),kap(p,vec3(8.4,-3.2,z),vec3(-3.6-s,-4.3,z),2.0));el=sm_(el,g,.7);}
el=sm_(el,min(kap(p,vec3(-7.4,4.,30.),vec3(-8.6,-2.,36.5),2.3),kap(p,vec3(-8.6,-2.,36.5),vec3(-3.,-4.2,43.4),2.1)),.8);d=min(d,el);
vec3 q=p;q.y+=.0035*(p.z-44.)*(p.z-44.)-.4;float t=taban(vec2(q.x,q.z-31.6));vec2 w=vec2(t+.6,abs(q.y)-1.05);float ta=length(max(w,0.))+min(max(w.x,w.y),0.)-.6;d=min(d,ta);
float hw=8.3+.05*(p.z-58.);vec2 k=vec2(q.x/hw,(q.y)/9.2);float kl_=length(k);float ba=max((abs(kl_-1.)*8.3-.62)*.8,max(q.y,abs(p.z-59.-.12*q.y)-5.6))-.25;d=min(d,ba);
vec3 o=p-vec3(0.,-11.6,59.5);float po=length(o)-3.1-.28*sin(o.x*4.)*sin(o.y*4.)*sin(o.z*4.);d=min(d,po*.75);return max(d,-p.z);}
float ag(vec2 p){vec2 a=mod(floor(p/6.),2.);return (a.x+a.y)*.5;}
vec3 tabla(vec2 p){float g=ag(p);vec3 c=mix(vec3(.80,.74,.60),vec3(.05,.33,.31),g);float d=.93+.07*sin(p.x*14.)*sin(p.y*14.);return c*d;}
const vec3 T=vec3(.93,.075,.22);
vec3 kesit(vec2 P){vec2 p=vec2((P.x-500.)/27.,(P.y-1010.)/27.-3.);float d=f(vec3(p,z0)),a=f(vec3(p,max(0.,z0-.8)));vec3 c=tabla(p);
float g=smoothstep(5.,0.,f(vec3(p+vec2(-1.3,1.6),z0)));c*=1.-.6*g*step(0.,d);if(a<0.)c=T*.35*(.8+.2*sin((p.x+p.y)*7.4));
if(d<0.){float w=.62,e=-d/w;if(e<2.){float u=fract(e)-.5;c=T*(.45+.75*sqrt(max(0.,1.-u*u*3.9)))+vec3(.35)*pow(max(0.,1.-abs(u+.12)*5.),2.);}else{float s=mod(floor(z0/.8),2.)<1.?1.:-1.;vec2 y=p/2.3;float u=min(abs(fract(y.x+y.y*.577)-.5),abs(fract(y.y*1.155)-.5));c=T*(.30+.62*smoothstep(.16,.10,u));}}
return c;}
vec3 don(vec3 p){float c=cos(egim),s=sin(egim);return vec3(p.x,c*p.y-s*p.z,s*p.y+c*p.z);}
float gd(vec3 p){p=don(p);return max(f(p),p.z-kes);}
vec3 nor(vec3 p){vec2 e=vec2(.05,0.);return normalize(vec3(gd(p+e.xyy)-gd(p-e.xyy),gd(p+e.yxy)-gd(p-e.yxy),gd(p+e.yyx)-gd(p-e.yyx)));}
vec3 heykel(vec2 P){vec2 u=(P-vec2(500.,1010.))/960.;vec3 hd=vec3(0.,-2.,hz),ro=hd+vec3(sin(aci)*cos(yuks),-cos(aci)*cos(yuks),sin(yuks))*uzak,w=normalize(hd-ro),r=normalize(cross(w,vec3(0,0,1))),y=cross(r,w),rd=normalize(w*2.6+u.x*r+u.y*y);float t=1.;bool v=false;for(int i=0;i<170;i++){vec3 p=ro+rd*t;float d=gd(p);if(d<.012){v=true;break;}t+=d*.8;if(t>uzak*2.2)break;}
vec3 L=normalize(vec3(-.55,-.62,.95));vec3 bos=mix(vec3(.80,.60,.40),vec3(.93,.80,.62),clamp(P.y/1920.,0.,1.));vec3 c=bos;float ty=-ro.z/rd.z;if(!v&&ty>0.&&ty<900.){vec3 p=ro+rd*ty;c=tabla(p.xy);float g=1.,s=.4;for(int i=0;i<40;i++){float d=gd(p+L*s);g=min(g,8.*d/s);s+=clamp(d,.25,3.);if(g<.01||s>100.)break;}c*=.35+.65*clamp(g,0.,1.);c*=.55+.45*clamp(gd(p+vec3(0,0,.9))/1.6,0.,1.);c=mix(c,bos,smoothstep(60.,240.,length(p.xy)));}
if(v){vec3 p=ro+rd*t,m=don(p);bool ust=m.z>kes-.05;vec3 N=nor(p);if(ust){vec2 y=m.xy/2.3;float q=min(abs(fract(y.x+y.y*.577)-.5),abs(fract(y.y*1.155)-.5)),d=f(m);c=T*(d>-1.2?1.:.3+.62*smoothstep(.16,.1,q));}
else{float l=fract(m.z/.6)-.5;N=normalize(N+vec3(0,0,l*.8));float g=1.,s=.35;for(int i=0;i<34;i++){float d=gd(p+N*.1+L*s);g=min(g,10.*d/s);s+=clamp(d,.2,3.);if(g<.01||s>70.)break;}g=clamp(g,0.,1.);float ao=clamp(gd(p+N*1.5)/1.5,.0,1.);vec3 hv=normalize(L-rd);c=T*(max(0.,dot(N,L))*g*1.1+.34*ao*(1.1+N.z*.6)+.16*ao*max(0.,dot(N,normalize(vec3(.9,-.2,.1)))))+vec3(1.,.9,.85)*pow(max(0.,dot(N,hv)),40.)*g*.4;}}
return c;}
void main(){vec3 c=vec3(0.);for(int i=0;i<4;i++){vec2 o=vec2(mod(float(i),2.),floor(float(i)/2.))*.5-.25;vec2 P=(gl_FragCoord.xy+o)*vec2(1.,1.);c+=mod_<.5?kesit(P):heykel(P);}c*=.25;gl_FragColor=vec4(pow(clamp(c,0.,1.),vec3(.4545)),1.);}`;
export async function kur(cfg) {
  const [c, g] = yeni(), k = document.createElement('canvas'); k.width = W; k.height = H; const G = k.getContext('webgl', { preserveDrawingBuffer: true }), pr = G.createProgram(); for (const [t, s] of [[G.VERTEX_SHADER, 'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}'], [G.FRAGMENT_SHADER, FS]]) { const o = G.createShader(t); G.shaderSource(o, s); G.compileShader(o); if (!G.getShaderParameter(o, G.COMPILE_STATUS)) console.error(G.getShaderInfoLog(o)); G.attachShader(pr, o); } G.linkProgram(pr); G.useProgram(pr); G.bindBuffer(G.ARRAY_BUFFER, G.createBuffer()); G.bufferData(G.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), G.STATIC_DRAW); const L = G.getAttribLocation(pr, 'p'); G.enableVertexAttribArray(L); G.vertexAttribPointer(L, 2, G.FLOAT, false, 0, 0);
  const u = (a, v) => G.uniform1f(G.getUniformLocation(pr, a), v), F = '"Trebuchet MS", sans-serif', { bas, kat, yig, sal, tahmin } = cfg, KN = kat / 30, IN = '#2a1a16';
  const m = document.createElement('canvas'); m.width = 108; m.height = 192; const M = m.getContext('2d', { willReadFrequently: true });
  // Kesitin çevresine gerçek sınır kutusu: pembe piksellerden ölçülür
  function kutu() { M.drawImage(k, 0, 0, 108, 192); const d = M.getImageData(0, 0, 108, 192).data; let a = 108, b = 192, e = 0, f = 0; for (let y = 0; y < 192; y++) for (let x = 0; x < 108; x++) { const i = (y * 108 + x) * 4; if (d[i] - d[i + 1] > 70 && d[i] - d[i + 2] > 25) { a = Math.min(a, x); e = Math.max(e, x); b = Math.min(b, y); f = Math.max(f, y); } } return [a * 10 - 26, b * 10 - 26, (e - a + 1) * 10 + 52, (f - b + 1) * 10 + 52]; }
  function etiket(x, y, w, h, s, renk) {
    const n = 46; g.strokeStyle = renk; g.lineWidth = 9; g.beginPath(); for (const [px, py, dx, dy] of [[x, y, 1, 1], [x + w, y, -1, 1], [x, y + h, 1, -1], [x + w, y + h, -1, -1]]) { g.moveTo(px + dx * n, py); g.lineTo(px, py); g.lineTo(px, py + dy * n); } g.stroke();
    g.font = `700 60px ${F}`; const tw = g.measureText(s).width + 44, tx = kl((x + w / 2 - tw / 2 - 60) / 1000) * 1000 + 60, bx = Math.min(tx, 930 - tw), by = y - 108; g.fillStyle = renk; g.fillRect(bx, by, tw, 88); g.fillStyle = '#fff8e8'; g.textAlign = 'left'; g.fillText(s, bx + 22, by + 64);
  }
  function ciz(t) {
    const n = Math.max(1, Math.min(kat, Math.round((t - bas) * 30) + 1)), top = kat * .2; let h = top, md = 0;
    if (t < yig[0]) u('z0', n * .2); else { md = 1; h = t < yig[1] ? top * sm(yig[0] - .3, yig[1] + .3, t) : 99; }
    const geri = sm(sal[0], sal[1], t), il = Math.min(.935, (t - sal[1]) / (sal[2] - sal[1])) * (t > sal[1]), e = .42 * geri * (1 - il) - 1.2 * il * il;
    u('mod_', md); u('kes', Math.max(.2, h)); u('egim', e); u('hz', mix(33, 27, il)); u('aci', mix(-1.0, .32, sm(yig[0], yig[1] + 2.6, t)) * (1 - geri)); u('yuks', mix(.62, .16, sm(yig[0], yig[1], t)) - .06 * il); u('uzak', mix(mix(200, 176, sm(yig[0], yig[1], t)), 80, il * il)); G.drawArrays(G.TRIANGLES, 0, 3); g.drawImage(k, 0, 0);
    if (t > sal[2]) { const a = t - sal[2]; const s = 26 * Math.exp(-a * 7) * Math.sin(a * 70); g.drawImage(k, s, -s * .7); if (a > .42) { g.fillStyle = '#17110f'; g.fillRect(0, 0, W, H); etiket(150, 700, 700, 420, 'yapay zeka cevap vermiyor', '#c8102e'); } }
    const kn = md ? Math.round(Math.min(top, Math.max(.2, h)) / .2) : n;
    if (t < yig[1] + .5) { g.textAlign = 'left'; g.fillStyle = '#fff8e8'; g.fillRect(48, 196, 330, 190); g.fillStyle = IN; g.font = `700 124px ${F}`; g.fillText(String(kn), 70, 312); g.font = `400 42px ${F}`; g.fillText(md ? 'katman' : 'kare', 74, 364); }
    const s = [...tahmin].reverse().find(q => t >= q[0]);
    if (!md && s) etiket(...kutu(), `${s[1]} %${Math.min(s[2], Math.round(s[2] * (.55 + .45 * kl((t - s[0]) / .35))))}`, '#1238c8');
    if (t > yig[1] + .5 && t < sal[1]) etiket(215, 340, 570, 1100, t < 18.7 ? 'anne terliği %100' : 'KAÇ %100', t < 18.7 ? '#1238c8' : '#c8102e');
    yazi(g, t, cfg.yazi, { font: F, boy: 62, renk: '#2a1a16', x: 74, y: 1470, en: 760, hiza: 'left', kalin: 700, orta: true, zemin: '#fff8e8', pay: 24, kose: 0 });
  }
  return { canvas: c, ciz };
}
