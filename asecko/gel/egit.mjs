// node asecko/gel/egit.mjs <tohum> <nesil> <çıktı.json> : eğitimi bir kez yapar, saklar
import fs from 'fs'; import * as S from './sim.mjs'; const [t,n,c]=process.argv.slice(2);
const G=S.egit(+t,{nesil:+n,sakla:1}),y=a=>Array.from(a,v=>Math.round(v*1e6)/1e6);
fs.writeFileSync(c,JSON.stringify(G.map((q,i)=>({q:q.q,B:q.B,ok:q.ok,c:q.c,en:q.en,N:(i%10===0||i<5||i===G.length-1?q.N:q.N.slice(0,1)).map(y)}))));
