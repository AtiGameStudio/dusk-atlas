// "Müdür kahveyi masaya koyar": öğrenme + seçilen çekimlerin izini JSON'a pişirir (npm i planck gerekir; NODE_PATH ile ver)
// node asecko/fizik/kahve_pisir.js <çıktı.json> [tohum]
const {dene}=require('./sim'),fs=require('fs'); let s=+process.argv[3]||3; const rn=()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s/4294967296},ga=()=>Math.sqrt(-2*Math.log(rn()+1e-9))*Math.cos(6.283*rn());
let m=[.3,0,-.1,0,-.05,0,0,0,-.1,0,0,0,0,.2,0,0,1.5,1.5]; const sg=[.06,.35,.45,.15,.06,.15,0,.35,.2,.15,.5,.15,.08,.08,.25,.35,.2,.4]; let S=sg.slice(),n=0,en=-1,bitti=0; const T=[];
for(let g=0;g<40&&!bitti;g++){const L=[];for(let i=0;i<36;i++){const p=n===0?m.slice():m.map((v,j)=>v+S[j]*ga());p[0]=Math.max(.12,Math.min(.6,p[0]));p[2]=Math.min(0,p[2]);p[4]=Math.min(-.01,p[4]);p[8]=Math.min(0,p[8]);n++;const r=dene(p);L.push([r.puan,p]);const rek=r.puan>en+.03;en=Math.max(en,r.puan);T.push({n,p,g,x:r.x,dus:r.dus,b:r.basari,puan:r.puan,rek});if(r.basari&&r.dus<0){bitti=n;break}}
 if(bitti)break;L.sort((a,b)=>b[0]-a[0]);const E=L.slice(0,9).map(a=>a[1]),y=m.map((_,j)=>E.reduce((a,p)=>a+p[j],0)/9);S=S.map((v,j)=>{const d=Math.sqrt(E.reduce((a,p)=>a+(p[j]-m[j])**2,0)/9);return Math.max(sg[j]*.12,v*.6+d*.42)});m=y}
const ilk=T.find(t=>t.b).n, iz=(t,sure)=>{const r=dene(t.p,{iz:1,sure});return{n:t.n,x:+t.x.toFixed(2),dus:t.dus,b:t.b,iz:r.iz,olay:r.olay,bir:r.bir}};
const tek=T.filter(t=>t.rek||t.n===ilk||t.n===bitti).map(t=>iz(t,t.n>=ilk?12:5.5)); const kal=T.filter(t=>t.n>1&&t.n<=25).map(t=>iz(t,4));
fs.writeFileSync(process.argv[2],JSON.stringify({ilk,bitti,basarisiz:T.filter(t=>!t.b).length,tek,kalabalik:kal})); console.log(ilk,bitti,tek.map(t=>[t.n,t.x,+t.dus.toFixed(2),t.b,'bir',+t.bir.toFixed(2)].join(' ')).join('\n'),(fs.statSync(process.argv[2]).size/1e6).toFixed(2)+'MB');
