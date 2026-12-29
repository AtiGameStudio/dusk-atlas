"""Son ~14 ayda açılmış kanalları tema tema bulur: video başına izlenme ve 1000 izlenmede abone (insan nerede abone oluyor). python araclar/yeni_kanal.py nurgecesi [en erken açılış YYYY-MM]"""
import re,sys,json,urllib.request,urllib.parse
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding='utf-8')
H={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/130','Accept-Language':'en-US,en','Cookie':'SOCS=CAI; CONSENT=YES+1'}
def walk(o,k):
    if isinstance(o,dict):
        for a,b in o.items():
            if a==k: yield b
            yield from walk(b,k)
    elif isinstance(o,list):
        for x in o: yield from walk(x,k)
txt=lambda x:(x or {}).get('simpleText') or ''.join(r['text'] for r in (x or {}).get('runs',[]))
def say(s):
    m=re.search(r'([\d.,]+)\s*([KMB])?',s or ''); return int(float(m[1].replace(',',''))*{'K':1e3,'M':1e6,'B':1e9}.get(m[2],1)) if m else 0
def al(u): return urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=20).read().decode('utf-8','ignore')
def ara(a):
    g,q=a
    try: d=json.loads(re.search(r'var ytInitialData = (\{.*?\});</script>',al('https://www.youtube.com/results?hl=en&gl='+('TR' if g.endswith('TR') else 'US')+'&sp=EgIIBQ%3D%3D&search_query='+urllib.parse.quote(q)),re.S)[1])
    except Exception as e: print('HATA',q,repr(e)[:80]); return g,[]
    r=[]
    for v in walk(d,'videoRenderer'):
        L=txt(v.get('lengthText')); 
        if not L or (L.count(':')==1 and int(L.split(':')[0])<4): continue
        c=next(walk(v.get('ownerText',{}),'browseId'),None)
        r.append((say(txt(v.get('viewCountText')).replace(' views','')),txt(v.get('title'))[:80],txt(v.get('ownerText')),c,txt(v.get('publishedTimeText')),L,v.get('videoId')))
    return g,r
Q={
'AI SIM':['ai learns to survive simulation','i simulated civilization','1000 ai agents simulation','evolution simulation experiment','i let ai run a country','ai learns to escape','simulated economy experiment','ai agents village','ant colony simulation'],
'TURNUVA':['marble race tournament season','country marble race league','simulation tournament elimination','battle simulation 1000 vs','ball battle simulator','robot league simulation'],
'OYUN GIBI':['can you survive interactive video','guess the country quiz','murder mystery solve it yourself','escape room video you decide','logic puzzles with answers long','spot the difference story','detective riddles case'],
'HARITA/TARIH':['every year map animation','what if history map simulation','city growth timelapse simulation','history of a street 1000 years','a day in ancient city animation','how people lived medieval night'],
'BILIM':['visual explanation physics simulation','what happens if every hour','scale comparison 3d','math visualized story','probability paradox explained simulation','how it is made 3d animation'],
'INSA':['building a city from scratch no talking','miniature world building story','terrarium ecosystem 1 year','blender short film series','procedural generation world devlog','automata mechanical toys'],
'UYKU HIKAYE':['boring history for sleep','sleep story slow tv','fall asleep to science','cozy ambience with story','rainy night radio fictional','sleep documentary space'],
'TR':['yapay zeka simülasyon deneyi','simülasyon ile dünya','dedektif bulmacası çöz','tarih simülasyonu harita','uyku için tarih hikayeleri','sıkıcı tarih uyku','bilim deneyi animasyon','bulmaca zeka soruları uzun','ekonomi simülasyonu','küçük dünya kuruyorum']}
D={}
with ThreadPoolExecutor(8) as ex:
    for g,r in ex.map(ara,[(g,q) for g in Q for q in Q[g]]):
        for x in r: D.setdefault(g,{})[x[6]]=x
ERKEN=sys.argv[2] if len(sys.argv)>2 else '2025-11'
kan=list({x[3] for d in D.values() for x in d.values() if x[3] and x[0]>=5000}); print('kanal',len(kan))
sys.path.insert(0,sys.argv[1]); import ig
o=ig.al('yt:oauth'); T=json.load(urllib.request.urlopen('https://oauth2.googleapis.com/token',urllib.parse.urlencode({**{a:o[a] for a in('client_id','client_secret','refresh_token')},'grant_type':'refresh_token'}).encode(),timeout=40))['access_token']
C={}
for i in range(0,len(kan),50):
    for c in json.load(urllib.request.urlopen(urllib.request.Request('https://www.googleapis.com/youtube/v3/channels?part=statistics,snippet&maxResults=50&id='+','.join(kan[i:i+50]),headers={'Authorization':'Bearer '+T}),timeout=40))['items']: C[c['id']]=c
for g,d in D.items():
    G={}
    for x in d.values(): G.setdefault(x[3],[]).append(x)
    L=[]
    for k,v in G.items():
        c=C.get(k)
        if not c or c['snippet']['publishedAt'][:7]<ERKEN: continue
        s=c['statistics']; n,iz,ab=int(s['videoCount']),int(s['viewCount']),int(s.get('subscriberCount',0))
        if n and iz>=20000: L.append((iz/n,c['snippet']['title'],c['snippet']['publishedAt'][:7],n,iz,ab,1000*ab/iz,sorted(v,reverse=True)[:2]))
    print(f'\n## {g}: {len(d)} uzun video, {len(G)} kanal, yeni açılmış {len(L)}')
    for x in sorted(L,reverse=True)[:9]: print(f'  {x[1][:34]} | açılış {x[2]} | {x[3]} video | toplam {x[4]:,} | video başı {x[0]:,.0f} | abone {x[5]:,} | 1000 izl.de {x[6]:.1f} abone'); [print(f'       {q[0]:,} {q[5]} {q[4]}: {q[1]}') for q in x[7]]
