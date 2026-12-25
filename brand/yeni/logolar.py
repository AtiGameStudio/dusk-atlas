"""Yeni logolar (25 Ara 2026). python brand/yeni/logolar.py -> *_800.png + karsilastirma.png"""
import math, os, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.ndimage import gaussian_filter
D=os.path.dirname(os.path.abspath(__file__)); N=2400

def bez(p,n=160):
    t=np.linspace(0,1,n)[:,None]; p=np.array(p,float)
    return (1-t)**3*p[0]+3*(1-t)**2*t*p[1]+3*(1-t)*t*t*p[2]+t**3*p[3]
def line(a,b,n=120): return np.linspace(a,b,n)
def kalem(d,yol,renk,W=235,T=92,aci=-32,tohum=0):
    """Kamış kalem: eğik uç yol boyunca kayar; açı ve genişlik hafif oynar."""
    r=np.random.default_rng(tohum); f=r.uniform(0,6.28,4); n=len(yol)
    for i,(x,y) in enumerate(yol):
        u=i/n; a=math.radians(aci+3*math.sin(5*u+f[0])); w=W*(1+.035*math.sin(7*u+f[1])); h=T*(1+.06*math.sin(9*u+f[2]))
        c,s=math.cos(a),math.sin(a)
        d.polygon([(x+c*p*w/2-s*q*h/2,y+s*p*w/2+c*q*h/2) for p,q in((-1,-1),(1,-1),(1,1),(-1,1))],fill=renk)
def harf_n(x,y,g,h): return [line((x,y),(x+6,y+h)), np.vstack([bez([(x+10,y+h*.42),(x+g*.25,y-h*.10),(x+g,y-h*.12),(x+g,y+h*.40)]),line((x+g,y+h*.40),(x+g-8,y+h))])]
def harf_r(x,y,g,h): return [line((x,y),(x-4,y+h)), bez([(x+8,y+h*.42),(x+g*.3,y),(x+g*.6,y-h*.06),(x+g,y+h*.10)])]
def harf_u(x,y,g,h): return [np.vstack([line((x,y),(x,y+h*.45)),bez([(x,y+h*.45),(x,y+h*1.12),(x+g,y+h*1.12),(x+g,y+h*.45)]),line((x+g,y+h*.45),(x+g,y))])]
def halka(cx,cy,rx,ry):
    t=np.linspace(0,2*math.pi,420); return np.c_[cx+rx*np.cos(t),cy+ry*np.sin(t)]

def nur():
    """u = zincirle asılı cami kandili, içi ışık dolu. Alev YOK (nur ışık, nar ateş)."""
    im=Image.new('RGB',(N,N),'#8f1d1c'); d=ImageDraw.Draw(im); k='#ffe6c4'; y,h=1010,600; W,T,A=205,140,-20
    for x in (1035,1595): d.line((x,y,1315,-40),fill=k,width=34)
    d.polygon([(1035,y+150)]+[tuple(q) for q in bez([(1035,y+270),(1035,y+672),(1595,y+672),(1595,y+270)])]+[(1595,y+150)],fill='#ffc933')
    for i,p in enumerate(harf_n(390,y,360,h)): kalem(d,p,k,W,T,A,i)
    for i,p in enumerate(harf_u(1035,y,560,h)): kalem(d,p,k,W,T,A,5+i)
    for i,p in enumerate(harf_r(1880,y,215,h)): kalem(d,p,k,W,T,A,9+i)
    return im
def noor():
    """noor'un iki o'su: biri yanıyor, öbürü sönmek üzere."""
    im=Image.new('RGB',(N,N),'#0d4a3f'); d=ImageDraw.Draw(im); k='#f7b58c'
    x1,x2,cy,rx,ry=765,1635,1200,330,430
    d.ellipse((x1-rx,cy-ry,x1+rx,cy+ry),fill='#fff0a8')
    d.ellipse((x2-rx,cy-ry,x2+rx,cy+ry),fill='#fff0a8')
    m=[tuple(q) for q in bez([(x2-rx-60,cy+70),(x2-120,cy+190),(x2+130,cy+175),(x2+rx+60,cy+45)])]
    d.polygon([(x2-rx-60,cy-ry-60)]+m+[(x2+rx+60,cy-ry-60)],fill='#0d4a3f')
    kalem(d,halka(x1,cy,rx,ry),k,205,130,-20,4); kalem(d,halka(x2,cy,rx,ry),k,205,130,-20,6)
    return im
