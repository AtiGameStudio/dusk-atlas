"""One Screw Left 2B sahnelerinin sesleri. python iso/dv_ses.py <sahne> <çıktı.wav> [anlatım klasörü]"""
from osl_ses import *
A=CFG.get('anlat',[])
def nota(hz,d=2.2,s=3): q=T(d); return (np.sin(2*np.pi*hz*q)+.3*np.sin(2*np.pi*hz*2*q)*np.exp(-q*4)+.16*np.sin(2*np.pi*hz*4.02*q)*np.exp(-q*11))*np.minimum(1,q/.004)*np.exp(-q*s)
def ped(m,fr,K,k=1): m.yatak(np.stack([sum(np.sin(2*np.pi*(h+(c-.5)*.35)*m.r+i) for i,h in enumerate(fr))/len(fr)*1.4 for c in (0,1)],1),K,.2)
def dusus():
    m=Miks(); n=m.n
    v=np.where(m.t<1,0,np.where(m.t<16.8,81*np.tanh(9.81*(m.t-1)/81),21.9))
    for lo,hi,k in ((120,500,.10),(500,1600,.075),(1600,5000,.05)): m.a+=(nrm(st(n,lo,hi))*((v/81)**(1.2 if hi<900 else 2))[:,None])*k
    m.yatak(Y('sokak',n),[(0,.004),(12,.008),(16.5,.035),(22,.03),(49,.03)],.1)
    m.koy(1.0,V('kapi_kapan',0,1.3),.5); m.koy(1.02,fosur(.7,400,3000),.10)
    for i in range(1,49): m.koy(i,V('saat_tik',i,1.0+.1*(i%2),.1),.20 if i<17 or i>30 else .15,.2,.2)
    m.koy(16.8,gum(44,1.8),1.3,.1,.5); m.koy(16.8,V('patlama_tahta',0,.45),.9,.1,.4); [m.koy(16.95+i*.11,V('tugla',i,.7+.1*(i%4)),.35*.85**i,.2*(-1)**i,.4) for i in range(9)]
    for i,x in enumerate((40.4,41.25,41.8,42.15)): m.koy(x,V('mantar',0,.55+.05*i),.9*.6**i,-.1,.3)
    m.koy(32.3,nota(98,3,1.4),.25,0,.9); m.koy(44.7,V('zil',0,.7),.25,-.4,.7); m.bitir()
def goz():
    m=Miks(); n=m.n
    for i in range(int(15/.3)):
        q=.15+i*.3; m.koy(q,V('adim_tahta',i%2,1.25 if i%2 else 1.0,.2),.55 if not 7.7<q<12.8 else .14,.45*(-1)**i,.15)
    m.koy(7.6,fosur(.5,500,4000),.12); m.koy(12.7,fosur(.5,500,4000),.12); m.koy(15.2,V('kapi_kapan',0,.7),.6,0,.4)
    e=[(0,0),(15.2,0),(15.7,.05),(25.8,.05),(26.4,0),(48,0)]; ped(m,[330],e)   # hiç değişmeyen nota; arkadaki akor kayar
    k=np.interp(m.t,[15.2,17.8,20.4,21.9,22.5],[0,1,0,.6,.6]); ph=np.cumsum(110*2**(k*7/12))/SR; y=(np.sin(2*np.pi*ph)+.5*np.sin(4*np.pi*ph)+.4*np.sin(3*np.pi*ph)); m.yatak(np.stack([y]*2,1),[(0,0),(15.2,0),(15.8,.05),(21.8,.05),(22.4,0),(48,0)],.2)
    m.koy(26.4,gum(40,1.6),.6,0,.5); ped(m,[55,82.5,110.4,165],[(0,0),(26.4,0),(28,.09),(37.7,.13),(38,.02),(41,.05),(48,.04)])
    for i in range(12): m.koy(26.9+i*.96,V('saat_tik',i,.7,.12),.3,0,.7)
    m.koy(38,V('gong_vur',0,.9,lp=1500),.55,0,.6); m.bitir()
