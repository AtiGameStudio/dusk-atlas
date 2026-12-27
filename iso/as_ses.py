"""Asecko Studio sahne sesleri. python iso/as_ses.py <sahne> <çıktı.wav>  (yapay konuşma yok; vuruşlar fizik kaydından)"""
from osl_ses import *
def bas(hz,d=.55): q=T(d); return (np.sin(2*np.pi*hz*q)+.5*np.sin(4*np.pi*hz*q)*np.exp(-q*7)+.22*np.sin(6*np.pi*hz*q)*np.exp(-q*13))*np.exp(-q*5)*np.minimum(1,q/.006)
def homur(hz=130,d=.32,son=.7):  # ağzı kapalı müdür: söz değil, homurtu
    q=T(d); fr=hz*np.interp(q/d,[0,.2,1],[.92,1.12,son])*(1+.02*np.sin(2*np.pi*6*q)); p=np.cumsum(fr)/SR%1; x=(p<.35)*1.0-.35; y=sum(k*f(x,a*.85,a*1.18) for a,k in ((420,1),(900,.55),(2300,.12))); return y/abs(y).max()*np.sin(np.pi*np.clip(q/d,0,1))**.5
def kahve():
    D=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sahneler/as_kahve_veri.json'))); TK={k['n']:k for k in D['tek']}; m=Miks(); P=CFG['plan']+[[SURE,0,0,1]]; r=np.random.default_rng(3)
    dusus=[]
    for (v0,no,s0,hz,*o),(v1,*_) in zip(P,P[1:]):
        L=[(k,.3) for k in D['kalabalik']] if no==0 else [(TK[no],1)]
        if o and o[0].get('no'): L=[]
        for ki,(k,kz) in enumerate(L):
            sonr={}
            for s,tur,gu in k['olay']:
                v=v0+(s-s0)/hz
                if not v0<=v<v1-.03 or v-sonr.get(tur,-9)<(.09 if tur=='f' else .13): continue
                sonr[tur]=v; pan=(ki/12-1)*.7 if no==0 else 0
                if tur=='f': m.koy(v,V('tas_kon',ki+int(s*9),2.1+r.random()*.4,.12),min(.55,.12+gu*.25)*kz,pan,.2)
                elif gu>45: m.koy(v,V('kapi_kapan',ki,.75+r.random()*.3,.3),min(1.1,gu/90)*kz,pan,.2); m.koy(v,gum(62,.4),min(.8,gu/120)*kz,pan,.1)
                else: m.koy(v,V('adim_tahta',ki+int(s*7),1+r.random()*.25,.2),min(.6,gu/38)*kz,pan,.15)
            if k['dus']>0:
                v=v0+(k['dus']-s0)/hz
                if v0<v<v1: m.koy(v-.32,homur(118+r.random()*50,.34,.62),.34*(1 if no else .45),(ki/12-1)*.7 if no==0 else 0,.2); dusus.append(v) if no else 0
        m.koy(v0-.03,V('saat_tik',0,.8,.1),.6,0,.1)
    # kontrbas yürüyüşü: müdür ayaktayken sürer, düşünce susar
    dizi=[0,3,5,6,7,10,7,5]; q=0.;i=0; bpm=126
    kap=[(d-.05,d+1.0) for d in dusus]+[(5.6,9.4),(29.6,33.9)]
    while q<SURE-1:
        if not any(a<q<b for a,b in kap): m.koy(q,bas(55*2**(dizi[i%8]/12)),.42,-.1,.12); m.koy(q+30/bpm,f(nz(.05),5000)*np.exp(-T(.05)*90),.10,.3,.1)
        q+=60/bpm; i+=1
    for a,h in ((22.2,.0),(29.7,0)): m.koy(a,V('zil',0,1.3,1.2),.22,.2,.4)
    m.koy(31.35,homur(120,.5,.55),.4,0,.2); m.koy(33.9,bas(55,1.1),.6); m.koy(35.2,V('kapi_kapan',0,1.7,.15),.7,0,.2); m.bitir()
