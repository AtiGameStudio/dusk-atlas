// Fizik oyuncu: müdür kahveyi masaya koymayı deneyerek öğrenir. Elle canlandırma yok.
const P=require('planck'),V=P.Vec2; const DT=1/360;
exports.MASA={x:3.2,w:1.3,h:.74}; const M=exports.MASA;
// açılar: 0 = aşağı/dik, + = öne (CCW)
exports.dene=function(p,opt={}){
  const w=new P.World({gravity:V(0,-9.81)}),gr=-1; const zem=w.createBody(); zem.createFixture(new P.Edge(V(-6,0),V(12,0)),{friction:.9});
  const masa=w.createBody(); masa.createFixture(new P.Box(M.w/2,.025,V(M.x+M.w/2,M.h-.025),0),{friction:.6});
  const B={}; const G=[];
  const kutu=(ad,x,y,hw,hh,m,fr=.6,a=0)=>{const b=w.createDynamicBody({position:V(x,y),angle:a});b.createFixture(new P.Box(hw,hh),{density:m/(4*hw*hh),friction:fr,filterGroupIndex:-1});B[ad]=b;G.push(ad);return b};
  const g=kutu('govde',0,1.22,.11,.29,38); g.createFixture(new P.Circle(V(.02,.45),.12),{density:5/(Math.PI*.0144),friction:.4,filterGroupIndex:-1});
  for(const s of 'LR'){kutu('ust'+s,0,.72,.065,.21,7);kutu('alt'+s,0,.3,.05,.21,3.5);kutu('ayak'+s,.05,.045,.13,.04,1.2,1)}
  kutu('kol',0,1.29,.04,.15,2);kutu('onkol',.14,1.14,.14,.035,1.4);
  const tep=kutu('tepsi',.42,1.17,.16,.012,.5,.7); 
  const fin=w.createDynamicBody({position:V(.42,1.183+.05)});fin.createFixture(new P.Box(.042,.05),{density:.35/(.0084),friction:.7});B.fincan=fin;G.push('fincan');
  const J=(a,b,x,y,l,u)=>w.createJoint(new P.RevoluteJoint({enableLimit:true,lowerAngle:l,upperAngle:u},B[a],B[b],V(x,y)));
  for(const s of 'LR'){J('govde','ust'+s,0,.93,-1.2,1.9);J('ust'+s,'alt'+s,0,.51,-2.3,0);J('alt'+s,'ayak'+s,0,.09,-.8,.8)}
  J('govde','kol',0,1.44,-1.5,2.2);J('kol','onkol',0,1.14,-1,2.2);let el=J('onkol','tepsi',.28,1.17,-2,2);
  const tk=(a,b,t,m)=>{t=Math.max(-m,Math.min(m,t));B[b].applyTorque(t,true);B[a].applyTorque(-t,true);return t};
  const an=b=>B[b].getAngle(),av=b=>B[b].getAngularVelocity();
  let st=0,tt=0,sw='R',iz=[],bir=-1,dus=-1,kk=0; const ayakta=()=>g.getPosition().y>.85; const olay=[]; let maxx=0,onceki=fin.getPosition().y;
  const deg={R:0,L:0}; w.on('begin-contact',c=>{for(const s of 'LR'){const a=c.getFixtureA().getBody(),b=c.getFixtureB().getBody();if((a===zem&&b===B['ayak'+s])||(b===zem&&a===B['ayak'+s]))deg[s]++}});
  w.on('end-contact',c=>{for(const s of 'LR'){const a=c.getFixtureA().getBody(),b=c.getFixtureB().getBody();if((a===zem&&b===B['ayak'+s])||(b===zem&&a===B['ayak'+s]))deg[s]--}});
  w.on('post-solve',(c,im)=>{const n=im.normalImpulses[0]||0;const a=c.getFixtureA().getBody(),b=c.getFixtureB().getBody();const f=a===fin||b===fin;if(opt.iz&&(n>(f?.25:9)))olay.push([+(kk*DT).toFixed(3),f?'f':'g',+n.toFixed(1)])});
  const N=Math.round((opt.sure||6)/DT); let basari=0,son=0;
  const hx=()=>g.getWorldPoint(V(0,-.29)),R=()=>sw,Lz=()=>sw==='R'?'L':'R';
  for(kk=0;kk<N;kk++){const t=kk*DT;
    const h=hx(),vel=g.getLinearVelocityFromWorldPoint(h).x,sf=B['ayak'+Lz()].getPosition().x,d=h.x-sf;
    // durum makinesi: 0 kaldır, 1 bas
    tt+=DT; if(st===0&&tt>p[0]){st=1;tt=0} else if(st===1&&tt>.05&&deg[sw]>0||tt>.8){st=0;tt=0;sw=Lz()}
    const q=st===0?[p[1],p[2],p[3],p[4],p[5],p[6]]:[p[7],p[8],p[9],p[4],p[5],p[6]];
    const s=R(),z=Lz(); const swh=q[0]+p[10]*d+p[11]*vel;
    const Tsw=tk('govde','ust'+s,260*(swh-an('ust'+s))-26*av('ust'+s),160);
    const Tg=220*(p[12]-an('govde'))*1.6-40*av('govde'); // dik durma isteği, dayanak bacaktan alınır
    tk('govde','ust'+z,-Tg-Tsw,200);
    const pd=(a,b,h,k,m)=>tk(a,b,k*(h-(an(b)-an(a)))-k*.09*(av(b)-av(a)),m);
    pd('ust'+s,'alt'+s,q[1],220,140);pd('ust'+z,'alt'+z,q[3],320,200);pd('alt'+s,'ayak'+s,q[2],60,40);pd('alt'+z,'ayak'+z,q[4],110,90);
    // kol: tepsiyi düz tutar; masaya gelince indirir ve bırakır
    const tx=tep.getPosition().x; if(bir<0&&tx>M.x+p[13]&&tep.getPosition().y>M.h)bir=t; const ind=bir<0?0:Math.min(1,(t-bir)/.35);
    const kolh=p[14]+(p[15]-p[14])*ind;
    tk('govde','kol',90*(kolh-an('kol'))-9*av('kol'),60);
    const oh=(p[16]+(p[17]-p[16])*ind);tk('kol','onkol',90*(oh-an('onkol'))-9*av('onkol'),50);
    if(el){tk('onkol','tepsi',45*(0-an('tepsi'))-3.2*av('tepsi'),25); if(bir>=0&&(tep.getPosition().y<M.h+.045||t-bir>.8)){w.destroyJoint(el);el=null}}
    w.step(DT,10,8);
    const f=fin.getPosition(); if(ayakta()&&f.y>.5)maxx=Math.max(maxx,Math.min(tep.getPosition().x,M.x+.3)); if(dus<0&&!ayakta())dus=t;
    const ma=f.x>M.x&&f.x<M.x+M.w&&f.y>M.h&&f.y<M.h+.14&&Math.abs(fin.getAngle())<.2&&fin.getLinearVelocity().length()<.05&&!el; son=ma?son+DT:0; if(son>.7)basari=1;
    if(opt.iz&&kk%12===0)iz.push(G.map(k=>{const b=B[k],o=b.getPosition();return[+o.x.toFixed(3),+o.y.toFixed(3),+b.getAngle().toFixed(3)]}));
    if(!opt.iz&&(basari||(dus>=0&&t>dus+(f.x>M.x-.1&&f.y>M.h-.05?1.6:.05))))break;
  }
  const f=fin.getPosition(),t=dus<0?N*DT:dus; let puan=maxx*3+Math.min(t,4)*.25; if(maxx>M.x-.2&&f.y>M.h-.03&&f.x>M.x)puan+=4-Math.min(3,Math.abs(fin.getAngle())*1.5)+(el?0:1); if(basari)puan+=20+(dus<0?6:0);
  return{puan,basari,dus,x:maxx,iz,olay,adlar:G,bir};
};
