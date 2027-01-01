"""Kanaldaki bütün videolar: durum, izlenme, yaş. python uyudumu/arge/envanter.py"""
import json,os,re,sys,urllib.request,urllib.parse
sys.stdout.reconfigure(encoding='utf-8');K=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,K+'/../../nurgecesi')
import ig
o=ig.al('yt:oauth:dv');T=json.load(urllib.request.urlopen('https://oauth2.googleapis.com/token',urllib.parse.urlencode({**{k:o[k] for k in('client_id','client_secret','refresh_token')},'grant_type':'refresh_token'}).encode(),timeout=60))['access_token']
g=lambda y:json.load(urllib.request.urlopen(urllib.request.Request('https://www.googleapis.com/youtube/v3/'+y,headers={'Authorization':'Bearer '+T}),timeout=60))
c=g('channels?part=snippet,brandingSettings,contentDetails,statistics,status&mine=true')['items'][0];print(c['snippet']['title'],c['statistics'],c['status']);print(json.dumps(c['brandingSettings'],ensure_ascii=False)[:900])
u=c['contentDetails']['relatedPlaylists']['uploads'];I=[];p=''
while True:
    r=g(f'playlistItems?part=contentDetails&maxResults=50&playlistId={u}&pageToken={p}');I+=[x['contentDetails']['videoId'] for x in r['items']];p=r.get('nextPageToken','')
    if not p:break
for i in range(0,len(I),50):
    for v in g('videos?part=snippet,status,statistics,contentDetails&id='+','.join(I[i:i+50]))['items']:
        print(v['id'],v['snippet']['publishedAt'][:10],v['status']['privacyStatus'],v['status'].get('publishAt','-'),v['contentDetails']['duration'],v['statistics'].get('viewCount'),v['snippet']['title'][:70])