def klasor():
    m=Miks(); r=np.random.default_rng(8); A=CFG['ad_akis']; n=m.n
    m.yatak(Y('salon',n),[(0,.006),(12.5,.006),(13.5,.002),(23.6,.002),(24.2,.006),(99,.006)],.1); hum=f(nz(SURE),90,220)[:n]; m.yatak(np.stack([nrm(hum)]*2,1),[(0,.006),(12.5,.006),(13.5,.012),(23,.012),(24,.006),(99,.006)],.05)
    def tus(v,i,k,son=0): m.koy(v,V('saat_tik',i,(1.9 if k=='S' else 1.25)+r.random()*.3,.05),.34 if k=='S' else .5,.35 if k=='S' else -.35,.08); (m.koy(v,V('kapi_kapan',0,2.6 if k=='S' else 1.9,.07),.4 if k=='S' else .62,.35 if k=='S' else -.35,.1) if son else 0)
    for i,(t0,k,adi,_,*x) in enumerate(A):
        o=x[1] if len(x)>1 else {}; an=o.get('anlik'); hz=o.get('hiz',26); b=t0+(0 if an else .32)
        if not an: m.koy(t0,V('saat_tik',0,2.4,.04),.5,0,.05); m.koy(t0+.09,V('saat_tik',1,2.4,.04),.5,0,.05)
        for j in range(1,len(adi)): 
            if j%2 or adi[j]=='_': tus(b+j/hz+r.random()*.012,j,k)
        tus(b+len(adi)/hz+.1,3,k,1)
        if len(x) and x[0] and i: q=T(.25); m.koy(b+.05,np.sin(2*np.pi*(500*q+900*q*q))*np.exp(-q*16),.12)
    a,b=CFG['sil'][:2]; m.koy(a,V('cekmece',0,1.5,.5),.5,0,.3); m.koy(b,V('kapi_kapan',0,.9,.3),.5,0,.2)
    m.koy(23.95,V('zil',0,1.6,.8),.12,.2,.4); m.bitir(hedef=.12)
