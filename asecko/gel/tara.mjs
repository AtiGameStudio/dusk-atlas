import * as S from './sim.mjs';
const [a,b,ne]=process.argv.slice(2).map(Number);
for(let t=a;t<b;t++){const G=S.egit(t,{nesil:ne}),g=G.at(-1).N[0],s=S.sinav(g),q=S.sinav(g,200,S.TURKCE),T=s.say.reduce((x,y)=>x+y);
console.log(t,'sınav',s.ok,'türkçe',q.ok,'eğri',G.filter((_,i)=>i%(ne/8|0)===0).map(x=>x.ok.toFixed(2)).join(' '),'|',S.anlam(g).map((m,i)=>S.KEL[i]+`(${(s.say[i]/T*100).toFixed(0)}%) d${m[0].toFixed(1)} v${m[1].toFixed(1)}`).join(', '))}
