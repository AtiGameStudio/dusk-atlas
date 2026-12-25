// node asecko/gel/pisir.mjs <egitim.json> : video verisini yazar (iso/sahneler/as_gel_veri.json; depoya girmez)
import fs from 'fs'; import * as S from './sim.mjs'; const G=JSON.parse(fs.readFileSync(process.argv[2])),g=G.at(-1).N[0],o=v=>Math.round(v*100)/100,o3=v=>Math.round(v*1000)/1000;
const iz=(z,n)=>z.K.slice(0,n).map(k=>[o(k[0]),o(k[1]),o3(k[2]),o3(k[3]),o(k[4]),k[5]]);
const parti=[0,40,100,200,299].map(q=>{const b=G[q].B[0],Z=G[q].N.map(n=>S.dene(n,b,0,1));const r={q:q+1,ok:Z.filter(z=>z.ok).length,carp:Z.filter(z=>z.c).length,A:Z.map(z=>({ok:z.ok,c:z.c,K:iz(z,360).map(k=>k.slice(0,4))}))};console.log('nesil',r.q,'park',r.ok,'çarpma',r.carp,'uzunluk',Math.max(...Z.map(z=>z.K.length)));return r;});
const r=S.rng(777);let bs;for(let i=0;i<5;i++)bs=S.baslar(r);const bir=S.dene(g,bs,0,1);
let oyna=0,dur=0;const r2=S.rng(4242);for(let i=0;i<1000;i++){const b=S.baslar(r2),z=S.dene(g,b,S.TURKCE,1),e=z.K.at(-1);if(Math.hypot(e[0]-b[0],e[1]-b[1])>.01)oyna++;if(z.K.every(k=>k[5]===5))dur++;}
console.log('1000 Türkçe deneme: oynayan',oyna,'yalnız DUR duyan',dur,'| örnek',bir.ok,bir.K.length/30,'sn');
console.log('sözlük',S.anlam(g).map((m,i)=>S.KEL[i]+':'+m.map(o)).join('  '));
fs.writeFileSync('iso/sahneler/as_gel_veri.json',JSON.stringify({parti,bir:iz(bir,999),bas:bs.map(o3)}));
// --- video zamanlaması: anlatım süreleri (argv[4], as_anlat.py çıktısı) → sahne json'u; çizim ve ses aynı listeyi okur
const Y='iso/sahneler/as_gel.json',C=JSON.parse(fs.readFileSync(Y)),D=JSON.parse(fs.readFileSync(process.argv[4])),V=1.25,p0=parti[0],acilis=33;
const T=[.15];const ek=[.12,.2,.15,.2,.12,.45,.25,.15,.35,.35];for(let i=1;i<=6;i++)T[i]=o(T[i-1]+D[i-1]+ek[i-1]);
const BIR=o(T[6]+D[6]+.15);T[7]=o(BIR+bir.K.length/30/V+.15);T[8]=o(T[7]+D[7]+.15);T[9]=o(T[8]+D[8]+.35);const SON=o(T[9]+D[9]+.2);T[10]=o(SON+3.2);const SURE=o(T[10]+D[10]+3.6);
const bagir=[],olay=[],sarki=(K,t0,v)=>{let p=-1,son=-9;K.forEach((k,i)=>{const t=t0+i/30/v;if(i%S.KARAR===0&&(k[5]!==p||t-son>.68)){bagir.push([o(t),k[5]]);p=k[5];son=t;}});};
Object.assign(C,{sure:SURE,fps:30,dikey:true,buyut:'yumusak',zaman:[[0,0],[SURE,SURE]],anlat:T,sur:D,son:SON,acilis:{no:acilis,t:.35,v:1.25},bir:{t:BIR,v:V}});
const m0=T[5],m1=T[6]-.05,mm=(m1-m0)/3;C.parti=[[T[4]-.05,m0,0,2.3],[m0,m0+mm,1,5.2],[m0+mm,m0+2*mm,2,5.2],[m0+2*mm,m1,3,5.2]].map(a=>a.map(o));
olay.push([o(.35+p0.A[acilis].K.length/30/1.25),.5,'c']);
for(const [a,b,i,v] of C.parti)for(const z of parti[i].A){const t=a+z.K.length/30/v;if(z.c&&t<b)olay.push([o(t),.2+(olay.length*.37%1)*.6,'t']);}
sarki(bir.K,BIR,V);const G4=[];bir.K.forEach((k,i)=>{if(!i||k[5]!==bir.K[i-1][5])G4.push([i,k[5]])});C.gruplar=G4;
const r7=[0,.36,.62,.8,1].map(u=>o(T[7]+u*(D[7]+.1)));C.tekrar=[0,1,2,3].map(i=>[r7[i],r7[i+1],i]);
for(let t=SON,d=.66;t<SURE-.7;t+=d,d*=1.06)bagir.push([o(t),5]);C.bagir=bagir;
const M=['Değnekçi arabayı görüyor ama süremiyor.','Şoförün gözü bağlı. Duyduğunu yapıyor.','6 kelime var. Anlamlarını söylemedim.','Girip duran puan alır, çarpan kaybeder.','60 çift denedi, hiçbiri park edemedi.','Kötüler elenir, iyiler ufak değişikliklerle çoğalır.','300. nesil. Ne dediklerini iyi dinleyin.','','GEL kelimesini hiç kullanmadılar.','Aynı değnekçi, Türkçe bilen bir şoför.','1000 deneme. Araba yerinden oynamadı.'];
C.yazi=M.map((m,i)=>[T[i],o(Math.min(T[i]+D[i]+(i===10?1:.12),i<10?T[i+1]-.02:99)),m]).filter(y=>y[2]);
fs.writeFileSync(Y,JSON.stringify(C));fs.writeFileSync(process.argv[3],JSON.stringify(olay.sort((a,b)=>a[0]-b[0])));console.log('süre',SURE,'anlat',T.join(' '),'bir',BIR,'son',SON,'tekrar',r7.join(' '));
