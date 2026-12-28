import json,sys,urllib.request,urllib.parse,re
from datetime import date,timedelta
sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0,sys.argv[1]); import ig
def sn(d):
    m=re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',d); a=[int(x or 0) for x in m.groups()]; return a[0]*3600+a[1]*60+a[2]
for k in ['ase','ng','en','dv','da']:
    try:
        o=ig.al('yt:oauth'+('' if k=='ng' else ':'+k)); t=json.load(urllib.request.urlopen('https://oauth2.googleapis.com/token',urllib.parse.urlencode({**{a:o[a] for a in('client_id','client_secret','refresh_token')},'grant_type':'refresh_token'}).encode(),timeout=60))['access_token']
        g=lambda u,**p: json.load(urllib.request.urlopen(urllib.request.Request(u+'?'+urllib.parse.urlencode(p),headers={'Authorization':'Bearer '+t}),timeout=60))
        A='https://www.googleapis.com/youtube/v3/'; R='https://youtubeanalytics.googleapis.com/v2/reports'
        c=g(A+'channels',part='contentDetails',mine='true')['items'][0]
        ids=[i['contentDetails']['videoId'] for i in g(A+'playlistItems',part='contentDetails',playlistId=c['contentDetails']['relatedPlaylists']['uploads'],maxResults=50)['items']]
        vs=[v for v in g(A+'videos',part='snippet,status,statistics,contentDetails',id=','.join(ids))['items'] if v['status']['privacyStatus']=='public' and sn(v['contentDetails']['duration'])<=75 and v['snippet']['publishedAt']>'2026-12-01']
        print('==',k)
        P=dict(ids='channel==MINE',startDate='2026-12-01',endDate=str(date.today()))
        for v in sorted(vs,key=lambda v:-int(v['statistics'].get('viewCount',0))):
            d=sn(v['contentDetails']['duration']); f='video=='+v['id']
            print(v['id'],d,'sn izl',v['statistics'].get('viewCount'),v['snippet']['title'][:55])
            try:
                r=g(R,**P,metrics='views,engagedViews,averageViewPercentage,shares',filters=f).get('rows'); print('   ozet',r)
                q=g(R,**P,metrics='audienceWatchRatio',dimensions='elapsedVideoTimeRatio',filters=f).get('rows') or []
                if q:
                    at=lambda s: min(q,key=lambda x:abs(x[0]*d-s))[1]
                    print('   ',' '.join(f'{s}s:{at(s):.2f}' for s in (1,2,3,5,8,12,20,30,40,50) if s<d))
            except urllib.error.HTTPError as e: print('   HTTP',e.code,e.read()[:150])
    except Exception as e: print(k,repr(e)[:200])