def kibrit():
    m=Miks(); n=m.n; r=np.random.default_rng(2); ped(m,[73.4,110],[(0,.03),(32,.03),(34,.06),(45,.09),(45.6,0),(50,0)])
    for i in range(0,100,4): m.koy(.0+i*.012,V('tas_kon',i,1.1+r.random()*.5),.22,r.random()*1.2-.6,.1)
    m.koy(2.4,V('cekmece',0,1.3),.6,0,.2); [m.koy(5.4+i*.12,V('tas_kon',i,1.4),.25,-.6+i*.12,.1) for i in range(10)]
    [m.koy(10.7+i/14,V('kapi_kapan',i,1.9+r.random()*.4,.07),.22,r.random()*1.2-.6,.1) for i in range(46)]
    for i in range(9): m.koy(17.9+i*.62,V('cekmece',i,1.7,.35),.5,.5*(-1)**i,.2); m.koy(17.95+i*.62,nota(293.7*2**([0,2,4,7,9,12,14,16,19][i]/12),1.2,4),.16,0,.4)
    m.koy(23.8,fosur(1.3,600,5000),.16); [m.koy(23.8+i*.05,V('tas_kon',i,1.3),.14,r.random()-.5,.1) for i in range(26)]; m.koy(28.2,nota(73.4,3,1.2),.5,0,.6)
    [m.koy(32+i*.05,V('tas_kon',i,.9+r.random()*.6),.3,r.random()*1.4-.7,.2) for i in range(30)]
    L=CFG['boy']; w=[.5+math.sqrt(d) for d in L]; b=A[7]+1.9
    for k,d in enumerate(L):
        s=11.5*w[k]/sum(w)
        for i in range(d): m.koy(b+s*(i+1)/d,nota(220*2**(min(i,50)/50*2),.35,14),.10+.12*i/50,.4*math.sin(i),.2); m.koy(b+s*(i+1)/d,V('tas_kon',i,1.5),.13)
        b+=s; m.koy(b,V('kapi_kapan',k,1.2,.2),.4,0,.3)
    m.koy(b+.42,V('kapi_kapan',0,.55),1.2,0,.4); m.koy(b+.42,gum(60,.8),.7)
    for i,h in enumerate((293.7,370,440,587)) if L[-1]<=50 else (): m.koy(b+.75+i*.11,nota(h,3,1.6),.3,.3*(-1)**i,.7)
    m.bitir()
def yeniyil():
    m=Miks(); n=m.n; r=np.random.default_rng(5); ped(m,[130.8,196,246.9,329.6],[(0,.035),(24,.03),(37,.05),(41,.04)]); m.yatak(Y('salon',n),[(0,.012),(24,.02),(41,.02)],.2)
    for i in range(int(41/.5)): m.koy(i*.5,V('saat_tik',i,1.2+.15*(i%2),.08),.10,.2*(-1)**i,.2)
    for q,(a,s) in enumerate(((.6,A[1]-.3),(A[1],A[2]+.3),(A[4]+.3,20.9),(22.3,24),(A[5]+.1,28),(A[6]+.5,A[7]),(A[7],A[8]))):
        m.koy(a,V('zil',0,.6+.05*q),.5,0,.8); t0=a+.1
        for k in range(int((s-t0)/.45)): z=t0+k*.45; m.koy(z,V('patlama_tahta',k,1.3+r.random()*.6,.4,2600),.24,r.random()*1.2-.6,.9); [m.koy(z+.12+r.random()*.5,V('tas_kon',j,2.6+r.random(),.04),.10,r.random()*1.4-.7,.4) for j in range(7)]
    for i in range(11): m.koy(A[3]+.1+i*.24,nota(261.6*2**([0,2,4,7,9,12,14,16,19,21,24][i]/12),1.4,4),.2,-.5+i*.1,.5)
    m.koy(8.6,fosur(3,300,2600),.07); m.koy(21,fosur(2,300,2600),.07); m.koy(28,fosur(2,300,2600),.07); m.koy(A[8],V('gong_vur',0,1,lp=2500),.4,0,.7); m.bitir()
