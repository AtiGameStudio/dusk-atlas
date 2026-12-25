import fs from 'fs'; import * as S from './sim.mjs'; const G=JSON.parse(fs.readFileSync(process.argv[2])),g=G.at(-1).N[0];
console.log('nesil0 çarpma',G[0].c,'ok',G[0].ok,'| ilk ok>0',G.findIndex(q=>q.ok>0),'ilk 6/6',G.findIndex(q=>q.en===6));
console.log('sınav 1000:',S.sinav(g,1000),'türkçe 1000:',S.sinav(g,1000,S.TURKCE).ok);
for(const q of [0,20,40,60,100,150,200,250,G.length-1])console.log(q,'en iyi çiftin sınavı',S.sinav(G[q].N[0]).ok,'60 çift ok',G[q].ok.toFixed(2),'carp',G[q].c.toFixed(2));
const dizi=z=>{let o='',p=-1,n=0;for(const k of z.K){if(k[5]!==p){if(p>=0)o+=S.KEL[p]+'×'+(n/S.KARAR).toFixed(0)+' ';p=k[5];n=0;}n++;}return o+S.KEL[p]+'×'+(n/S.KARAR).toFixed(0)};
const r=S.rng(777);for(let i=0;i<8;i++){const b=S.baslar(r),z=S.dene(g,b,0,1),w=S.dene(g,b,S.TURKCE,1),e=w.K.at(-1);console.log(i,z.ok,z.t.toFixed(1),dizi(z),'\n   TR: çarpma',w.c,w.t.toFixed(1),dizi(w),e.slice(0,3).map(v=>v.toFixed(1)).join())}
const say=[0,0,0,0,0];for(let i=0;i<1000;i++)say[S.dene(g,S.baslar(r),S.TURKCE).c]++;console.log('TR sonuç (0 bitmedi,1 ön,2 arka,3 kaldırım,4 karşı)',say);
