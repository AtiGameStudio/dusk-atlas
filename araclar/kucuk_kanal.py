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
Q={'UYKU_TR':['uyku müziği','hipnoz müziği uyku','delta dalgaları','uyku meditasyonu','derin uyku frekansı','bebek uyku sesi'],
'UYKU_EN':['delta waves deep sleep','528hz sleep music','black screen sleep sounds','sleep hypnosis','brown noise 10 hours','cozy ambience'],
'DIN_TR':['uyumadan önce okunacak dualar','peygamber kıssaları uzun','rızık duası','sekine duası','islami uyku hikayesi','huzur veren dualar'],
'DIN_EN':['islamic bedtime stories','prophet stories sleep','dua before sleep'],
'SIM':['ai learns to','evolution simulator','i taught ai to play','yapay zeka öğreniyor','reinforcement learning simulation game'],
'BEBEK':['pış pış bebek uyutma','bebek uyku müziği','uyku masalı','masal dinle uyku'],'3D':['3d baskı','3d yazıcı ile para kazanmak','3d printed toys','bambu lab print'],'MIN':['optical illusions test','physics simulation comparison','how it works 3d animation','history of invention animation']}
D={}
with ThreadPoolExecutor(8) as ex:
    for g,r in ex.map(ara,[(g,q) for g in Q for q in Q[g]]):
        for x in r: D.setdefault(g,{})[x[6]]=x
kan={x[3] for d in D.values() for x in d.values() if x[3] and x[0]>=20000}
print('kanal',len(kan))
sys.path.insert(0,sys.argv[1]); import ig
o=ig.al('yt:oauth'); T=json.load(urllib.request.urlopen('https://oauth2.googleapis.com/token',urllib.parse.urlencode({**{a:o[a] for a in('client_id','client_secret','refresh_token')},'grant_type':'refresh_token'}).encode(),timeout=40))['access_token']
B={};Y={};kan=list(kan)
for i in range(0,len(kan),50):
    for c in json.load(urllib.request.urlopen(urllib.request.Request('https://www.googleapis.com/youtube/v3/channels?part=statistics,snippet&maxResults=50&id='+','.join(kan[i:i+50]),headers={'Authorization':'Bearer '+T}),timeout=40))['items']:
        B[c['id']]=int(c['statistics'].get('subscriberCount',0)); Y[c['id']]=(c['snippet']['publishedAt'][:7],c['statistics']['videoCount'],c['statistics']['viewCount'])
print('abone okunan',sum(v is not None for v in B.values()))
for g,d in D.items():
    l=[(x[0]/max(B[x[3]],100),B[x[3]])+x for x in d.values() if B.get(x[3]) is not None and x[0]>=20000]
    k=sorted((x for x in l if x[1]<=30000),key=lambda x:-x[2])
    print(f'\n## {g} toplam {len(d)} video, 20B+ izlenen {len(l)}, 30B altı aboneli kanaldan {len(k)}')
    for x in k[:9]: print(f'  {x[2]:>9,} izl | {x[1]:>6,} abone | {x[7]:>8} | {x[6]} | {x[4]} | {x[3]} | {x[8]} | acilis,video,toplam {Y[x[5]]}')