def dusk():
    M=1600; r=np.random.default_rng(12); Y,X=np.mgrid[0:M,0:M]/M
    n=sum(a*(lambda g:g/g.std())(gaussian_filter(r.standard_normal((M//4,M//4)),s)) for s,a in((46,.075),(20,.022)))
    n=np.asarray(Image.fromarray(n.astype('f4')).resize((M,M),Image.BICUBIC))
    v=np.hypot((X-.60)*.92,(Y-.68)*1.12)+n
    renk=['#fff1b0','#ffc145','#fb8b3c','#e4574f','#b03a6b','#6f2f74','#3b2a68','#1d2350']; es=[.075,.155,.235,.32,.41,.51,.63]
    im=Image.new('RGB',(M,M),renk[-1])
    for i in range(len(es)-1,-1,-1):
        m=Image.fromarray(((v<es[i])*255).astype('u1'))
        g=Image.fromarray((np.asarray(m.filter(ImageFilter.GaussianBlur(13)),float)*.42).astype('u1'))
        kay=Image.new('L',(M,M)); kay.paste(g,(-7,12)); im.paste('#0c0a22',(0,0),kay); im.paste(renk[i],(0,0),m)
    return im
def vida():
    N=2900; im=Image.new('RGB',(N,N),'#e8b321'); d=ImageDraw.Draw(im); K='#16150f'
    d.rectangle((560,520,1560,1520),fill=K)
    for x,y in((440,400),(440,1640),(1680,1640)): d.ellipse((x-48,y-48,x+48,y+48),fill=K)
    k=Image.new('RGBA',(N,N)); e=ImageDraw.Draw(k)
    e.rounded_rectangle((320,280,1800,1760),60,fill='#e9e4d6')
    for i in range(5): e.rounded_rectangle((570,540+i*215,1550,540+i*215+122),58,fill=K)
    for x,y in((440,400),(440,1640),(1680,1640)): e.ellipse((x-48,y-48,x+48,y+48),fill=K)
    e.ellipse((1570,290,1790,510),fill='#d6341f'); e.line((1615,460,1745,340),fill=K,width=44)
    k=k.rotate(38,center=(1680,400),resample=Image.BICUBIC)
    g=Image.new('RGBA',(N,N)); g.paste((60,40,0,120),(0,0),k.split()[3]); im.paste(g,(-28,44),g); im.paste(k,(0,0),k)
    return im.crop((20,0,2620,2600))
if __name__=='__main__':
    L=[('nur_gecesi',nur,'nurgecesi/brand'),('noor_at_night',noor,'nurgecesi/brand_en'),('dusk_atlas',dusk,'brand'),('dort_vida',vida,None)]
    kok=os.path.join(D,'..','..'); S=Image.new('RGB',(1600,1000),'white'); sd=ImageDraw.Draw(S)
    f=ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf',28)
    def yuvar(im,b):
        im=im.resize((b,b),Image.LANCZOS); m=Image.new('L',(b*4,b*4)); ImageDraw.Draw(m).ellipse((0,0,b*4,b*4),fill=255); return im,m.resize((b,b),Image.LANCZOS)
    for i,(ad,fn,eski) in enumerate(L):
        im=fn().resize((800,800),Image.LANCZOS); im.save(os.path.join(D,ad+'_800.png')); x=i*400
        sd.text((x+30,20),['Nur Gecesi','Noor at Night','Dusk Atlas','Dört Vida (yeni ad)'][i],fill='black',font=f)
        if eski:
            a,m=yuvar(Image.open(os.path.join(kok,eski,'logo_800.png')).convert('RGB'),230); S.paste(a,(x+85,95),m)
        else: sd.text((x+120,190),'(yeni)',fill='#999',font=f)
        a,m=yuvar(im,360); S.paste(a,(x+20,390),m)
        for b,xx in((88,70),(48,210),(32,300)): a,m=yuvar(im,b); S.paste(a,(x+xx,870-b//2),m)
    sd.text((30,62),'ESKİ',fill='#999',font=f); sd.text((30,350),'YENİ',fill='#999',font=f); S.save(os.path.join(D,'karsilastirma.png'))
