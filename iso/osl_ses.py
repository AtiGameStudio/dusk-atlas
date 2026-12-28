"""One Screw Left sesleri (gerçek kayıt + Earshot; bas vuruşları sentez). python iso/osl_ses.py osl_gol|osl_turk|osl_bira <çıktı.wav>"""
import sys, os, json, math, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
from scipy.interpolate import PchipInterpolator
SR=48000; ad,out=sys.argv[1],sys.argv[2]; G=np.random.default_rng(7)
CFG=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sahneler',ad+'.json'),encoding='utf-8')); _K=np.array(CFG['zaman'],float); _v=np.linspace(0,_K[-1,1],20001); _s=PchipInterpolator(_K[:,1],_K[:,0])(_v)
Z=lambda q: float(np.interp(q,_s,_v))  # sahne → video saniyesi
SURE=float(_K[-1,1]); ANLAT=sys.argv[3] if len(sys.argv)>3 else ''
def f(x,lo=None,hi=None,o=2):
    if lo and hi: s=butter(o,[lo,hi],'bandpass',fs=SR,output='sos')
    elif lo: s=butter(o,lo,'highpass',fs=SR,output='sos')
    else: s=butter(o,hi,'lowpass',fs=SR,output='sos')
    return sosfilt(s,x)
nz=lambda d: G.standard_normal(int(d*SR)); T=lambda d: np.arange(int(d*SR))/SR
def sigdir(y,yer,i):  # dublaj cümlesi yuvasına sığmıyorsa en fazla %22 hızlandır
    k=len(y)/SR/yer
    if k<=1: return y
    print(f'  cümle {i}: {len(y)/SR:.2f} sn, yer {yer:.2f} sn, hız {min(k,1.22):.2f}'+(' TAŞIYOR' if k>1.22 else ''))
    return np.frombuffer(subprocess.run([_FF,'-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={min(k,1.22):.3f}','-f','f32le','-'],input=y.astype(np.float32).tobytes(),capture_output=True,check=True).stdout,np.float32).astype(float)
