import * as S from './sim.mjs'; const t=+process.argv[2]; const E=S.egit(t,{nesil:400,sakla:q=>q===0}); const n=20000;
const y=v=>Math.round(v*1000)/10;
for(const [ad,A,G,O] of [['n1',E.G[0].A,E.G[0].S,{}],['son',E.A,E.S,{}],['asfalt',E.A,E.S,{cukur:0}]]){const z=S.sinav(A,G,n,O,5);console.log(ad,'tamam',y(z.tamam/n),'cebe',y(z.cebe/n),'cebeS',y(z.cebeS/(z.cebe||1)),'dus',y(z.dus/n),'dusS',y(z.dusS/(z.dus||1)),'yak',y(z.yakala/(z.cebe||1)),'yan',y(z.yan/(z.dus||1)));}
console.log(E.G.filter((_,i)=>i%16==0||i==399).map(g=>Math.round(g.z.cebe/g.z.n*100)+'/'+Math.round(g.z.cebeS/(g.z.cebe||1)*100)).join(' '));
