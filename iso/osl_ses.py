"""One Screw Left sesleri (tamamı sentez). python iso/osl_ses.py osl_gol|osl_turk|osl_bira <çıktı.wav>"""
import sys, math, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
SR=48000; ad,out=sys.argv[1],sys.argv[2]; G=np.random.default_rng(7)
def f(x,lo=None,hi=None,o=2):
    if lo and hi: s=butter(o,[lo,hi],'bandpass',fs=SR,output='sos')
    elif lo: s=butter(o,lo,'highpass',fs=SR,output='sos')
    else: s=butter(o,hi,'lowpass',fs=SR,output='sos')
    return sosfilt(s,x)
nz=lambda d: G.standard_normal(int(d*SR)); T=lambda d: np.arange(int(d*SR))/SR
class Miks:
    def __init__(s,sure): s.n=int(sure*SR); s.a=np.zeros((s.n,2)); s.w=np.zeros((s.n,2)); s.t=np.arange(s.n)/SR
    def koy(s,t,x,k=1,pan=0,yanki=.15):
        i=int(t*SR); 
        if i<0: x=x[-i:]; i=0
        m=min(len(x),s.n-i)
        if m<=0: return
        a=(pan+1)*math.pi/4; y=np.stack([x[:m]*math.cos(a),x[:m]*math.sin(a)],1)*k; s.a[i:i+m]+=y; s.w[i:i+m]+=y*yanki
    def zarf(s,K): return np.interp(s.t,[a for a,_ in K],[b for _,b in K])
    def yatak(s,x,K,yanki=.1):  # stereo yatak
        e=s.zarf(K)[:,None]*x; s.a+=e; s.w+=e*yanki
    def bitir(s,ir_s=1.6,hedef=.17):
        t=T(ir_s); ir=np.stack([f(nz(ir_s),120,5200)*np.exp(-t*4.2/ir_s*1.4) for _ in 'LR'],1); ir/=np.sqrt((ir**2).sum(0))
        w=np.stack([fftconvolve(s.w[:,c],ir[:,c])[:s.n] for c in (0,1)],1); x=s.a+w; x=np.stack([f(x[:,c],28) for c in (0,1)],1)
        rms=np.sqrt(np.convolve((x**2).mean(1),np.ones(SR//2)/(SR//2),'same')); x*=hedef/np.percentile(rms,92); x=np.tanh(x*1.15)/1.05
        fo=np.minimum(1,np.minimum(s.t/.03,(s.n/SR-s.t)/.5))[:,None]; x*=fo; wavfile.write(out,SR,(np.clip(x,-.97,.97)*32767).astype('<i2')); print('ses',round(s.n/SR,1),'sn tepe',round(abs(x).max(),2))
st=lambda n,lo,hi: np.stack([f(G.standard_normal(n),lo,hi) for _ in 'LR'],1)
nrm=lambda x: x/(np.sqrt((x**2).mean())+1e-9)
def tahta(hz=420,d=.16,sert=1): t=T(d); return (np.sin(2*np.pi*hz*t)*np.exp(-t*42)+.5*np.sin(2*np.pi*hz*2.71*t)*np.exp(-t*70)+.25*sert*f(nz(d),900,6000)*np.exp(-t*160))
def metal(hz=900,d=1.2,s=5): t=T(d); return sum(a*np.sin(2*np.pi*hz*k*t+k)*np.exp(-t*s*(1+.4*i)) for i,(k,a) in enumerate([(1,1),(2.76,.6),(5.4,.35),(8.93,.2)]))+.2*f(nz(d),2500,None)*np.exp(-t*90)
def gum(hz=48,d=1.4): t=T(d); return np.sin(2*np.pi*(hz*t+22*(1-np.exp(-t*9))/9))*np.exp(-t*4)+.35*f(nz(d),None,260)*np.exp(-t*6)*3
def damla(hz=1100): t=T(.12); return np.sin(2*np.pi*(hz*t+hz*2.2*t*t))*np.exp(-t*45)
def mantar(hz=260): t=T(.2); return np.sin(2*np.pi*(hz*t+900*t*t))*np.exp(-t*26)+.35*f(nz(.2),600,3000)*np.exp(-t*120)
def gicir(d=1.2,hz=190): t=T(d); fr=hz*(1+.25*np.sin(2*np.pi*1.3*t)+.12*np.sin(2*np.pi*3.1*t+1)); ph=np.cumsum(fr)/SR; p=(ph%1)<.12; return f(p*1.0-.12,250,3200)*np.sin(np.pi*t/d)**.6
def fosur(d,lo,hi): t=T(d); return nrm(f(nz(d),lo,hi))*np.sin(np.pi*t/d)**2

def gol():
    m=Miks(50.2); n=m.n; t=m.t
    # sondaj motoru: gövde vurusu + metal sürtünme; matkap sıkışınca boğulup durur
    hz=np.interp(t,[0,8.6,9.05,9.5],[11.5,12.5,16,2]); ph=np.cumsum(hz)/SR; mot=f(np.maximum(0,np.sin(2*np.pi*ph))**6,45,420)*3+.25*f(G.standard_normal(n),700,2600)*(np.sin(2*np.pi*ph*2)*.5+.5)
    m.yatak(np.stack([nrm(mot)]*2,1),[(0,.05),(2,.06),(3.2,.13),(8.6,.15),(9.05,.17),(9.4,0),(51,0)],.25)
    m.yatak(st(n,90,500)/.12,[(0,.004),(3,.005),(5,.001),(16,.004),(38,.012),(50,.01)])   # açık hava / rüzgâr
    # aşağıda: maden sessizliği, uzak uğultu ve ıslık
    u=np.sin(2*np.pi*58*t)+.5*np.sin(2*np.pi*87.3*t); m.yatak(np.stack([u,u],1),[(0,0),(6,0),(9.4,.022),(15,.02),(18,0),(51,0)],.4)
    isl=sum(np.interp(t,[6.4+i*.36,6.42+i*.36,6.66+i*.36,6.7+i*.36],[0,1,1,0])*np.sin(2*np.pi*q*t+.6*np.sin(2*np.pi*5.5*t)) for i,q in enumerate([784,880,988,784,659,784])); m.yatak(np.stack([isl,isl*.6],1),[(0,.02),(51,.02)],1.2)
    m.koy(9.0,gum(62,.9),.5); m.koy(9.02,metal(410,1.6,3),.16,yanki=.6); [m.koy(9.7+i*.33,mantar(150-i*14),.28,yanki=.5) for i in range(3)]  # "pop" sesleri (tanık anlatımı)
    for i,x in enumerate([10.25,10.6,10.85,11.05,11.2,11.32,11.42]): m.koy(x,damla(900+130*(i%3)),.22,(-.3,.3)[i%2],.9)
    for i in range(3): m.koy(12.4+i*.8,tahta(180,.12),.35,.1,.6); m.koy(12.76+i*.8,tahta(240,.1),.25,.1,.6)   # ışık şalteri
    # su
    s1=st(n,500,5200)/.55; s2=st(n,60,520)/.13; s3=st(n,25,90)/.055; dal=1+.25*np.sin(2*np.pi*.7*t)[:,None]
    m.yatak(s1,[(0,0),(10.2,0),(11.5,.012),(14,.03),(17,.045),(25,.075),(35,.08),(37.6,.05),(38.4,.004),(40.5,.004),(41.2,.05),(45,.045),(47.5,.012),(50,.006)],.2)
    m.yatak(s2*dal,[(0,0),(11.5,0),(16,.05),(22,.10),(34,.14),(37.4,.09),(38.3,.003),(40.5,.004),(41.3,.07),(45,.05),(47.5,.012),(50,.005)],.2)
    m.yatak(s3*dal,[(0,0),(14,0),(20,.07),(33,.12),(37.2,.07),(38,0),(51,0)],0)
    [m.koy(12.8+i*.75,gicir(.9,150-i*12),.3,-.2,.4) for i in range(5)]; m.koy(15.3,gum(40,2),.8); m.koy(17.2,gum(34,2.4),.9); m.koy(16.2,metal(170,2.4,2),.2,yanki=.5)
    r=np.random.default_rng(3); [m.koy(12.9+r.random()*6.4,tahta(500+r.random()*500,.06),.1,r.random()*1.2-.6,.4) for _ in range(110)]  # koşan tahta figürler
    for i in range(7):
        a=20+i*2.35; d=1.35
        for q in np.arange(a,a+d,.075): m.koy(q,metal(1500,.07,60),.06,.55,.2)
        m.koy(a+d,metal(1180+i*70,1.4,3.4),.24,.5,.5); m.koy(a+d+.03,tahta(210),.3,.5)
        for q in np.arange(a+d+.15,a+d+.95,.05): m.koy(q,metal(1900,.05,80),.025,.55,.2)
    for i in range(11): b=22.5+i*1.35; m.koy(b-.35,fosur(.7,150,900),.09,-.2); m.koy(b+.1,gum(52+i%3*7,1.1),.42,-.2,.3); m.koy(b-.5,gicir(.6,120+i%4*22),.16,-.2,.3)
    m.koy(38.0,damla(700),.2,0,1.2); m.koy(38.9,damla(820),.16,.2,1.2); m.koy(39.9,damla(640),.14,-.2,1.2)
    for i in range(9): b=43.2+i*.42; m.koy(b,mantar(210*2**([0,2,4,7,9,12,14,16,19][i]/12)),.62,[-.6,.2,-.3,0,-.7,.3,-.5,-.1,.1][i],.35); m.koy(b+.55,fosur(.3,700,4000),.05)
    [m.koy(47.4+i*.3,tahta(660,.14),.22,.5,.5) for i in range(3)]
    m.bitir()
def turk():
    m=Miks(48); n=m.n; t=m.t; r=np.random.default_rng(4)
    m.yatak(st(n,180,900)/.17,[(0,.012),(5,.010),(18,.004),(23,.001),(24,.006),(36,.003),(40,.006),(48,.006)],.5)   # salon
    for i in range(46): m.koy(r.random()*5+(36 if i%4==0 else 0),f(nz(.25),300,1400)*np.hanning(int(.25*SR)),.05,r.random()*1.6-.8,.8)  # fısıltı
    # saat düzeneği: kapı 1 açıkken yakın, sonra uzak
    tk=np.arange(.3,47,.25)
    for i,q in enumerate(tk):
        k=np.interp(q,[0,5.5,6.5,10.6,11.5,18,23,24,36,37,44],[.10,.10,.5,.5,.16,.16,.3,.12,.12,.08,.08]); m.koy(q,tahta(1500 if i%2 else 1180,.05),k*.5,-.25,.25)
    vz=np.where((t*7)%1<.16,1,0)*f(G.standard_normal(n),1500,5200); m.yatak(np.stack([nrm(vz)]*2,1),[(0,0),(6,0),(7,.02),(10.4,.02),(11.4,0),(48,0)],.3)
    for a,d,h in [(5.6,1.1,150),(7.2,.7,190),(10.6,.6,175),(14.4,1.1,135),(28.7,.7,150),(30.7,.5,190),(32,.4,180),(34,.7,140),(36,.9,150)]: m.koy(a,gicir(d,h),.3,-.2,.4)
    for a in (6.7,11.2,14.2,15.5,29.4,32.4,34.7,36.9): m.koy(a,tahta(120,.2),.6,0,.4); m.koy(a+.02,gum(75,.4),.25)
    m.koy(11.5,fosur(.9,250,1600),.10,.1,.3); [m.koy(12.1+i*.05+r.random()*.05,tahta(800+r.random()*600,.06),.16,r.random()-.5,.3) for i in range(9)]; m.koy(13.6,fosur(.6,250,1600),.09,.1,.3)
    # geri sayım: trampet yükselir, tam sessizlik, sonra kapak kalkar
    for i,q in enumerate(np.cumsum(np.interp(np.arange(110),[0,110],[.055,.04]))+18.1):
        if q<23.0: m.koy(q,f(nz(.05),250,5000)*np.exp(-T(.05)*70),np.interp(q,[18,23],[.05,.34]),0,.3)
    for i in range(5): m.koy(18.2+i,tahta(2200,.1),.5,0,.6)
    m.koy(23.35,gum(46,1.8),1,0,.6); m.koy(23.4,metal(620,2.4,1.8),.16,0,1); m.koy(23.7,gicir(1.5,95),.35,0,.6); m.koy(25.0,tahta(140,.2),.5,0,.5)
    # koltuk kayışı: raydaki sürtme + dip vuruşu
    for a in (29.4,32.4): m.koy(a,fosur(1.2,350,2600),.13,0,.3); m.koy(a+1.15,tahta(170,.18),.7,0,.4); [m.koy(a+.1+j*.09,tahta(620,.04),.12,0,.2) for j in range(11)]
    m.koy(36.8,fosur(1.7,120,700),.12,0,.5); m.koy(38.4,gum(60,.8),.7,0,.5); m.koy(38.45,tahta(150,.2),.6,0,.5)
    # müzik: müzik kutusu, minör; açılışta kesik, finalde tam
    def kutucuk(hz): q=T(1.8); return (np.sin(2*np.pi*hz*q)+.35*np.sin(2*np.pi*hz*3.01*q)*np.exp(-q*7)+.12*np.sin(2*np.pi*hz*6.2*q)*np.exp(-q*16))*np.exp(-q*3.2)
    A=[0,3,7,12,10,7,8,7,5,3,2,-5]; hz=lambda k:440*2**((k-1)/12)
    for bas,adet,ad,k in ((.4,12,.38,.12),(5.6,14,.5,.05),(12,10,.5,.05),(25.4,24,.42,.10),(39.4,18,.42,.13)):
        for i in range(adet): m.koy(bas+i*ad,kutucuk(hz(A[i%12]+(12 if i>=12 and i%12==3 else 0))),k,.35*math.sin(i),.7); (i%4==0) and m.koy(bas+i*ad,kutucuk(hz(A[i%12]-24)),k*1.2,0,.6)
    [m.koy(a,tahta(900,.12),.6,-.2,.5) for a in (41.9,43.45)]; [m.koy(a,metal(2600,.25,18),.12,.2,.4) for a in (41.95,43.5)]
    m.koy(46.9,kutucuk(hz(-12)),.2,0,1); m.koy(46.9,kutucuk(hz(0)),.14,0,1); m.bitir()
def bira():
    # ileri sarılır gibi üretilir, sonra bütünüyle ters çevrilir (görüntü gibi). u = 50 - t
    m=Miks(50); n=m.n; t=m.t; r=np.random.default_rng(6)
    m.yatak(st(n,60,380)/.1,[(0,.010),(28,.012),(31.8,.012),(50,.008)],.3)
    m.koy(5.6,metal(196,3.2,1.6),.9,0,.8); m.koy(5.62,gum(44,1.6),1,0,.5); m.koy(4.7,gicir(1,90),.4,0,.4); [m.koy(6.3+i*.24*(.86**i),metal(230+i*6,.6,6),.3*.8**i,.1,.5) for i in range(9)]
    for q in np.arange(9,24,.62): m.koy(q,tahta(150,.12),.28,.4,.4)
    [m.koy(a,gicir(1.2,h),.22,-.1,.5) for a,h in ((14,60),(19,54),(23,50),(26,70),(28,85),(29.6,100),(30.7,130))]
    m.koy(31.9,gum(36,3),1.7,0,.6); [m.koy(31.9+i*.05,tahta(200+r.random()*300,.2),.7,r.random()*1.4-.7,.5) for i in range(14)]; [m.koy(32+i*.11,metal(150+r.random()*300,1.6,3),.25,r.random()*1.6-.8,.6) for i in range(9)]
    for i in range(80): m.koy(32.5+abs(r.normal())*1.8,tahta(110+r.random()*180,.14),.4,r.random()*1.6-.8,.4)
    m.yatak(st(n,60,900)/.17,[(0,0),(31.8,0),(32.2,.22),(35,.2),(40,.14),(46,.05),(50,.02)],.3); m.yatak(st(n,900,6000)/.55,[(0,0),(31.8,0),(32.3,.10),(36,.08),(41,.05),(46,.018),(50,.008)],.2)
    for a in (39.4,41.6): m.koy(a,gum(40,2),1.1,0,.5); [m.koy(a+r.random()*1.1,tahta(140+r.random()*240,.16),.45,r.random()*1.4-.7,.4) for _ in range(26)]
    m.a=m.a[::-1].copy(); m.w=m.w[::-1].copy()
    # saat: ters çevrilmez; saatin geri dönüşü hızlanır, 4:30'da durur
    for q in np.concatenate([np.arange(.4,18,.5),np.arange(18.5,38,.25)]): m.koy(q,tahta(1700 if round(q*4)%2 else 1350,.05),.14 if q<18 else .2,0,.3)
    m.koy(44.42,metal(196,3,1.7),.55,0,.8); m.koy(44.42,tahta(90,.25),1,0,.4); m.koy(49.2,metal(2900,.5,9),.06,.3,.6)
    m.bitir()
SAHNE={'osl_gol':gol,'osl_turk':turk,'osl_bira':bira}
if __name__=='__main__': SAHNE[ad]()