class Miks:
    def __init__(s,ters=0): s.n=int(SURE*SR); s.a=np.zeros((s.n,2)); s.w=np.zeros((s.n,2)); s.r=np.arange(s.n)/SR; son=_K[-1,0]; s.t=(son-np.interp(SURE-s.r,_v,_s)) if ters else np.interp(s.r,_v,_s); s.z=(lambda q: SURE-Z(son-q)) if ters else Z
    def koy(s,t,x,k=1,pan=0,yanki=.15,v=0):
        i=int((t if v else s.z(t))*SR)
        if i<0: x=x[-i:]; i=0
        m=min(len(x),s.n-i)
        if m<=0: return
        a=(pan+1)*math.pi/4; y=np.stack([x[:m]*math.cos(a),x[:m]*math.sin(a)],1)*k; s.a[i:i+m]+=y; s.w[i:i+m]+=y*yanki
    def zarf(s,K): return np.interp(s.t,[a for a,_ in K],[b for _,b in K])
    def yatak(s,x,K,yanki=.1):  # stereo yatak
        e=s.zarf(K)[:,None]*x; s.a+=e; s.w+=e*yanki
    def bitir(s,ir_s=1.6,hedef=.17):
        hedef=.105 if ANLAT else hedef
        t=T(ir_s); ir=np.stack([f(nz(ir_s),120,5200)*np.exp(-t*4.2/ir_s*1.4) for _ in 'LR'],1); ir/=np.sqrt((ir**2).sum(0))
        w=np.stack([fftconvolve(s.w[:,c],ir[:,c])[:s.n] for c in (0,1)],1); x=s.a+w; x=np.stack([f(x[:,c],28) for c in (0,1)],1)
        rms=np.sqrt(np.maximum(0,fftconvolve((x**2).mean(1),np.ones(SR//2)/(SR//2),'same'))); x*=hedef/np.percentile(rms,92)
        if ANLAT:
            duk=np.ones(s.n); ses=np.zeros(s.n)
            AN=CFG.get('anlat_tr' if os.path.basename(ANLAT.rstrip('/'))=='tr' else 'anlat',CFG['anlat'])
            for i,b in enumerate(AN):
                if b is None: continue
                y=wavfile.read(f'{ANLAT}/{ad}_{i}.wav')[1].astype(float); y=sigdir(y,min([a for a in AN[i+1:]+CFG.get('boguk_bas',[]) if a and a>b]+[SURE-.1])-b-.04,i); y=f(y,85); y*=.16/np.sqrt((y[abs(y)>.02]**2).mean()); j=int(b*SR); y=y[:s.n-j]; ses[j:j+len(y)]+=y; duk[max(0,j-4800):j+len(y)+4800]=.42
            w=np.hanning(9600); duk=fftconvolve(np.pad(duk,4800,mode='edge'),w/w.sum(),'same')[4800:-4800]; x=x*duk[:,None]+ses[:,None]
        x=np.tanh(x*1.15)/1.05
        fo=np.minimum(1,np.minimum(s.r/.03,(s.n/SR-s.r)/.5))[:,None]; x*=fo; wavfile.write(out,SR,(np.clip(x,-.97,.97)*32767).astype('<i2')); print('ses',round(s.n/SR,1),'sn tepe',round(abs(x).max(),2))
st=lambda n,lo,hi: np.stack([f(G.standard_normal(n),lo,hi) for _ in 'LR'],1)
nrm=lambda x: x/(np.sqrt((x**2).mean())+1e-9)
def tahta(hz=420,d=.16,sert=1): t=T(d); return (np.sin(2*np.pi*hz*t)*np.exp(-t*42)+.5*np.sin(2*np.pi*hz*2.71*t)*np.exp(-t*70)+.25*sert*f(nz(d),900,6000)*np.exp(-t*160))
def metal(hz=900,d=1.2,s=5): t=T(d); return sum(a*np.sin(2*np.pi*hz*k*t+k)*np.exp(-t*s*(1+.4*i)) for i,(k,a) in enumerate([(1,1),(2.76,.6),(5.4,.35),(8.93,.2)]))+.2*f(nz(d),2500,None)*np.exp(-t*90)
def gum(hz=48,d=1.4): t=T(d); return np.sin(2*np.pi*(hz*t+22*(1-np.exp(-t*9))/9))*np.exp(-t*4)+.35*f(nz(d),None,260)*np.exp(-t*6)*3
def damla(hz=1100): t=T(.12); return np.sin(2*np.pi*(hz*t+hz*2.2*t*t))*np.exp(-t*45)
def mantar(hz=260): t=T(.2); return np.sin(2*np.pi*(hz*t+900*t*t))*np.exp(-t*26)+.35*f(nz(.2),600,3000)*np.exp(-t*120)
def gicir(d=1.2,hz=190): t=T(d); fr=hz*(1+.25*np.sin(2*np.pi*1.3*t)+.12*np.sin(2*np.pi*3.1*t+1)); ph=np.cumsum(fr)/SR; p=(ph%1)<.12; return f(p*1.0-.12,250,3200)*np.sin(np.pi*t/d)**.6
def fosur(d,lo,hi): t=T(d); return nrm(f(nz(d),lo,hi))*np.sin(np.pi*t/d)**2

# --- gerçek/kayıttan öğrenilmiş sesler: iso/osl_sesler/<ad>_<n>.ogg (kaynaklar kaynak.json'da)
import subprocess, glob, shutil
_D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'osl_sesler'); _FF=os.environ.get('FFMPEG') or shutil.which('ffmpeg'); _C={}
def _oku(yol):
    if yol not in _C: _C[yol]=np.frombuffer(subprocess.run([_FF,'-v','error','-i',yol,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float)
    return _C[yol]
def _yol(ad): 
    L=sorted(glob.glob(f'{_D}/{ad}_*.ogg'))
    if not L: raise SystemExit('ses yok: '+ad)
    return L
def V(ad,i=0,hiz=1.,uz=None,lp=None):
    """tek vuruş: i'inci kayıt; hiz<1 daha kalın ve uzun; başı ilk sese hizalı, tepe 1"""
    L=_yol(ad); x=_oku(L[i%len(L)]).mean(1); e=np.abs(x)>.06*np.abs(x).max(); a=max(0,int(np.argmax(e))-240); x=x[a:]
    if hiz!=1: x=np.interp(np.arange(0,len(x)-1,hiz),np.arange(len(x)),x)
    if uz: x=x[:int(uz*SR)].copy()
    if lp: x=f(x,None,lp)
    x=x.copy(); g=min(len(x)//3,int(.06*SR)); x[-g:]*=np.linspace(1,0,g); return x/np.abs(x).max()
def Y(ad,n,i=0,hiz=1.):
    """yatak: dikişsiz uzatılmış stereo, rms 1"""
    L=_yol(ad); x=_oku(L[i%len(L)]); 
    if hiz!=1: q=np.arange(0,len(x)-1,hiz); x=np.stack([np.interp(q,np.arange(len(x)),x[:,c]) for c in (0,1)],1)
    k=min(SR,len(x)//4); w=np.sqrt(np.linspace(0,1,k))[:,None]; o=np.zeros((n+len(x),2)); j=0
    while j<n: y=x.copy(); y[:k]*=w if j else 1; y[-k:]*=w[::-1]; o[j:j+len(x)]+=y; j+=len(x)-k
    return nrm(o[:n])

def gol():
    m=Miks(); n=m.n; t=m.t; r=np.random.default_rng(3)
    m.yatak(Y('gol_dalga',n),[(0,.05),(2,.04),(4.6,0),(15.5,0),(17,.03),(19,0),(41,0),(44,.04),(50,.07)],.1)
    m.yatak(Y('motor',n,hiz=.8),[(0,.05),(2,.07),(3.4,.13),(8.6,.15),(9.1,.18),(9.45,0),(51,0)],.2)
    hz=np.interp(t,[0,8.6,9.05,9.5],[11.5,12.5,16,2]); ph=np.cumsum(hz)/SR; mot=nrm(f(np.maximum(0,np.sin(2*np.pi*ph))**6,45,300)); m.yatak(np.stack([mot]*2,1),[(0,.02),(3.2,.05),(9.05,.07),(9.4,0),(51,0)],.2)
    m.yatak(Y('tunel',n),[(0,0),(6,0),(9.4,.05),(15,.05),(18.5,0),(37.8,0),(38.6,.04),(40.6,.03),(41.5,0),(51,0)],.3)
    m.koy(9.0,V('patlama_tahta',0,.55),.6); m.koy(9.0,gum(58,.9),.5); [m.koy(9.7+i*.33,V('mantar',i,.45),.25,yanki=.7) for i in range(3)]
    for i,x in enumerate([10.25,10.6,10.85,11.05,11.2,11.32,11.42]): m.koy(x,V('damla',i,.8+.12*(i%3)),.3,(-.3,.3)[i%2],.9)
    for i in range(3): m.koy(12.4+i*.8,V('tas_kon',i,.7),.4,.1,.8)
    m.yatak(Y('su_fis',n),[(0,0),(10.4,0),(11.6,.04),(14,.07),(17,.05),(21,0),(51,0)],.3)
    m.yatak(Y('sel',n,hiz=.85),[(0,0),(13,0),(17,.06),(22,.09),(30,.09),(36,.07),(38.2,.003),(40.5,.003),(41.3,.06),(43,.025),(45,.015),(47.5,.008),(50,.005)],.15)
    m.yatak(Y('selale',n,hiz=.75),[(0,0),(15,0),(20,.07),(28,.11),(34,.14),(37,.09),(38,0),(51,0)],.15)
    s3=st(n,25,85)/.055; m.yatak(s3,[(0,0),(14,0),(20,.05),(33,.09),(37.2,.05),(38,0),(51,0)],0)
    [m.koy(12.8+i*.85,V('metal_bukul',i,.5+.06*(i%3)),.4,-.2,.4) for i in range(5)]
    m.koy(15.3,V('metal_yikil',0,.45),.7,-.2,.5); m.koy(15.9,V('metal_yikil',1,.6),.5,.1,.5); m.koy(17.1,V('su_carp',0,.45),1,-.2,.4); m.koy(17.2,gum(36,2.2),.7); m.koy(18.3,V('metal_yikil',2,.4),.5,-.1,.6)
    for i in range(3): m.koy(13+i*.9,V('kosma',i,1.5),.3,.5*(i-1),.3)
    for i in range(3): m.koy(15.2+i*1.5,V('kosma',i,1.35),.22,.4*(1-i),.5)
    for i in range(7):
        a=20+i*2.35; [m.koy(m.z(a)+q*.09,V('saat_tik',q,1.5,.09),.10,.5,.2,v=1) for q in range(int((m.z(a+1.3)-m.z(a))/.09))]
        m.koy(a+1.35,V('zil',0,2**([0,2,4,5,7,9,12][i]/12)*.9),.62,.5,.4); m.koy(a+1.36,V('kapi_kapan',i),.28,.5,.3); m.koy(a+1.5,V('kosma',i,1.6,.6),.18,.5,.2)
    for i in range(11): b=22.5+i*1.35; m.koy(b,V('su_carp',i,.55+.07*(i%4)),.5,-.2+.1*(i%3),.3); m.koy(b-.5,V('fici_gicir',i,.6+.08*(i%3)),.18,-.2,.4)
    for i,x in enumerate((38.1,38.9,39.8)): m.koy(x,V('damla',i,.75),.34,(-.2,.2,0)[i],1.3)
    for i in range(9): b=43.2+i*.42; m.koy(b,V('mantar',0,.72*2**([0,2,4,7,9,12,14,16,19][i]/12)),1.25,[-.6,.2,-.3,0,-.7,.3,-.5,-.1,.1][i],.35); m.koy(b+.1,V('calkanti',i,1.1),.16,[-.6,.2,-.3,0,-.7,.3,-.5,-.1,.1][i])
    m.bitir()
def turk():
    m=Miks(); n=m.n; r=np.random.default_rng(4)
    m.yatak(Y('salon',n),[(0,.05),(4,.035),(8,.02),(18,.012),(21,.003),(23.3,.002),(24.4,.045),(28,.02),(38,.02),(44,.045),(48,.05)],.3)
    m.yatak(Y('saat_dis',n),[(0,.012),(5.5,.012),(6.6,.075),(10.4,.075),(11.4,.022),(18,.022),(23,.035),(24,.02),(39,.018),(48,.018)],.2)
    for i,(a,h) in enumerate([(5.6,.95),(7.2,1.1),(10.6,1.15),(14.4,.85),(28.7,1),(30.7,1.15),(34,.9),(36,.95)]): m.koy(a,V('kapi_gicir',i,h,1.0),.42,-.2,.4)
    for i,a in enumerate((11.2,14.2,29.4,32.4,36.9)): m.koy(a-.05,V('kapi_kapan',i),.6,0,.35)
    m.koy(11.5,V('cekmece',0),.55,.1,.3); m.koy(13.6,V('cekmece',1,1.2),.4,.1,.3); [m.koy(12.0+i*.09,V('tas_kon',i,.9+r.random()*.3),.2,r.random()-.5,.3) for i in range(7)]
    tr=V('trampet',1); L=Z(23.15)-(Z(20.2)-1.2); tp=int(np.argmax(np.convolve(np.abs(tr),np.ones(9600),'same'))); q=tr[max(0,tp-int(L*SR)):tp].copy(); q/=np.sqrt(np.convolve(q**2,np.ones(9600)/9600,'same'))+.02; q=np.clip(q,-4,4)/4*np.linspace(.3,1,len(q)); m.koy(Z(20.2)-1.2,q,1.0,0,.3,v=1)
    for i in range(3): m.koy(20.2+i,V('saat_tik',i,.8),.28,0,.6)
    m.koy(23.35,V('gong_vur',0,.8,lp=1800),.75,0,.5); m.koy(23.7,V('kapi_gicir',2,.6,1.8),.45,0,.6); m.koy(25.1,V('kapi_kapan',1,.7),.5,0,.5)
    for i,a in enumerate((29.4,32.4)): m.koy(a,V('cekmece',i,.75),.6,0,.3); m.koy(a+1.15,V('kapi_kapan',2,.75),.55,0,.4)
    m.koy(37,V('cekmece',1,.55),.35,0,.4); m.koy(38.4,V('kapi_kapan',0,.6),.8,0,.5)
    def kutucuk(hz): q=T(1.8); return f((np.sin(2*np.pi*hz*q)+.22*np.sin(2*np.pi*hz*3.01*q)*np.exp(-q*9))*np.minimum(1,q/.004)*np.exp(-q*3),None,4200)
    A=[0,3,7,12,10,7,8,7,5,3,2,-5]; hz=lambda k:392*2**((k-1)/12)
    for bas,adet,sr_,k in ((.3,11,.38,.16),(5.6,12,.46,.09),(14.4,10,.46,.09),(25.4,24,.42,.15),(39,18,.40,.24)):
        for i in range(adet): m.koy(Z(bas)+i*sr_,kutucuk(hz(A[i%12])),k,.35*math.sin(i),.8,v=1); (i%4==0) and m.koy(Z(bas)+i*sr_,kutucuk(hz(A[i%12]-24)),k*1.2,0,.7,v=1)
    [m.koy(a,V('tas_kon',i),.8,-.2,.4) for i,a in enumerate((41.9,43.45))]; m.bitir()
def bira():
    m=Miks(1); n=m.n; r=np.random.default_rng(6)   # ileri kurulur, sonra ters çevrilir
    m.yatak(Y('sokak',n),[(0,.03),(28,.035),(31.8,.03),(50,.03)],.2)
    m.koy(5.6,V('cember',0,.45),1.3,0,.6); m.koy(5.62,V('metal_yikil',1,.5),.5,0,.5); m.koy(5.6,gum(46,1.4),.6,0,.3); [m.koy(6.3+i*.24*(.86**i),V('cember',i,.6+i*.03),.35*.78**i,.1,.4) for i in range(8)]; m.koy(4.4,V('fici_gicir',0,.7),.4,0,.4)
    for i in range(3): m.koy(8.5+i*2.4,V('adim_tahta',i,1.0),.35,.4,.4)
    for i,a in enumerate((14,19,23,26,28,29.6,30.7)): m.koy(a,V('fici_gicir',i,.5+.06*i),.3+.03*i,-.1,.5)
    m.koy(31.9,V('gong_vur',0,.6),1.1,0,.4); [m.koy(31.9+i*.09,V('patlama_tahta',i,.6+r.random()*.5),.7,r.random()*1.4-.7,.4) for i in range(12)]; [m.koy(32+i*.15,V('cember',i,.5+r.random()*.4),.28,r.random()*1.6-.8,.5) for i in range(7)]
    [m.koy(32.4+i*.7,V('tugla',0,.7+.1*i),.6,.5*(-1)**i,.3) for i in range(5)]
    m.yatak(Y('sel',n,hiz=.8),[(0,0),(31.8,0),(32.2,.14),(36,.13),(41,.09),(46,.05),(50,.03)],.2); m.yatak(Y('selale',n,hiz=.7),[(0,0),(31.8,0),(32.1,.18),(35,.13),(40,.06),(46,.02),(50,.01)],.2)
    for a in (39.4,41.6): m.koy(a,V('tugla',0,.6),.9,-.3,.4); [m.koy(a+r.random()*1.1,V('patlama_tahta',i,.55+r.random()*.5),.45,r.random()*1.4-.7,.3) for i in range(8)]
    m.a=m.a[::-1].copy(); m.w=m.w[::-1].copy(); m.z=Z
    for i,q in enumerate(np.concatenate([np.arange(.4,Z(18),.5),np.arange(Z(18.5),Z(38),.25)])): m.koy(q,V('saat_tik',i,1.1+.12*(i%2),.12),.16 if q<Z(18) else .22,0,.3,v=1)
    m.koy(44.42,V('cember',1,.42),1.2,0,.6); m.koy(44.42,V('kapi_kapan',0,.5),.7,0,.3); m.bitir()
def lig():
    import base64
    m=Miks(); n=m.n; b=CFG['bolum']; O=CFG['bas']; z=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sahneler',f'osl_lig{b}_iz.json'))); D=np.frombuffer(base64.b64decode(z['veri']),'<i2').reshape(-1,z['cisim'],7)[:,:,:3]/1500; h=np.diff(D,axis=0)*30; iv=np.linalg.norm(np.diff(h,axis=0),axis=2); r=np.random.default_rng(b)
    # her cismin ani hız değişimi = gerçek çarpma sesi, tam o karede
    L=[]
    for i in range(z['cisim']):
        if (b==2 and 24<=i<28) or (b==1 and i==24): continue
        son=-9
        for k in np.nonzero(iv[:,i]>(1.6 if i<24 else 2.2))[0]:
            if k-son>4: L.append((iv[k,i],k/30+O,i)); son=k
    L=sorted(L,reverse=True)[:260]
    for g,t,i in L: x=float(np.clip(D[int((t-O)*30),i,2 if b==1 else 0]/7,-.8,.8)); m.koy(t,V('tas_kon',i,(1.3 if i<24 else .75)+.3*r.random(),.25),.12+.05*min(6,g),x,.25)
    TK=[tuple(q) for q in z['adam']]
    for tk,d in TK:
        if d is not None: m.koy(d+O,V('mantar',tk,.8+.05*tk),.35,0,.3)
    for tk in range(8):
        d=[q for k,q in TK if k==tk]
        if None not in d: m.koy(max(d)+O,V('zil',0,.62),.32,0,.5)
    if b==1:
        g=np.zeros(n); tt=m.r-O
        for a,k in z['sarsinti']: u=np.clip((tt-a)/1.5,0,1); g+=np.sin(np.pi*u)**2*k/.1
        y=st(n,28,140); m.a+=nrm(y)*g[:,None]*.16; m.w+=nrm(y)*g[:,None]*.03; y=Y('fici_gicir',n,0,.8); m.a+=y*g[:,None]*.05
        for j,(a,k) in enumerate(z['sarsinti']): a+O<CFG['tablo'] and m.koy(a+O+.2,V('metal_bukul',j,1.2,.6),.1+k*1.4,.4*(-1)**j,.3)
    if b==2:
        p=D[:,27]; v=np.interp(m.r-O,np.arange(len(h))/30,np.linalg.norm(h[:,27],axis=1)); w=nrm(st(n,120,700)); e=(np.clip(v,0,14)/14)**2; e[m.r>CFG['tablo']]=0; m.a+=w*e[:,None]*.09
        for j in range(14): t=O+1.2+j*2.7; t<CFG['tablo'] and m.koy(t,V('cember',j,.5,.7),.3,.4*(-1)**j,.4)
        
        for j in range(12):
            k=[i for i in range(24) if any(iv[int(max(0,(1.2+j*2.7+.9)*30)):int((1.2+j*2.7+1.9)*30),i]>5)]
            if k: m.koy(O+1.2+j*2.7+1.35,gum(58,.6),.6); m.koy(O+1.2+j*2.7+1.35,V('patlama_tahta',j,.9,.5),.5,0,.3)
    if b==3:
        m.yatak(Y('gol_dalga',n,0,.8),[(0,.03),(40,.03)],.2)
        for j in range(int((CFG['tablo']-O)/.75)): m.koy(O+1+j*.75,V('fici_gicir',j,.6+.2*r.random(),.6),.05+.006*j,.6*math.sin(j),.3)
        for a,k,*_ in z['kop']:
            if a+O<CFG['tablo']: m.koy(a+O,V('patlama_tahta',k,1.1,.35),.5,(k-13)/16,.3); m.koy(a+O+.95,V('su_carp',k,.8,.9),.28,(k-13)/16,.4)
    # tempo: takım sayısı azaldıkça sıklaşan tahta vuruş
    e=[max(q for k,q in TK if k==tk) if None not in [q for k,q in TK if k==tk] else 99 for tk in range(8)]; t=.2; j=0
    while t<CFG['tablo']-.3:
        k=sum(q>t-O for q in e); m.koy(t,V('tas_kon',0,.5 if j%4 else .38,.2,700),.16 if j%4 else .26,0,.1); (j%2) and m.koy(t,V('saat_tik',j,1.6,.06),.08,.3,.1); t+=.42-.018*(8-k); j+=1
    T0=CFG['tablo']
    for i in range(8): m.koy(T0+.4+i*.16,V('mantar',0,.72*2**([0,2,4,5,7,9,11,12][i]/12)),.5,-.4+i*.1,.3)
    m.koy(T0+1.75,V('zil',0,1.1),.4,0,.5); m.koy(CFG['sure']-1.2,V('gong_vur',0,1.1,1.0),.3,0,.3); m.bitir()
def mk_gozluk():
    m=Miks(); n=m.n; r=np.random.default_rng(11); m.yatak(Y('salon',n),[(0,.008),(38,.008)],.2)
    m.yatak(Y('motor',n,hiz=1.5),[(0,.035),(3.6,.04),(7.2,.035),(8.3,.01),(9.2,.03),(12.6,.03),(13.6,.008),(14,.045),(18.7,.04),(19.2,.012),(19.7,.035),(24.5,.03),(25.5,0),(38,0)],.1)
    for i in range(5): m.koy(.5+i*1.35,np.sin(2*np.pi*1350*T(.16))*np.hanning(int(.16*SR)),.05,.5,.3)
    def yuvar(a,b,k): x=Y('cember',int((b-a)*SR),1,1.4)*np.sin(np.pi*np.linspace(0,1,int((b-a)*SR)))[:,None]**.6; m.koy(a,x.mean(1),k,.2,.1); [m.koy(q,V('tas_kon',j,1.5+.3*r.random(),.12),.1,.2,.1) for j,q in enumerate(np.arange(a,b,.17))]
    yuvar(.4,10.3,.035); m.koy(7.4,metal(1500,.7,9),.2,.2,.4); m.koy(8.35,V('tas_kon',0,1.3),.45,.2,.3); m.koy(8.4,metal(2100,.9,8),.22,.2,.5)
    m.koy(13.25,V('tas_kon',1,1.4),.35,.2,.3); m.koy(13.3,metal(2600,.5,12),.14,.2,.3); m.koy(13.95,metal(1800,.5,12),.12,.2,.3); m.koy(17.6,V('fici_gicir',1,1.7,.7),.1,0,.3); m.koy(18.9,metal(1900,1,7),.28,0,.5); m.koy(18.92,V('tas_kon',2,1.1),.4,0,.3)
    m.koy(20.75,metal(2400,.4,14),.16,0,.3)
    for i in range(5):
        for j in range(5): m.koy(21.08+i+j*.1,V('fici_gicir',i+j,2.1,.09),.13,-.05,.15)
        for j in range(9): m.koy(21.66+i+j*.038,V('saat_tik',j,1.9,.05),.32,.05,.12)
    m.koy(26.05,metal(1250,.9,8),.2,0,.4)
    for a in (27.6,29.45): m.koy(a,V('kapi_gicir',int(a)%3,1.9,1.1),.16,.1,.3)
    m.koy(30.72,V('tas_kon',0,1.2),.4,0,.3); [m.koy(31+q*.24,V('adim_tahta',q%3,1.8,.16),.13,(-.3,.2,.5)[q%3],.2) for q in range(8)]
    yuvar(31.6,33.5,.05); m.koy(33.5,metal(2300,.5,12),.12,.2,.3); m.koy(36.88,V('tas_kon',1,.95),.75,.1,.3); m.koy(36.9,metal(1700,.8,9),.3,.1,.4); yuvar(36.95,37.95,.05)
    m.bitir(hedef=.13)
def mk_sapka():
    m=Miks(); n=m.n; m.yatak(Y('salon',n),[(0,.02),(3.5,.015),(33.6,.015)],.3); m.yatak(Y('saat_dis',n),[(0,0),(11.6,0),(12,.03),(15,.02),(19.5,.02),(20.5,.06),(25.3,.06),(25.6,0),(33.6,0)],.2)
    def tur(k0,s0,s1,g=1,adim=14):   # kalkış tıkırtısı, dönüş rüzgârı, iniş
        [m.koy(k0+(s0-k0)*j/adim,V('saat_tik',j,1.4+.03*j,.08),.22*g,0,.3) for j in range(adim)]; x=fosur(max(.25,s1-s0),300,2600); m.koy(s0,x,.05*g,0,.3); m.koy(s1,V('kapi_kapan',1,1.6,.4),.35*g,0,.3); m.koy(s1,gum(95,.4),.25*g)
    m.koy(.4,V('kapi_gicir',1,1.5,.5),.12,0,.3); tur(1.4,1.95,2.95); tur(20.5,23.2,25.7,1,30); tur(27.75,28.15,28.93); tur(31.85,32.3,33.15)
    m.koy(3.6,V('cekmece',1,1.4,.6),.25,0,.3); m.koy(7.5,V('mantar',0,.7),.45,0,.4)
    for i,a in enumerate((8.95,11.45,11.95,12.75,13.15,13.55,14.05)): m.koy(a,V('tas_kon',i,1.2+.08*i,.3),.4,.1*(i%3-1),.3); m.koy(a,metal(900+170*i,.8,9),.17,0,.4)
    [m.koy(14.0+j*.075,V('saat_tik',j,1.1,.07),.34,0,.2) for j in range(15)]; m.koy(16.35,V('cember',1,1.5,.5),.25,0,.3); m.koy(16.42,metal(1500,.8,8),.28,0,.4); m.koy(16.6,V('tas_kon',1,1.4),.4,0,.3); m.koy(22.0,metal(1100,.6,9),.14,0,.4)
    m.koy(29.7,fosur(.5,300,2200),.04); m.koy(30.22,V('patlama_tahta',1,1.3,.4),.45,0,.3); m.koy(33.2,V('zil',0,1.1),.22,0,.4); m.bitir()
SAHNE={'mk_gozluk':mk_gozluk,'mk_sapka':mk_sapka,'osl_lig1':lig,'osl_lig2':lig,'osl_lig3':lig,'osl_gol':gol,'osl_turk':turk,'osl_bira':bira}
if __name__=='__main__': SAHNE[ad]()
