// Sandalye evrimi: çubuk yığını, üstüne kendini bırakan gevşek müdür. Kural: 5 sn sonra kalçası 45 cm civarında ve gövdesi dik dursun, az çubuk kullan.
// node asecko/fizik/sandalye.js <çıktı.json> <tohum> <nesil>
const P=require('planck'),V=P.Vec2,fs=require('fs'); let s=+process.argv[3]||1; const rn=()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s/4294967296},ga=()=>Math.sqrt(-2*Math.log(rn()+1e-9))*Math.cos(6.283*rn());
const T=.018,DT=1/120, sik=(v,a,b)=>Math.max(a,Math.min(b,v)), nok=()=>[(rn()-.5)*1.1,.02+rn()*1.1];
// gen: [[x,y,bağlandığı düğüm], ...]; ilk düğüm kök
const yeni=()=>{const n=3+Math.floor(rn()*4),g=[[...nok(),0]];for(let i=1;i<n;i++)g.push([...nok(),Math.floor(rn()*i)]);return g};
const degis=g=>{g=g.map(a=>a.slice());const r=rn();if(r<.16&&g.length<9)g.push([...nok(),Math.floor(rn()*g.length)]);else if(r<.30&&g.length>3){const i=1+Math.floor(rn()*(g.length-1));if(!g.some(a=>a!==g[i]&&a[2]===i&&g.indexOf(a)>i)){g.splice(i,1);g.forEach((a,j)=>{if(a[2]>i)a[2]--;if(a[2]>=j&&j)a[2]=j-1})}}else if(r<.38){const i=1+Math.floor(rn()*(g.length-1));g[i][2]=Math.floor(rn()*i)}
 const k=rn()<.5?.03:.12;g.forEach(a=>{if(rn()<.45){a[0]=sik(a[0]+ga()*k,-.6,.6);a[1]=sik(a[1]+ga()*k,.02,1.2)}});return g};
const boy=g=>g.slice(1).reduce((t,a)=>t+Math.hypot(a[0]-g[a[2]][0],a[1]-g[a[2]][1]),0);
function dene(g,o={}){const w=new P.World({gravity:V(0,-9.81)});w.createBody().createFixture(new P.Edge(V(-6,0),V(6,0)),{friction:.8});
 const m=Math.min(...g.map(a=>a[1]))-T; const c=w.createDynamicBody({position:V(0,-m)});for(let i=1;i<g.length;i++){const a=g[i],b=g[a[2]],L=Math.hypot(a[0]-b[0],a[1]-b[1]);if(L<.03)continue;c.createFixture(new P.Box(L/2+T,T,V((a[0]+b[0])/2,(a[1]+b[1])/2),Math.atan2(a[1]-b[1],a[0]-b[0])),{density:260,friction:.75})}
 for(let i=0;i<150;i++)w.step(DT,6,4); const B=[],ust=1.32; const kt=(x,y,hw,hh,kg,sh)=>{const b=w.createDynamicBody({position:V(x,y),angularDamping:.6});b.createFixture(sh||new P.Box(hw,hh),{density:sh?kg/(Math.PI*sh.m_radius**2):kg/(4*hw*hh),friction:.7,filterGroupIndex:-1});B.push(b);return b};
 const gv=kt(0,ust+.29,.11,.29,40);gv.createFixture(new P.Circle(V(.02,.45),.12),{density:110,friction:.5,filterGroupIndex:-1});const us=kt(.21,ust+.05,.24,.065,16),al=kt(.42,ust-.19,.05,.23,8),ay=kt(.47,ust-.44,.12,.035,2.5);
 const J=(a,b,x,y,l,u,tq)=>w.createJoint(new P.RevoluteJoint({enableLimit:true,lowerAngle:l,upperAngle:u,enableMotor:true,maxMotorTorque:tq,motorSpeed:0},a,b,V(x,y)));J(gv,us,0,ust+.05,-1.2,.45,7);J(us,al,.42,ust+.03,-.9,1.2,4);J(al,ay,.42,ust-.42,-.4,.4,3);
 const iz=[],N=Math.round((o.sure||5)/DT);let top=0,n=0;for(let i=0;i<N;i++){w.step(DT,8,6);if(o.iz&&i%4===0)iz.push([c,...B].map(b=>{const p=b.getPosition();return[+p.x.toFixed(3),+p.y.toFixed(3),+b.getAngle().toFixed(3)]}));if(i>N*.55){const h=gv.getWorldPoint(V(0,-.24)).y,a=gv.getAngle();top+=Math.exp(-(((h-.5)/.16)**2))*(.35+.65*Math.exp(-((a/.38)**2)));n++}}
 const son=gv.getLinearVelocity().length();return{puan:top/n-.035*boy(g)-(son>.05?.05:0),oturma:top/n,iz,aci:gv.getAngle(),h:gv.getWorldPoint(V(0,-.24)).y}}
module.exports={dene,boy};
if(require.main===module){const t0=Date.now();let P0=Array.from({length:60},yeni).map(g=>({g,...dene(g)})),n=60;const G=[];const NES=+process.argv[4]||60;const ilk=P0.slice(0,12).map(x=>x.g);
 for(let k=0;k<=NES;k++){P0.sort((a,b)=>b.puan-a.puan);const e=P0[0];if(!G.length||e.puan>G[G.length-1].puan+.004)G.push({nesil:k,n,puan:e.puan,oturma:e.oturma,aci:e.aci,h:e.h,g:e.g});if(k===NES||Date.now()-t0>50000)break;const E=P0.slice(0,12);P0=E.slice(0,4);while(P0.length<60){const g=degis(E[Math.floor(rn()*rn()*12)].g);P0.push({g,...dene(g)});n++}}
 console.log('tohum',process.argv[3],'deneme',n,((Date.now()-t0)/1000).toFixed(0)+'sn',G.filter((_,i)=>i%Math.ceil(G.length/7)===0||i===G.length-1).map(a=>`${a.nesil}:${a.puan.toFixed(2)}/${a.oturma.toFixed(2)} n${a.g.length}`).join('  '));fs.writeFileSync(process.argv[2],JSON.stringify({ilk,G,n}))}