def mors():
    m=Miks(); n=m.n; P=CFG['bitis']+1.6
    m.yatak(Y('gol_dalga',n),[(0,.03),(P,.03),(P+.02,0),(99,0)],.1); c=st(n,40,220); m.yatak(nrm(c),[(0,.015),(P-.1,.07),(P,0),(99,0)],.1)
    g=np.zeros(n); g[G.integers(0,n,int(SURE*14))]=G.random(int(SURE*14))**3; cr=f(np.convolve(g,np.exp(-np.arange(400)/60),'same'),700,6000); m.yatak(np.stack([cr]*2,1)/np.abs(cr).max(),[(0,.10),(P-.1,.45),(P,0),(99,0)],.15)
    for i,(a,b) in enumerate(CFG['tik']):
        m.koy(a,V('saat_tik',0,.9,.05),.75,-.1,.12); m.koy(b,V('saat_tik',1,1.35,.04),.4,-.1,.12); d=int((b-a)*SR); q=np.arange(d)/SR; w=np.minimum(1,np.minimum(q,q[::-1])/.004); m.koy(a,np.sin(2*np.pi*640*q)*w,.16,-.1,.1)
    m.koy(P+.02,gum(34,3.5),2.6,0,.9); m.koy(P+.02,V('patlama_tahta',0,.32),2.0,-.2,.8); m.koy(P+.1,V('metal_yikil',0,.4),.9,.3,.8); [m.koy(P+.2+i*.17,V('tugla',i,.5+.1*(i%4)),.7*.85**i,.5*(-1)**i,.6) for i in range(11)]; [m.koy(P+.15+i*.1,V('zil',0,1.8+.2*i,.3),.18,.5*(-1)**i,.6) for i in range(6)]
    q=T(5); m.koy(P+.8,np.sin(2*np.pi*3150*q)*np.exp(-q*1.1),.05); m.yatak(Y('tunel',n),[(0,0),(P+2,0),(P+5,.012),(99,.012)],.3)
    m.bitir(hedef=.14)
def fener():
    D=SURE; n=int(D*SR); a=np.zeros((n+6*SR,2)); hz=[146.8*2**(k/12) for k in (36,33,31,28,24,21,19,16,12,7,0)]
    for i in range(11):
        tur=20-i
        for k in range(tur):
            j=int(k*D/tur*SR); x=nota(hz[i],4,1.3+i*-.05+.6*(10-i)/10); x=x[:4*SR]*(.10+.02*i); p=(.6*math.sin(i*1.9+.6)+1)*math.pi/4; a[j:j+len(x),0]+=x*math.cos(p); a[j:j+len(x),1]+=x*math.sin(p)
    t=T(3); ir=np.stack([f(nz(3),200,4500)*np.exp(-t*2.2) for _ in 'LR'],1); ir/=np.sqrt((ir**2).sum(0)); w=np.stack([fftconvolve(a[:,c],ir[:,c]) for c in (0,1)],1); w[:len(a)]+=a*1.4
    o=np.zeros((n,2)); [o.__iadd__(np.pad(w[s:s+n],((0,max(0,n-len(w[s:s+n]))),(0,0)))) for s in range(0,len(w),n)]
    d=Y('gol_dalga',n+SR); k=np.linspace(0,1,SR)[:,None]; d[:SR]=d[:SR]*np.sqrt(k)+d[n:n+SR]*np.sqrt(1-k); o=o/np.sqrt((o**2).mean())*.13+d[:n]*.022
    o=np.tanh(o*1.1); o*=min(1,.95/np.abs(o).max()); wavfile.write(out,SR,(o*32767).astype('<i2')); print('ses',D,'tepe',np.abs(o).max().round(2))
