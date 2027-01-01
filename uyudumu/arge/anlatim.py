"""Günlük izlenmesi en yüksek anne videolarının kapakları (cikti/_kapaklar.jpg), ilk 30 sn sözleri ve konuşma hızı"""
import yt_dlp,json,os,sys,io,urllib.request as U,concurrent.futures as C
from PIL import Image,ImageDraw
sys.stdout.reconfigure(encoding='utf-8');O=[o for o in json.load(open('uyudumu/arge/derin.json',encoding='utf-8')) if 'hata' not in o]
at=('Alperen','Pufi','Ninniler','Elit Yavru','Barış Özcan','Mor Elma','Boo Roar','Haber','Rüya','Kırgil','Baştürk')
L=sorted([o for o in O if o['sn']>180 and not any(a in o['k'] for a in at)],key=lambda o:-o['gunluk'])[:30]
al=lambda u:U.urlopen(U.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=30).read()
def g(o):
    try:im=Image.open(io.BytesIO(al(f"https://i.ytimg.com/vi/{o['id']}/hqdefault.jpg"))).convert('RGB').crop((0,45,480,315)).resize((384,216))
    except Exception:im=Image.new('RGB',(384,216))
    s=''
    try:
        i=yt_dlp.YoutubeDL(dict(quiet=True,no_warnings=True,skip_download=True,ignore_no_formats_error=True)).extract_info('https://www.youtube.com/watch?v='+o['id'],download=False)
        a=i.get('automatic_captions') or {};a=a.get('tr-orig') or a.get('tr') or (i.get('subtitles') or {}).get('tr') or [];u=next(x['url'] for x in a if x['ext']=='json3')
        e=json.loads(al(u))['events'];w=[(x['tStartMs']/1000,''.join(y['utf8'] for y in x['segs']).strip()) for x in e if x.get('segs')]
        o['metin']=' '.join(t for _,t in w if t);s=' '.join(t for z,t in w if z<32 and t)
    except Exception as x:s='('+type(x).__name__+')'
    return im,s
with C.ThreadPoolExecutor(3) as h:R=list(h.map(g,L))
T=Image.new('RGB',(384*5,236*6),'white');d=ImageDraw.Draw(T)
for n,(o,(im,s)) in enumerate(zip(L,R)):
    x,y=n%5*384,n//5*236;T.paste(im,(x,y));d.text((x+4,y+219),f"{n+1}) {o['gunluk']:.0f}/gun {o['k'][:30]}".encode('latin1','replace').decode('latin1'),fill='black')
    print(f"{n+1}) {o['b'][:80]} | {o['sn']/60:.1f}dk, {len(o.get('metin','').split())/(o['sn']/60):.0f} kelime/dk\n   {s[:520]}")
T.save('uyudumu/cikti/_kapaklar.jpg',quality=88)
json.dump([dict(id=o['id'],b=o['b'],metin=o.get('metin','')) for o in L],open('uyudumu/cikti/_metinler.json','w',encoding='utf-8'),ensure_ascii=False)
