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
if __name__=='__main__': globals()[ad[3:]]()