def katman():
    """argv[3] = sessiz mp4: her karenin turuncu alanı ölçülür, melodi ondan çıkar (büyük kesit kalın ses)"""
    global ANLAT
    y=sys.argv[3]; import osl_ses; osl_ses.ANLAT=''
    ham=subprocess.run([_FF,'-v','error','-i',y,'-vf','crop=1080:900:0:420,scale=108:90','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True,check=True).stdout; k=np.frombuffer(ham,np.uint8).reshape(-1,90,108,3).astype(int); al=((k[...,0]-k[...,2])>60).mean((1,2)); n0=CFG['kat']; a=al[:n0]; u=(a-a.min())/(a.max()-a.min()+1e-9)
    m=Miks(); r=np.random.default_rng(6); D=[0,2,3,5,7,9,10]; nota=lambda v:110*2**((lambda q:(q//7)*12+D[q%7])(int(round((1-v)*17)))/12)
    def bip(h,d=.11): q=T(d); return (np.sign(np.sin(2*np.pi*h*q))*.35+np.sin(2*np.pi*h*q))*np.exp(-q*22)*np.minimum(1,q/.002)
    def cal(v,i,kz): m.koy(v,f(bip(nota(u[i])),60,3800),kz,.35*math.sin(i*.21),.22)
    for i in range(0,n0,3): cal(i/30,i,.42 if i%12==0 else .26)
    for i in range(0,n0,12): m.koy(i/30,V('saat_tik',i//12,.9,.08),.4,0,.08)
    b,s=CFG['yig']; g=lambda x:x*x*(3-2*x)
    for j in range(int((s-b)*30)):
        i=int(min(n0-1,n0*g(min(1,(j/30+.3)/(s-b+.6))))); 
        if j%2==0: cal(b+j/30,i,.3)
    m.koy(s,gum(55,1.6),1.1,0,.5); [m.koy(s+.02,bip(h,1.6)*np.exp(-T(1.6)*1.2),.3,p,.7) for h,p in ((220,-.4),(330,.4),(440,0),(554.4,.2))]; m.koy(s+.1,V('zil',0,1,1.5),.3,.1,.6)
    b,s=CFG['sok']
    for j in range(int((s-b)*30)):
        i=int(max(0,n0*(1-j/30/(s-b)))-1); 
        if j%2==0: cal(b+j/30,max(0,i),.28)
    e=np.interp(m.r,[0,17.2,17.6,22.2,22.8,99],[0,0,.075,.05,0,0])[:,None]; m.a+=e*np.stack([sum(np.sin(2*np.pi*h*(1+c*.002)*m.r+h) for h in (110,164.8,220,277.2))/2 for c in(0,1)],1)
    osl_ses.Miks.bitir(m,hedef=.13)
def terlik():
    """Oyuncak org ve kontrbas; her yanlış tahminde çift bip, sonda terlik vuruşu"""
    m=Miks(); r=np.random.default_rng(27); Y0,Y1=CFG['yig']; G,V0,S0=CFG['sal']
    org=lambda h,d=.2:(lambda q:(np.sin(2*np.pi*h*q)+.45*np.sin(4*np.pi*h*q)+.3*np.sin(6*np.pi*h*q))*np.minimum(1,np.minimum(q/.008,(d-q)/.05)))(T(d))
    ez=[0,1,4,5,7,5,4,1,0,4,7,8,7,4,5,1]; q=0.; i=0; adim=.235
    while q<Y0-.1:  # tek kesit sayacı: tık + merak eden ezgi
        m.koy(q,org(330*2**(ez[i%16]/12)),.11,.25*math.sin(i),.2); m.koy(q,V('saat_tik',i,1.3,.07),.35,0,.06)
        if i%2==0: m.koy(q,bas(82.4*2**([0,0,5,1][(i//4)%4]/12),.42),.42,-.1,.1)
        q+=adim; i+=1
    for a,*_ in CFG['tahmin']: [m.koy(a+k*.09,nota_c(h,.12),.24,.3,.12) for k,h in ((0,880),(1,1318))]
    n=26
    for j in range(n): u=j/n; m.koy(Y0+u*(Y1-Y0),org(165*2**(ez[j%8]/12+u*1.6),.14),.13,.4*math.sin(j),.25); m.koy(Y0+u*(Y1-Y0),V('saat_tik',j,1+u,.07),.35,0,.08)
    m.koy(Y1,gum(58,1.2),.9,0,.4); m.koy(Y1+.5,V('zil',0,1.2,1.2),.35,.1,.5)
    for a in (18.7,19.1,19.5): m.koy(a,org(1046,.16),.2,0,.1); m.koy(a+.18,org(784,.16),.2,0,.1)
    q=T(V0-G); m.koy(G,nrm(f(nz(V0-G),200,900))*(q/q[-1])**1.5,.03,0,.2)
    q=T(S0-V0+.06); m.koy(V0-.04,nrm(f(nz(S0-V0+.06),700,4200))*np.sin(np.pi*q/q[-1]),.10,0,.1)
    y=f(nz(.12),900,6000); m.koy(S0,y/abs(y).max()*np.exp(-T(.12)*45),1.2,0,.25); m.koy(S0,V('kapi_kapan',2,1.5,.25),1.2,0,.25); m.koy(S0,gum(75,.5),1.0,0,.2)
    m.koy(S0+.75,nota_c(1760,.9),.12,.2,.5); m.bitir(hedef=.13)
def halay():
    """argv[3] = anlatım klasörü, argv[4] = adım olayları. Davul yok: ritim yalnızca simülasyondaki ayak seslerinden çıkar; zurna ancak en sonda girer"""
    m=Miks(); r=np.random.default_rng(16); O=json.load(open(sys.argv[4])); A=CFG['anlat']; n=m.n
    m.yatak(Y('salon',n),[(0,.012),(A[4],.02),(A[5],.012),(99,.012)],.15)
    TON=[1.15,1.1,1.05,1.2,.72,1.1,1.15,1.7]
    for v,i,k,kz in O:
        p=.6-i*.17
        if k=='a': m.koy(v,V('adim_tahta',i+int(v*7),TON[i]*(1+r.random()*.06),.2),(.62 if i==4 else .22 if i==7 else .36)*kz,p,.15)
        else: m.koy(v,V('kapi_kapan',i,1.1,.3),.5*kz,p,.2); m.koy(v,homur(260 if i==7 else 105 if i==4 else 160,.25,.6),.16*kz,p,.15)
    def zurna(h,d):
        q=T(d); p=np.cumsum(h*(1+.012*np.sin(2*np.pi*6.2*q)*np.minimum(1,q/.15)))/SR; y=sum(np.sin(2*np.pi*k*p)*a for k,a in ((1,.5),(2,.9),(3,1),(4,.6),(5,.45),(6,.25))); return y*np.minimum(1,np.minimum(q/.012,(d-q)/.03))
    def davul(k): q=T(.35); return np.sin(2*np.pi*(62*q+9*(1-np.exp(-q*30))))*np.exp(-q*9) if k else f(nz(.35),1800,6000)*np.exp(-q*40)*2
    S0=A[11]+CFG['sur'][11]+.15; b=.405; ez=[(0,1),(1,.5),(3,.5),(4,1),(3,.5),(1,.5),(0,1),(1,.5),(3,.5),(1,.5),(0,.5),(-2,.5),(0,1.5)]; q=S0
    for no,(d,u) in enumerate(ez):
        if q>SURE-.4: break
        m.koy(q,zurna(587*2**(d/12),min(u*b*1.02,SURE-q-.05)),.055,.15,.35); q+=u*b
    q=S0
    while q<SURE-.3: m.koy(q,davul(1),.8,-.1,.2); m.koy(q+b*.5,davul(0),.25,.1,.1); m.koy(q+b*.75,davul(0),.2,.1,.1); q+=b
    for a in A[8:11]: m.koy(a+.1,nota_c(880,.3),.16,0,.2)
    m.bitir()
def ofis():
    """argv[4] = simülasyon olayları json: [[video sn, x 0-1, tur c/t], ...]"""
    m=Miks(); n=m.n; r=np.random.default_rng(9); O=json.load(open(sys.argv[4])); m.yatak(Y('salon',n),[(0,.02),(20,.03),(25,.012),(38,.004),(99,.004)],.2)
    son={}
    for v,x,k in O:
        if v-son.get(k,-9)<(.07 if k=='c' else .12): continue
        son[k]=v; p=(x-.5)*1.3
        if k=='c': m.koy(v,nota_c(1500+r.random()*900),.07,p,.2)
        else: m.koy(v,V('kapi_kapan',int(v*7),1.5+r.random()*.3,.18),.42,p,.2); m.koy(v,homur(150+r.random()*70,.16,.85),.10,p,.1)
    dizi=[0,0,7,5,3,3,5,7]; q=.2; i=0
    while q<25.4: m.koy(q,bas(49*2**(dizi[i%8]/12),.4),.42,-.1,.1); m.koy(q+.24,f(nz(.05),5000)*np.exp(-T(.05)*80),.10,.3,.1); q+=.48-.10*min(1,q/25); i+=1
    m.koy(25.62,V('gong_vur',0,.8,2.4,1600),.6,0,.6); [m.koy(27.9+i*.95,V('saat_tik',i,.8,.1),.4,0,.5) for i in range(11)]; m.koy(37.9,nota_c(1760,1.2),.2,.1,.6); m.bitir()
def nota_c(h,d=.18): q=T(d); return (np.sin(2*np.pi*h*q)+.4*np.sin(2*np.pi*h*2.7*q))*np.exp(-q*(30 if d<.5 else 5))
def gel():
    """argv[4] = çarpma olayları. Bağırışlar tek TTS kaydından kesilir; hangi kelime ne zaman, sahne json'undaki "bagir" listesinden"""
    m=Miks(); r=np.random.default_rng(12); O=json.load(open(sys.argv[4])); A=CFG['anlat']; SN=CFG['son']; x=_oku(os.path.join(os.path.dirname(os.path.abspath(__file__)),'dua/ses/as_gel_bagir.ogg')).mean(1)
    KES={5:[.18,.87,1.61,2.56,3.6,4.68],2:[5.83,6.49,7.39,8.33,9.3],1:[10.18,11.03,11.82,12.78,13.73],3:[14.62,15.38,16.19,17.14,18.09]}; UZ={5:.36,2:.38,1:.38,3:.44}
    for i,(v,k) in enumerate(CFG['bagir']):
        if k not in KES: continue
        y=x[int(KES[k][i%5]*SR):][:int(UZ[k]*SR)].copy(); y[-2400:]*=np.linspace(1,0,2400); y=f(y,140); y*=.42/abs(y).max(); g=1-.35*sm(max(0,(v-SN-3)/9)); m.koy(v,y,1.9*g,.35,.22)
    son=-9; n=0
    for v,p,k in O:
        if k=='c': m.koy(v,V('kapi_kapan',2,1.1,.4),1.1,-.2,.2); m.koy(v,metal(1300,.5,9),.10,-.2,.2); continue
        if v-son<.055: continue
        son=v; n+=1; m.koy(v,V('kapi_kapan',n,1.5+r.random()*.7,.22),.34,(p-.5)*1.4,.15); m.koy(v,metal(1500+r.random()*1500,.3,14),.05,(p-.5)*1.4,.15)
    def teker(a,b,k):  # plastik tekerin halıda sürtmesi
        q=T(b-a); y=nrm(f(nz(b-a),160,900))*(1+.35*np.sin(2*np.pi*11*q))*np.minimum(1,np.minimum(q/.15,(b-a-q)/.15)); m.koy(a,y,k,-.2,.1)
    P=CFG['parti']; B=CFG['bir']['t']; teker(.35,2.1,.03); [teker(a,b,.035) for a,b,*_ in P]; teker(B,B+5.3,.035); [teker(a,b-.1,.02) for a,b,i in CFG['tekrar'][:3]]; teker(A[9],A[9]+1.4,.035)
    m.koy(B+5.55,V('zil',0,1.4,1),.4,.2,.4)
    for i in range(6): m.koy(A[2]+.3+i*.17,nota_c(520*2**([0,2,4,7,9,12][i]/12),.3),.16,(i%2-.5)*.6,.2)
    m.koy(A[3]+1,nota_c(1040,.6),.2,0,.3); m.koy(A[3]+2.6,bas(82,.5),.5,0,.2)
    # oyuncak piyano: Türkçe bilen şoför gelince susar
    piy=lambda h,d=.5:(lambda q:(np.sin(2*np.pi*h*q)+.5*np.sin(2*np.pi*h*2.01*q)*np.exp(-q*9)+.25*np.sin(2*np.pi*h*5.4*q)*np.exp(-q*30))*np.exp(-q*7)*np.minimum(1,q/.002))(T(d))
    ez=[0,4,7,4,2,5,9,5,0,4,7,12,11,7,5,2]; q=.2; i=0
    while q<A[9]-.2:
        if not B-.1<q<B+5.6: m.koy(q,piy(392*2**(ez[i%16]/12)),.13,.25,.25); (m.koy(q,bas(98*2**([0,-3,-5,-7][(i//4)%4]/12),.4),.3,-.1,.1) if i%2==0 else 0)
        q+=.27; i+=1
    m.bitir()
def dolmus():
    """argv[4] = tur olayları: g uzatma, c cebe, b çukur, k ulaştı. Motor çukurda sarsılır, asfaltta incelir"""
    m=Miks(); r=np.random.default_rng(34); O=json.load(open(sys.argv[4])); A=CFG['anlat']; n=m.n
    m.yatak(Y('motor',n),[(0,.03),(A[2]-.1,.03),(A[2]+.2,.006),(A[7]-.2,.006),(A[7]+.1,.03),(A[9]-.1,.03),(A[9]+.2,.006),(A[10]-.1,.006),(A[10]+.1,.018),(A[11],.018),(A[11]+.3,.004),(99,.004)],.1)
    def hisir(): y=nrm(f(nz(.13),1800,7500)); q=T(.13); return y*np.sin(np.pi*q/.13)*(1+.6*np.sin(2*np.pi*46*q))
    for i,(v,k) in enumerate(O):
        if k=='g': m.koy(v,hisir(),.05,(i%5-2)*.2,.1)
        elif k=='c': m.koy(v,V('kapi_kapan',i,1.5,.2),.7,.1,.2); m.koy(v+.05,homur(95,.3,.55),.3,.1,.2)
        elif k=='b': m.koy(v,gum(52,.7),1.2,0,.2); [m.koy(v+q,V('metal_yikil',i,1.6,.35),.32,.3,.2) for q in (.04,.3)]; m.koy(v+.32,gum(64,.5),.8,0,.2)
        else: [m.koy(v+j*.09,nota_c(h,.5),.2,.2,.3) for j,h in enumerate((1047,1568))]
    for i in range(20): m.koy(A[5]+.05+i*CFG['sur'][5]*.65/20,V('saat_tik',i,1.4,.06),.4,(i%10-5)*.1,.05)
    for a in (A[2]+.94,A[2]+1.79,A[2]+2.64,A[4]+.1,A[4]+2.5,A[4]+3.9): m.koy(a,V('tas_kon',0,1.6,.12),.4,0,.1)
    # saz: her notası telin kendi titreşimi (Karplus). Çukurda ve finalde susar
    def tel(h,d=.7):
        k=int(SR/h); b=r.uniform(-1,1,k); o=np.zeros(int(d*SR)); 
        for j in range(0,len(o),k): z=min(k,len(o)-j); o[j:j+z]=b[:z]; b=.497*(b+np.roll(b,1))
        return f(o,140,4200)
    ez=[0,3,5,7,5,3,2,0,-2,0,3,2,0,0,7,5]; q=.1; i=0
    while q<A[11]-.3:
        if not (A[8]-.2<q<A[9]): m.koy(q,tel(220*2**(ez[i%16]/12)),.16,-.25,.2); (m.koy(q,tel(110,.9),.14,.2,.2) if i%4==0 else 0)
        q+=.24 if i%4 else .30; i+=1
    m.koy(A[11]+CFG['sur'][11]+.1,gum(50,1.2),1.0,0,.4); [m.koy(A[11]+CFG['sur'][11]+.15+j*.13,tel(220*2**(h/12),1.4),.3,0,.4) for j,h in enumerate((7,3,0,-5))]; m.bitir()
def dugun():
    """Sokak düğünü. argv[3] anlatım klasörü. cfg.muzik [[v0,v1,s0,'davul'|'tam',hız]]: vuruşlar simülasyonun davuluyla aynı saatte (0,5 sn). cfg.ses_olay [[v,tür,şiddet,pan]]"""
    m=Miks(); n=m.n; r=np.random.default_rng(21); VU=.5; gun=Y('sokak',n) if _var('sokak') else Y('salon',n); m.yatak(gun,[(0,.012),(99999,.012)],.05)
    def zurna(h,d,on=0):
        q=T(d); g=np.interp(q,[0,.05],[on*.06,0]); p=np.cumsum(h*2**g*(1+.011*np.sin(2*np.pi*5.8*q)*np.minimum(1,q/.2)))/SR; y=sum(np.sin(2*np.pi*k*p)*a for k,a in ((1,.45),(2,.85),(3,1),(4,.7),(5,.5),(6,.3),(7,.18))); return f(y,500,5200)*np.minimum(1,np.minimum(q/.012,np.maximum(0,d-q)/.03))
    def dum(): q=T(.5); return np.sin(2*np.pi*(58*q+14*(1-np.exp(-q*26))))*np.exp(-q*7.5)+.25*f(nz(.5),200,900)*np.exp(-q*60)*3
    def tek(): q=T(.12); return f(nz(.12),1700,6500)*np.exp(-q*48)*2.2
    EZ=[[(0,1),(1,.5),(4,.5),(5,1),(4,.5),(1,.5),(0,1),(1,.5),(4,.5),(1,1),(0,1)],[(7,1),(8,.5),(7,.5),(5,1),(4,.5),(5,.5),(7,.5),(5,.5),(4,.5),(1,.5),(0,2)],[(12,1),(10,.5),(8,.5),(7,1),(8,.5),(7,.5),(5,.5),(4,.5),(5,.5),(7,.5),(4,.5),(1,.5),(0,1)],[(7,.5),(7,.5),(8,.5),(7,.5),(5,.5),(5,.5),(7,.5),(5,.5),(4,.5),(4,.5),(5,.5),(4,.5),(1,.5),(-2,.5),(0,1)]]
    for v0,v1,s0,tur,hz in CFG.get('muzik',[]):
        k0=int(np.ceil(s0/VU-1e-6)); k=k0
        while (v:=v0+(k*VU-s0)/hz)<v1-.02:
            b=VU/hz; kz=1 if tur=='tam' else .75; m.koy(v,dum(),(.95 if k%2==0 else .55)*kz,-.1,.18)
            for o,g in ((.5,.32),(.75,.24)) if k%2==0 else ((.25,.2),(.5,.34)): 
                if v+o*b<v1: m.koy(v+o*b,tek(),g*kz,.15,.12)
            if tur=='tam' and k%8==0:
                q=v
                for j,(d,u) in enumerate(EZ[(k//8)%4]):
                    L=min(u*b*1.01,v1-q)
                    if L>.05: m.koy(q,zurna(440*2**(d/12),L,on=-1 if j%3==0 else 0),.085,.2,.35)
                    q+=u*b
                L=min(8*b,v1-v); m.koy(v,zurna(220,L),.035,-.3,.3)
            k+=1
    son=-9
    for v,t,g,p in sorted(CFG.get('ses_olay',[])):
        if t=='a': m.koy(v,V('adim_tahta',int(v*37),.95+r.random()*.25,.2),.34*g,p,.12)
        elif t=='d': 
            m.koy(v,V('kapi_kapan',int(v*3),.85+r.random()*.2,.35),.85*g,p,.2); m.koy(v,gum(60,.5),.7*g,p,.1)
            if v-son>.25: m.koy(v-.12,homur(140+r.random()*90,.3,.55),.24*g,p,.15); son=v
        elif t=='rozet': m.koy(v,V('tas_kon',1,1.5,.12),.35*g,0,.1)
        elif t=='iyi': [m.koy(v+j*.07,nota_c(h,.5),.2*g,0,.25) for j,h in enumerate((659,880,1175))]
        elif t=='kotu': q=T(.4); m.koy(v,f(np.sign(np.sin(2*np.pi*(170*q-120*q*q))),80,1500)*np.exp(-q*5),.22*g,0,.1)
        elif t=='cizik': q=T(.35); m.koy(v,f(nz(.35),500,4500)*np.sin(np.pi*np.minimum(1,q/.35))*np.sin(2*np.pi*(14*q-18*q*q)),.5*g,0,.05)
        elif t=='kalem': [m.koy(v+j*.085+r.random()*.02,f(nz(.07),2200,7000)*np.hanning(int(SR*.07))[:len(T(.07))],.085*g,0,.05) for j in range(5)]
        elif t=='sayfa': q=T(.45); m.koy(v,f(nz(.45),700,6000)*np.sin(np.pi*q/.45)**2*(1+.6*np.sin(2*np.pi*23*q)),.16*g,0,.1)
        elif t=='vur': m.koy(v,V('metal_bukul',int(v*3),1.25,.6),.7*g,p,.2); m.koy(v,gum(70,.4),.6*g,p,.1)
        elif t=='korna': q=T(.28); m.koy(v,f(sum(np.sign(np.sin(2*np.pi*h*q)) for h in (415,523)),200,3000)*np.minimum(1,np.minimum(q/.01,(.28-q)/.02)),.12*g,p,.2)
        elif t=='alkis': q=T(3.2); m.koy(v,sum(np.convolve((r.random(len(q))<.0011)*r.uniform(.4,1,len(q)),np.exp(-np.arange(700)/110)*r.standard_normal(700))[:len(q)] for _ in range(3))*np.interp(q,[0,.3,2,3.2],[0,1,.8,0]),.12*g,0,.3)
    if CFG.get('defter'):  # davul çalmayan yerlerde kısık kontrbas yürüyüşü (hicaz)
        L=[(a-.3,b+.6) for a,b,*_ in CFG['muzik']]; D=[0,7,12,7,5,4,1,4,0,7,10,8,7,5,4,1]; q=.4; i=0
        while q<SURE-16:
            if not any(a<q<b for a,b in L): m.koy(q,bas(65.4*2**(D[i%16]/12),.6),.13 if i%2==0 else .09,-.1,.15)
            q+=.55; i+=1
    m.bitir()
def otopark():
    """Güvenlik odası: telsizden değnekçi bağırışı (iki kayıttan kesik), çarpınca karıncalanma, girince onay sesi. Müzik yok, alttan tek nota gerilim."""
    m=Miks(); n=m.n; r=np.random.default_rng(31); O=json.load(open(f'{K0}/sahneler/as_otopark_olay.json')); X=[_oku(f'{K0}/dua/ses/{a}.ogg').mean(1) for a in ('as_gel_bagir','as_oto_bagir')]
    KES={5:(0,[.18,.87,1.61,2.56,3.6,4.68],.36),2:(0,[5.83,6.49,7.39,8.33,9.3],.38),1:(0,[10.18,11.03,11.82,12.78,13.73],.38),3:(0,[14.62,15.38,16.19,17.14,18.09],.44),0:(1,[0,.92,1.82,2.7,3.58],.27),4:(1,[4.48,5.42,6.34,7.26,8.17],.33)}
    q=m.r; ug=np.sin(2*np.pi*50*q)*.6+np.sin(2*np.pi*100*q)*.4+np.sin(2*np.pi*150*q)*.15; m.a+=(ug*.012+f(nz(SURE),200,1800)[:n]*.006)[:,None]
    B=O['sinir']+[O['sure']]
    for a,b in zip(B,B[1:]):  # bölüm boyunca yükselen gerilim
        d=b-a; t=T(d); h=np.interp(t,[0,d],[55,82]); y=np.sin(2*np.pi*np.cumsum(h)/SR); y=(y+.4*np.sign(y)*abs(y)**.5)*np.interp(t,[0,.3,d-.4,d],[0,.35,1,0]); vur=.55+.45*np.maximum(0,np.sin(2*np.pi*(2 if d<8 else 2.5)*t))**3; m.koy(a,y*vur,.13,0,.1); m.koy(a-.02,V('saat_tik',0,.6,.1),.7,0,.1); m.koy(a,f(nz(.12),1500,7000)*np.exp(-T(.12)*30),.12)
    i=0; son=-9; sc=-9
    for v,k,p,w in O['olay']:
        if k=='w':
            if v-son<.36: continue
            son=v; i+=1; z,L,U=KES[w]; y=X[z][int(L[i%len(L)]*SR):][:int(U*SR)].copy(); y[-1800:]*=np.linspace(1,0,1800); y/=abs(y).max(); y=np.tanh(f(y,480,2700)*3.2); y+=f(nz(len(y)/SR),900,3000)[:len(y)]*.05; m.koy(v,y,.42,0,.12); m.koy(v+len(y)/SR,f(nz(.05),1200,4000),.10)
        elif k=='ok': [m.koy(v+j*.075,nota_c(h,.6),.26*(1 if w==1 else .8),p,.2) for j,h in enumerate((784,1175))]
        elif k=='c':
            gz=w*(1 if v-sc>.12 else .5); sc=v; m.koy(v,V('kapi_kapan',int(v*9),1.1+r.random()*.5,.3),.9*gz,p,.15); m.koy(v,metal(700+r.random()*600,.4,12),.10*gz,p,.15); q=T(.45); m.koy(v+.1,f(nz(.45),700,8000)*np.exp(-q*5),.20*gz,p,.05)
        else: q=T(.5); m.koy(v,np.sign(np.sin(2*np.pi*160*q))*np.minimum(1,(.5-q)/.05)*.5,.10*w,p,.1)
    m.bitir(hedef=.13)
def _var(ad): import glob; return bool(glob.glob(f'{K0}/osl_sesler/{ad}_*.ogg'))
K0=os.path.dirname(os.path.abspath(__file__))
def sm(u): u=min(1,max(0,u)); return u*u*(3-2*u)
from osl_ses import _FF,_oku
{'as_otopark':otopark,'as_dolmus':dolmus,'as_halay':halay,'as_terlik':terlik,'as_gel':gel,'as_ofis':ofis,'as_katman':katman,'as_kahve':kahve,'as_klasor':klasor}.get(ad,dugun)()