def kulak():
    m=Miks(); ped(m,[98,147],[(0,.02),(34,.02)]); C={}
    for c,i in ((0,3),(1,7)):
        x=wavfile.read(f'{ANLAT}/{ad}_{i}.wav')[1].astype(float); k=np.geomspace(110,7000,6); y=0; g=np.random.default_rng(4)
        for a,b in zip(k,k[1:]): e=f(np.abs(f(x,a,b)),None,28); y=y+np.maximum(e,0)*nrm(f(g.standard_normal(len(x)),a,b))
        C[c]=nrm(y)
    for t,c in CFG['boguk']: m.koy(t,C[c],.13,0,.02); m.koy(t-.18,V('saat_tik',0,1.2,.05),.10); m.koy(t+len(C[c])/SR+.05,V('saat_tik',1,.9,.05),.10)
    m.bitir(hedef=.13)
MORS=dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ','.- -... -.-. -.. . ..-. --. .... .. .--- -.- .-.. -- -. --- .--. --.- .-. ... - ..- ...- .-- -..- -.-- --..'.split()))
def titanik():
    m=Miks(); n=m.n; UY,BUZ,SON,SAB=(CFG[k] for k in ('uyku','buz','son','sabah')); hz={'Titanic':720,'Carpathia':560,'Frankfurt':470,'Mount Temple':610,'ben':860}
    m.yatak(Y('gol_dalga',n),[(0,.012),(UY,.012),(UY+1,.02),(SON,.03),(SAB,.02),(99,.014)],.2); cr=f(G.standard_normal(n),1500,5000); m.yatak(np.stack([nrm(cr)]*2,1),[(0,.006),(SON-.1,.008),(SON,.0),(SAB,.0),(SAB+.5,.006),(99,.004)],.1)
    for t,k,y in CFG['mesaj']:
        if k in hz:
            b=.034; q=t-.72 if k!='ben' else t-.35; dur=(1.9 if k=='Titanic' else 1.4); son=q+dur
            for h in y.upper():
                if q>son: break
                if h==' ': q+=b*3; continue
                for c in MORS.get(h,''): d=b if c=='.' else b*3; z=T(d); m.koy(q,np.sin(2*np.pi*hz[k]*z)*np.minimum(1,np.minimum(z,d-z)/.004),.085 if k=='Titanic' else .06,{'Titanic':.0,'Carpathia':.5,'Frankfurt':-.5}.get(k,.3),.25); q+=d+b
                q+=b*2
            m.koy(t,V('mantar',0,1.5),.22,0,.1)
        elif k=='saat': m.koy(t,V('saat_tik',0,.8,.1),.4,0,.3)
        else: m.koy(t,V('tas_kon',0,.8),.3,0,.2)
    m.koy(UY-.1,V('kapi_kapan',0,.8),.35,0,.3); m.koy(BUZ,V('metal_bukul',0,.42),.95,.5,.6); m.koy(BUZ+.1,gum(34,2.4),1.0,0,.5); m.koy(BUZ+.9,V('metal_bukul',1,.5),.5,.6,.6)
    m.koy(SON,nota(82.4,3.2,1),.35,0,.8); m.koy(39.6,nota(110,3.2,1),.3,0,.8); m.koy(39.6,nota(164.8,3.2,1),.16,0,.8); m.bitir(hedef=.12)
