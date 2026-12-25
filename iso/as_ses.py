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
from osl_ses import _FF
{'as_ofis':ofis,'as_katman':katman,'as_kahve':kahve,'as_klasor':klasor}[ad]()
