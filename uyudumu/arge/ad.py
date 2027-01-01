"""Aday adların YouTube'da (aynı/benzer adlı kanal), YouTube handle, Instagram karşılığı"""
import yt_dlp,sys,urllib.request as U,urllib.error,urllib.parse as P,concurrent.futures as C,re
sys.stdout.reconfigure(encoding='utf-8')
def h(x):
    try: U.urlopen(U.Request('https://www.youtube.com/@'+x,headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read(10);return 'DOLU'
    except urllib.error.HTTPError as e: return 'boş' if e.code==404 else str(e.code)
    except Exception as e: return '?'
def g(a):
    d=a.lower().replace('̇','').translate(str.maketrans('çğıöşü','cgiosu'));d=re.sub('[^a-z0-9]','',d)
    try:
        r=yt_dlp.YoutubeDL(dict(quiet=True,extract_flat=True,no_warnings=True,playlistend=5)).extract_info('https://www.youtube.com/results?search_query='+P.quote(a)+'&sp=EgIQAg%253D%253D',download=False)
        k=[f"{e.get('title')} ({e.get('channel_follower_count') or 0:,})" for e in r['entries']][:5]
    except Exception as e:k=['HATA '+str(e)[:60]]
    return a,d,h(d),k
with C.ThreadPoolExecutor(3) as t:
    for a,d,s,k in t.map(g,sys.argv[1:]): print(f'{a} @{d}: {s} | '+' ; '.join(k))
