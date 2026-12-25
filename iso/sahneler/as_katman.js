// Asecko Studio · Her kare bir katman: videonun kareleri üst üste konunca heykel çıkar. 330 kare = 330 katman = 66 mm.
import { W, H, yeni, yazi, sm, kl, mix } from './dv_2d.js';
const FS = `precision highp float;uniform float z0,mod_,kes,aci,yuks,uzak;
float sm_(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float kap(vec3 p,vec3 a,vec3 b,float r){vec3 q=p-a,c=b-a;return length(q-c*clamp(dot(q,c)/dot(c,c),0.,1.))-r;}
float el(vec3 p,vec3 r){float k=length(p/r),m=length(p/(r*r));return k*(k-1.)/max(m,1e-4);}
float kutu(vec3 p,vec3 b,float r){vec3 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
float f(vec3 p){vec3 q=vec3(abs(p.x),p.yz);float d=kap(q,vec3(5.2,0.,4.),vec3(4.5,0.,27.),3.7);d=sm_(d,el(q-vec3(5.6,-2.4,2.3),vec3(3.6,6.4,2.9)),1.6);
d=sm_(d,el(p-vec3(0.,0.,35.5),vec3(9.6,6.9,12.2)),2.5);float kol=min(kap(q,vec3(9.2,.4,42.5),vec3(12.2,-1.5,33.),2.7),kap(q,vec3(12.2,-1.5,33.),vec3(8.4,-12.5,34.),2.3));d=sm_(d,kol,1.2);d=min(d,length(q-vec3(8.2,-13.4,34.2))-2.7);
d=min(d,kutu(p-vec3(0.,-16.,36.3),vec3(9.5,6.2,.9),.5));vec3 c=p-vec3(0.,-16.,40.2);float cr=length(c.xy);float fin=max(abs(cr-2.9)-.55,abs(c.z)-3.4);fin=min(fin,max(cr-2.9,abs(c.z+2.9)-.6));vec3 ku=c-vec3(3.6,0.,0.);fin=min(fin,length(vec2(length(ku.xz)-1.7,ku.y))-.5);d=min(d,fin);
d=sm_(d,kap(p,vec3(0.,0.,44.),vec3(0.,0.,48.5),4.2),1.5);float bas=el(p-vec3(0.,0.,54.5),vec3(7.9,7.7,8.9));bas=sm_(bas,length(p-vec3(0.,-8.2,54.))-1.7,.8);bas=min(bas,length(q-vec3(8.,.4,54.))-1.9);
bas=min(bas,kap(q,vec3(.9,-7.9,51.2),vec3(4.5,-6.7,50.2),1.15));bas=min(bas,kap(q,vec3(1.7,-7.4,58.4),vec3(4.4,-6.4,58.6),.75));bas=min(bas,length(q-vec3(2.9,-6.9,56.1))-1.25);float sac=max(el(p-vec3(0.,.9,55.6),vec3(8.7,8.4,9.3)),57.6-p.z-p.y*.75);sac=min(sac,kap(p,vec3(-3.,-3.5,63.),vec3(2.,-5.5,65.),1.6));return min(d,min(bas,sac));}
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
vec3 tabla(vec2 p){float g=h(floor(p*9.))*.5+h(floor(p*23.))*.5;vec3 c=vec3(.050,.053,.062)*(.75+.5*g);vec2 k=abs(fract(p/10.)-.5);float iz=smoothstep(.487,.495,max(k.x,k.y));return c+iz*.035;}
vec3 kesit(vec2 P){vec2 p=vec2((P.x-500.)/29.,(P.y-1050.)/29.-6.);p.y=p.y;float d=f(vec3(p,z0)),a=f(vec3(p,z0-.8));vec3 c=tabla(p);
float golge=smoothstep(4.,0.,f(vec3(p+vec2(-1.2,1.5),z0-.5)));c*=1.-.55*golge*step(0.,d);vec3 T=vec3(1.,.25,.02);if(a<0.)c=T*.17*(.8+.2*sin((p.x+p.y)*7.4));
if(d<0.){float w=.62,e=-d/w;if(e<3.){float u=fract(e)-.5;c=T*(.34+.85*sqrt(max(0.,1.-u*u*3.9)));c+=vec3(.5,.3,.15)*pow(max(0.,1.-abs(u+.12)*5.),2.)*.7;}else{float dir=mod(floor(z0/.8),2.)<1.?1.:-1.;float s=(p.x+p.y*dir)*.707/2.6;float u=(fract(s)-.5)*2.6/w;c=T*.13;if(abs(u)<.5)c=T*(.30+.75*sqrt(max(0.,1.-u*u*3.9)));}}
return c;}
vec3 nor(vec3 p){vec2 e=vec2(.05,0.);return normalize(vec3(f(p+e.xyy)-f(p-e.xyy),f(p+e.yxy)-f(p-e.yxy),f(p+e.yyx)-f(p-e.yyx)));}
float gd(vec3 p){return max(f(p),p.z-kes);}
vec3 heykel(vec2 P){vec2 u=(P-vec2(500.,1050.))/960.;vec3 hd=vec3(0.,-3.,27.),ro=hd+vec3(sin(aci)*cos(yuks),-cos(aci)*cos(yuks),sin(yuks))*uzak,w=normalize(hd-ro),r=normalize(cross(w,vec3(0,0,1))),y=cross(r,w),rd=normalize(w*2.6+u.x*r+u.y*y);float t=uzak*.45;bool v=false;for(int i=0;i<120;i++){vec3 p=ro+rd*t;float d=gd(p);if(d<.012){v=true;break;}t+=d*.82;if(t>uzak*2.)break;}
vec3 L=normalize(vec3(-.55,-.62,.75)),T=vec3(1.,.22,.02);float ty=-ro.z/rd.z;vec3 c=vec3(.018,.019,.024);if(!v&&ty>0.){vec3 p=ro+rd*ty;if(max(abs(p.x),abs(p.y+3.))<40.){c=tabla(p.xy)*1.7;float g=1.,s=.4;for(int i=0;i<40;i++){float d=gd(p+L*s);g=min(g,9.*d/s);s+=clamp(d,.25,3.);if(g<.01||s>90.)break;}c*=.25+.75*clamp(g,0.,1.);float ao=clamp(gd(p+vec3(0,0,.9))/1.6,0.,1.);c*=.5+.5*ao;}else c=vec3(.018,.019,.024);}
if(v){vec3 p=ro+rd*t;bool ust=p.z>kes-.05;vec3 N=ust?vec3(0,0,1):nor(p);if(ust){float d=f(p),e=-d/.62;float q=e<3.?fract(e)-.5:(fract((p.x+p.y)*.272)-.5)*4.19;c=T*(abs(q)<.5?.35+1.0*sqrt(max(0.,1.-q*q*3.9)):.12);}
else{float l=fract(p.z/.6)-.5;N=normalize(N+vec3(0,0,l*1.05));float g=1.,s=.35;for(int i=0;i<34;i++){float d=gd(p+N*.1+L*s);g=min(g,10.*d/s);s+=clamp(d,.2,3.);if(g<.01||s>60.)break;}g=clamp(g,0.,1.);float ao=clamp(gd(p+N*1.5)/1.5,.0,1.);vec3 hv=normalize(L-rd);c=T*(max(0.,dot(N,L))*g*1.25+.16*ao*(1.+N.z)+.10*ao*max(0.,dot(N,normalize(vec3(.9,-.2,.1)))))+vec3(1.,.8,.65)*pow(max(0.,dot(N,hv)),38.)*g*.42;}}
return c;}
void main(){vec3 c=vec3(0.);for(int i=0;i<4;i++){vec2 o=vec2(mod(float(i),2.),floor(float(i)/2.))*.5-.25;vec2 P=gl_FragCoord.xy+o;c+=mod_<.5?kesit(P):heykel(P);}c*=.25;c=c/(1.+c*.28);gl_FragColor=vec4(pow(c,vec3(.4545)),1.);}`;
export async function kur(cfg) {
  const [c, g] = yeni(), k = document.createElement('canvas'); k.width = W; k.height = H; const G = k.getContext('webgl', { preserveDrawingBuffer: true }), pr = G.createProgram(); for (const [t, s] of [[G.VERTEX_SHADER, 'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}'], [G.FRAGMENT_SHADER, FS]]) { const o = G.createShader(t); G.shaderSource(o, s); G.compileShader(o); if (!G.getShaderParameter(o, G.COMPILE_STATUS)) console.error(G.getShaderInfoLog(o)); G.attachShader(pr, o); } G.linkProgram(pr); G.useProgram(pr); G.bindBuffer(G.ARRAY_BUFFER, G.createBuffer()); G.bufferData(G.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), G.STATIC_DRAW); const L = G.getAttribLocation(pr, 'p'); G.enableVertexAttribArray(L); G.vertexAttribPointer(L, 2, G.FLOAT, false, 0, 0);
  const u = (a, v) => G.uniform1f(G.getUniformLocation(pr, a), v), F = 'Bahnschrift, sans-serif', { bas, kat, yig, sok } = cfg;
  function ciz(t) {
    const n = Math.max(1, Math.min(kat, Math.round((t - bas) * 30) + 1)), top = kat * .2; let h = top, md = 0;
    if (t < yig[0]) u('z0', n * .2); else { md = 1; h = t < yig[1] ? top * sm(yig[0] - .3, yig[1] + .3, t) : t < sok[0] ? 99 : top * (1 - lin2(sok[0], sok[1], t)); }
    const a = t - yig[0]; u('mod_', md); u('kes', Math.max(.2, h)); u('aci', -.75 + a * .17 + sm(yig[1], sok[0], t) * .35); u('yuks', mix(.62, .22, sm(yig[0], yig[1], t)) + .35 * sm(sok[0], sok[1], t)); u('uzak', mix(168, 156, sm(yig[1] - 1, yig[1] + 1, t))); G.drawArrays(G.TRIANGLES, 0, 3); g.drawImage(k, 0, 0);
    const kn = md ? Math.round(Math.min(top, Math.max(.2, h)) / .2) : n; g.textAlign = 'left'; g.fillStyle = '#ff6a1f'; g.font = `700 150px ${F}`; g.fillText(String(kn), 60, 330); g.fillStyle = '#e9ebee'; g.font = `400 46px ${F}`; g.fillText(md ? 'katman' : 'kare', 66, 392);
    yazi(g, t, cfg.yazi, { font: F, boy: 66, renk: '#ffffff', x: 60, y: 1400, en: 850, hiza: 'left', kalin: 600, orta: true });
  }
  const lin2 = (a, b, x) => kl((x - a) / (b - a));
  return { canvas: c, ciz };
}