def kare(hz,d,duty=.5,s=0): q=T(d); return (((hz*q)%1<duty)*2.-1)*np.minimum(1,q/.002)*np.minimum(1,(d-q)/.004)*np.exp(-q*s)
def penalti():
    m=Miks(); n=m.n; N=lambda k:440*2**((k-69)/12); bpm=.15
    kal=[(0,57,[57,60,64,69]),(1,53,[53,57,60,65]),(2,55,[55,59,62,67]),(3,52,[52,56,59,64])]
    for i in range(int(SURE/bpm)):
        t=i*bpm; bar=int(t/(bpm*16)); _,b,a=kal[bar%4]; sus=5<t<5.6 or 30.6<t<31.2; dus=7.4<t<26.4
        if sus: continue
        if i%4==0 or i%8==3: m.koy(t,kare(N(b-24),bpm*1.6,.5,5),.10,0,0)
        if i%2==0: m.koy(t,kare(N(a[(i//2)%4]+(12 if (i//8)%2 else 0)),bpm*.9,.25,9),.035 if dus else .055,.3*(-1)**(i//2),.05)
        if i%8==4: m.koy(t,nz(.09)*np.exp(-T(.09)*38),.05,0,0)
        if i%2 and not dus: m.koy(t,nz(.03)*np.exp(-T(.03)*150),.02,0,0)
    tr=nrm(f(G.standard_normal(n),350,2600)); trib=np.round(tr*6)/6
    m.yatak(np.stack([trib]*2,1),[(0,.02),(4.6,.03),(5.4,.05),(5.7,.13),(7.2,.05),(7.5,.012),(26.4,.015),(30.4,.03),(31.1,.05),(31.4,.13),(33,.06),(34,.03)],.05)
    for t0 in (5,30.6):
        m.koy(t0,gum(70,.25),.9); m.koy(t0,kare(180,.06,.5,30),.3); q=T(.5); m.koy(t0+.55,np.sin(2*np.pi*(300*q+500*q*q))*.3,.25)
        for j,k in enumerate((72,76,79,84,79,84)): m.koy(t0+.62+j*.09,kare(N(k),.09,.5),.09)
    for t in (1.7,2.8,3.9,27.3,28.4,29.5): m.koy(t,kare(N(72),.11,.5),.12)
    for i in range(48): m.koy(7.7+i*2.3/48,kare(N(60+i*.4),.025,.5),.045,.4*math.sin(i))
    m.koy(10,kare(N(84),.25,.25,6),.1)
    for t,k in ((11.6,60),(13.2,59),(15.4,72)): [m.koy(t+j*.05,kare(N(k-12+j),.05,.25),.06) for j in range(16 if k==72 else 8)]; m.koy(t+.85,kare(N(k+12),.3,.5,7),.10)
    m.koy(22.5,kare(N(50),.3,.5,3),.09); m.koy(22.85,kare(N(46),.5,.5,3),.09); m.koy(24.4,kare(N(64),.12,.5),.09); m.koy(24.55,kare(N(67),.3,.5,5),.09)
    m.a=np.round(m.a*90)/90; m.bitir(hedef=.13)
def tabela():
    m=Miks(); n=m.n; r=np.random.default_rng(3); m.yatak(Y('salon',n),[(0,.03),(26,.03),(35,.02),(39,.006),(41,.003)],.4); ped(m,[110,164.8],[(0,0),(30,.0),(33,.02),(41,.05)])
    def anons(t,k=1): [m.koy(t+i*.42,nota(h,1.6,2.2),.14*k,.3,.9) for i,h in enumerate((523,659,784,1047))]
    anons(.3); anons(20.6,.6); anons(35.6)
    for i,(t,S,_,*g) in enumerate(CFG['sayfa']):
        if t<0: continue
        ge=g[0] if g else .05
        for j in range(11):
            t0=t+j*ge; L=max(len(S[j].strip()),len(CFG['sayfa'][i-1][1][j].strip()))
            for q in range(L*5): u=r.random(); m.koy(t0+u*.75,V('tas_kon',q,1.7+r.random()*.7,.03),.075*(1.1-u*.5),r.random()*1.2-.6,.12)
            if L: m.koy(t0+.76,V('mantar',0,2.2,.05),.05)
    m.bitir(hedef=.12)
def virgul():
    m=Miks(); A=CFG['anlat']; ped(m,[98,146.8,196],[(0,.02),(A[5]-.3,.03),(A[5],0),(A[6]-.1,0),(A[6],.045),(40,.03)])
    for i in range(9): m.koy(A[1]+CFG['kel'][i],V('tas_kon',i,.8),.3,0,.1)
    m.yatak(Y('motor',m.n),[(0,0),(A[2],0),(A[2]+.5,.05),(A[2]+2.6,.05),(A[2]+3.2,0),(50,0)],.1); m.koy(A[3]+.9,V('kapi_kapan',0,1.1),.4); m.koy(A[4]+1.9,V('cekmece',0,1.1),.4)
    q=A[5]+CFG['dus']; m.koy(q-.6,np.sin(2*np.pi*np.cumsum(np.linspace(900,240,int(.6*SR)))/SR)*.3,.3); m.koy(q,V('damla',0,.6),.9,0,.5); m.koy(q,gum(60,.7),.8); m.koy(q+.05,V('su_carp',0,1.1),.5,0,.3)
    m.koy(A[6]+.05,V('kapi_kapan',1,.6),1.0,0,.6); m.koy(A[6]+.4,V('kapi_kapan',1,.62),.9,0,.6)
    for i in range(18): m.koy(A[6]+1.6+i*.06,V('zil',0,2+.05*i,.12),.1,.4*math.sin(i),.2)
    for i in range(8): m.koy(A[7]+.5+i*.14,V('mantar',i,1.2+.06*i),.4,-.3+i*.08,.1)
    m.bitir()
def kuf():
    m=Miks(); n=m.n; A=CFG['anlat']; r=np.random.default_rng(6); lo=st(n,60,500); m.yatak(nrm(lo),[(0,.03),(12,.045),(24,.015),(37,.01)],.3)
    for i in range(150): t=13.5*r.random()**.8; m.koy(t,V('damla',i,.35+.4*r.random(),.25,1800),.16,r.random()*1.4-.7,.3); m.koy(t+.05,V('mantar',i,.35+.3*r.random(),.2,900),.14,r.random()-.5,.2)
    for i in range(37): m.koy(5.7+i*.06,nota(392*2**([0,2,4,7,9][i%5]/12+(i//5%3)),.6,8),.09,r.random()*1.4-.7,.5)
    for i in range(60): t=13.8+9*r.random(); m.koy(t,V('fici_gicir',i,1.6+r.random(),.12),.10*(1-(t-13.8)/11),r.random()*1.4-.7,.3)
    ped(m,[98,147,196,246.9],[(0,.015),(A[4]-.2,.015),(A[4]+.5,.06),(36,.05)])
    for i in range(45): m.koy(A[5]+i*1.6/60+.05,V('tas_kon',i,1.4),.2,.5*math.sin(i),.2)
    for k in range(20): t=A[5]+1.6+k*.62; [m.koy(t+d,V('kapi_kapan',1,2.1,.07),.10,-.2,.3) for d in (0,.11)]
    m.bitir()
def trafik():
    m=Miks(); n=m.n; A=CFG['anlat']; d=json.loads(subprocess.run(['node','-e',"import('file:///'+process.argv[1].replace(/\\\\/g,'/')).then(M=>{const K=M.sim({sure:38});console.log(JSON.stringify(K.map(k=>k[1])))})",os.path.join(os.path.dirname(os.path.abspath(__file__)),'sahneler','dv_trafik_sim.js')],capture_output=True,check=True,text=True).stdout); d=np.array(d); tk=np.arange(len(d))/30
    for j in range(0,22,3): # motor sesi hızla değişir
        v=np.interp(m.r,tk,d[:,j]); ph=np.cumsum(38+v*7+j*1.3)/SR; y=((ph%1)*2-1)*(.35+.65*v/12); y=f(y,None,420); p=(math.sin(j)+1)*math.pi/4; m.yatak(np.stack([y*math.cos(p),y*math.sin(p)],1),[(0,.05),(38,.05)],.05)
    fren=(d[:-4]-d[4:])>.55
    for j in range(22):
        son=-9
        for i in np.nonzero(fren[:,j])[0]:
            t=i/30
            if t-son>1.6 and t>6: m.koy(t,V('metal_bukul',j,2.6,.18),.07,.7*math.sin(j),.15); son=t
    m.koy(6.8,V('metal_bukul',0,2.0,.4),.3,0,.3)
    dur=(d<.5).any(1); son=-9; r=np.random.default_rng(2)
    for i in np.nonzero(dur)[0]:
        t=i/30
        if t-son>1.3: h=[370,440,330,392][r.integers(4)]; q=T(.28); m.koy(t,(np.sign(np.sin(2*np.pi*h*q))+np.sign(np.sin(2*np.pi*h*1.26*q)))*np.minimum(1,np.minimum(q,.28-q)/.02),.028,r.random()*1.4-.7,.4); son=t+r.random()
    m.koy(A[6],nota(523,1.6,3),.16,0,.5); m.koy(A[6]+.14,nota(784,1.6,3),.14,0,.5); ped(m,[130.8,196,261.6],[(0,0),(A[7]-1,0),(A[8],.05),(38,.05)]); m.bitir()
def guvercin():
    m=Miks(); n=m.n; A=CFG['anlat']; r=np.random.default_rng(4); w=st(n,90,700); m.yatak(nrm(w),[(0,.05),(A[3]-.1,.07),(A[3],.03),(A[4]-.05,.03),(A[4],.07),(A[5]-.05,.08),(A[5],0),(50,0)],.05)
    for b,*_ in CFG['gaga']: m.koy(b,V('tas_kon',int(b*9),1.25),.6,0,.1); m.koy(b,V('kapi_kapan',1,2.6,.06),.3,0,.1)
    def gu(t,k=.12,p=0): q=T(.55); h=np.interp(q,[0,.15,.4,.55],[300,380,330,300]); m.koy(t,np.sin(2*np.pi*np.cumsum(h)/SR+3*np.sin(2*np.pi*27*q))*np.sin(np.pi*q/.55)**.7,k,p,.2)
    gu(.4); gu(5.4); gu(A[3]+.5,.12,-.5); gu(A[3]+1.2,.1,.5); gu(A[3]+2,.12,0); gu(A[5]+.3,.14); gu(A[7]+1.6,.16,.4)
    for i,o in enumerate((1,0,1)): t=A[3]+1.6+i*.3; m.koy(t,nota(660 if o else 196,.5,6),.2); 
    for i in range(16): m.koy(A[4]+.35+i*.3,V('tas_kon',i,2.4,.05),.12,.4,.1)
    for k in range(4): # gülme: kısa ünlü darbeleri
        for i in range(8): h=[150,190,130,170][k]*(1.15-.03*i); q=T(.11); y=((q*h)%1*2-1); y=f(y,500,1100)+.5*f(y,None,400); m.koy(A[5]+1.4+k*.07+i*.17,y*np.sin(np.pi*q/.11),.16,-.6+k*.4,.35)
    m.koy(A[6]+1.05,V('kapi_kapan',0,.7),1.0,0,.4); m.koy(A[6]+1.05,gum(60,.6),.6)
    for i in range(16): m.koy(A[7]-.2+i*.16,fosur(.16,300,1800),.09,-.4+i*.06,.2)
    ped(m,[146.8,220,277.2],[(0,0),(A[7]-.4,0),(A[7]+.6,.05),(38,.05)]); m.bitir()
def derin():
    m=Miks(); n=m.n; A=CFG['anlat']; y=CFG['yik']; m.yatak(Y('tunel',n,0,.7),[(0,.01),(5,.02),(9,.07),(24,.11),(A[7]+2,.05),(A[8]-.4,.02),(36,.01)],.3)
    for t in (.52,1.57): m.koy(t,V('tas_kon',0,.8),.5,.1,.2); m.koy(t,gum(70,.4),.3)
    m.koy(y,V('tugla',0,1),.8,.15,.4); m.koy(y,V('patlama_tahta',0,.7,.5,1800),.4,.1,.3)
    for i in range(26): t=A[1]+i*.62; m.koy(t,V('adim_tahta',i,.8,.2,1200),.10,.3*(-1)**i,.6)
    for k,t in enumerate((A[2]+.7,A[2]+2.1)): d=1.1; q=T(d); h=np.interp(q,[0,.2,.8,d],[150,190,165,120])*(1-.12*k); w=(np.cumsum(h)/SR%1)*2-1; m.koy(t,(f(w,280,620)+.5*f(w,900,1500))*np.sin(np.pi*q/d)**.6,.16,-.3+.5*k,.7)
    for i in range(10): m.koy(A[3]+.2+i*.3,V('damla',i,.7+.1*(i%3)),.12,.5*math.sin(i),.6)
    for i in range(5): m.koy(A[4]+.5+i*.3,V('fici_gicir',i,.55,.5,900),.35,-.2+i*.08,.4)
    m.koy(A[4]+2.2,gum(48,1.2),.8,.1,.4); m.koy(A[4]+2.2,V('tas_kon',1,.55),.6,.1,.5)
    w=st(n,350,1500); lf=1+.4*np.sin(m.r*2.1); m.yatak(nrm(w)*lf[:,None],[(0,0),(A[5]-.3,0),(A[5]+.3,.09),(A[6],.05),(A[7],.02),(A[7]+2,0),(36,0)],.3)
    m.yatak(Y('salon',n,0,.9),[(0,0),(A[6],0),(A[6]+1,.05),(A[7]+.2,.05),(A[7]+2.6,0),(36,0)],.6)
    for k in range(18): m.koy(A[7]+.5+k*.1,f(nz(.12),None,500)*np.exp(-T(.12)*30),.07,0,.5)
    ped(m,[73.4,110,146.8],[(0,0),(9,.02),(24,.05),(A[8]-.3,.01),(A[8]+.6,.05),(36,.05)]); m.bitir()
def eyfel():
    m=Miks(); A=CFG['anlat']; kg=lambda t,k=.22,p=.2: (m.koy(t,fosur(.42,900,7000),k,p,.12),m.koy(t+.33,V('tas_kon',2,1.5,.12,900),k*.8,0,.1))
    def flas(t): m.koy(t,V('kapi_kapan',1,2.8,.05),.4,.2,.1); m.koy(t,nz(.09)*np.exp(-T(.09)*45),.10,.2,.2); q=T(1.3); m.koy(t+.12,np.sin(2*np.pi*np.cumsum(np.interp(q,[0,1.3],[2600,7600]))/SR)*np.exp(-q*1.6)*np.minimum(1,q/.1),.010,.3,.1)
    dg=lambda t: (m.koy(t+.12,V('kapi_kapan',0,.9,.3),.6,0,.2),m.koy(t+.12,gum(75,.35),.5))
    for t in CFG['flas']: flas(t)
    for a in (A[1],A[2],A[3]): kg(a-.3)
    for t in (CFG['damga'],CFG['gizli'],CFG['odendi']): dg(t)
    for t in (CFG['ac'],CFG['ac']+.55): m.koy(t,fosur(.5,500,5000),.3,0,.1)
    for i in range(4): m.koy(A[3]+1.9+i*.22,fosur(.2,1500,8000),.24,-.3+i*.2,.1)
    for i in range(5): kg(A[5]-.3+i*.42,.2,.3-i*.15)
    m.koy(A[5]+3.2,V('tas_kon',0,1.8),.25,0,.1); kg(A[6]+.1,.3)
    m.yatak(Y('saat_dis',m.n,0,1),[(0,.03),(42,.03)],.1); m.yatak(st(m.n,60,300),[(0,.02),(42,.02)],.1)
    for i in range(41): m.koy(i*1.,nota([73.4,73.4,87.3,82.4][i//4%4],.5,7),.13 if i%4 else .2,-.1,.1)
    m.bitir()
if __name__=='__main__': globals()[ad[3:]]()
