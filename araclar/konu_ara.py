"""Konu araştırması: python araclar/konu_ara.py US|TR "arama 1" "arama 2" ...  (ilk sonuçların izlenmesi; kanal başarısı garantisi değil)"""
import re,sys,urllib.request,urllib.parse,json,statistics as st
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding='utf-8')
def walk(o,k):
    if isinstance(o,dict):
        for a,b in o.items():
            if a==k: yield b
            yield from walk(b,k)
    elif isinstance(o,list):
        for x in o: yield from walk(x,k)
def num(s):
    d=re.sub(r'\D','',s or ''); return int(d) if d else 0
def txt(x): return (x or {}).get('simpleText') or ''.join(r['text'] for r in (x or {}).get('runs',[]))
def ara(q):
    u='https://www.youtube.com/results?hl=en&gl='+dil+'&search_query='+urllib.parse.quote(q)
    r=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/130','Accept-Language':'en-US,en','Cookie':'SOCS=CAI; CONSENT=YES+1'})
    try:
        h=urllib.request.urlopen(r,timeout=30).read().decode('utf-8','ignore')
        d=json.loads(re.search(r'var ytInitialData = (\{.*?\});</script>',h,re.S).group(1))
    except Exception as e: return q,[],[],repr(e)
    V=[(num(txt(v.get('viewCountText'))),txt(v.get('title')),txt(v.get('ownerText')),txt(v.get('publishedTimeText')),txt(v.get('lengthText'))) for v in walk(d,'videoRenderer')]
    S=[v.get('accessibilityText','') for v in walk(d,'shortsLockupViewModel')]
    return q,V,S,''
dil=sys.argv[1] if len(sys.argv)>2 else 'US'; Q=sys.argv[2:]
with ThreadPoolExecutor(5) as ex:
    for q,V,S,e in ex.map(ara,Q):
        n=[v[0] for v in V if v[0]]
        print(f'\n## {q} | n={len(n)} medyan={int(st.median(n)) if n else 0:,} {e}')
        for v in sorted(V,reverse=True)[:5]: print('  ',f'{v[0]:,}',*[x[:75] for x in v[1:]],sep=' | ')
        for s in S[:4]: print('   S',s[:120])
