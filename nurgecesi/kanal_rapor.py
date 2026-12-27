"""Dört kanalın + Asecko'nun özeti: abone, son videolar, izlenen yüzde (Analytics). python nurgecesi/kanal_rapor.py [gün]"""
import json, sys, os, urllib.request, urllib.parse
from datetime import date, timedelta
from concurrent.futures import ThreadPoolExecutor
sys.stdout.reconfigure(encoding='utf-8'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import ig
def rapor(k):
    s = []
    try:
        o = ig.al('yt:oauth' + ('' if k == 'ng' else ':' + k)); t = json.load(urllib.request.urlopen('https://oauth2.googleapis.com/token', urllib.parse.urlencode({**{a: o[a] for a in ('client_id', 'client_secret', 'refresh_token')}, 'grant_type': 'refresh_token'}).encode(), timeout=60))['access_token']
        g = lambda u, **p: json.load(urllib.request.urlopen(urllib.request.Request(u + '?' + urllib.parse.urlencode(p), headers={'Authorization': 'Bearer ' + t}), timeout=60))
        A = 'https://www.googleapis.com/youtube/v3/'; c = g(A + 'channels', part='snippet,statistics,contentDetails', mine='true')['items'][0]; s.append(f"== {k} {c['snippet']['title']} abone {c['statistics']['subscriberCount']} izlenme {c['statistics']['viewCount']}")
        ids = [i['contentDetails']['videoId'] for i in g(A + 'playlistItems', part='contentDetails', playlistId=c['contentDetails']['relatedPlaylists']['uploads'], maxResults=50)['items']]
        for v in sorted((v for v in g(A + 'videos', part='snippet,status,statistics,contentDetails', id=','.join(ids))['items'] if v['status']['privacyStatus'] == 'public'), key=lambda v: v['snippet']['publishedAt'], reverse=True)[:14]: s.append(f"  {v['snippet']['publishedAt'][5:16]} {v['id']} {v['contentDetails']['duration']:>8} izl {v['statistics'].get('viewCount')} beğ {v['statistics'].get('likeCount')} yor {v['statistics'].get('commentCount')} {v['snippet']['title'][:70]}")
        r = g('https://youtubeanalytics.googleapis.com/v2/reports', ids='channel==MINE', startDate=str(date.today() - timedelta(int(sys.argv[1]) if len(sys.argv) > 1 else 7)), endDate=str(date.today()), metrics='views,averageViewPercentage,averageViewDuration,subscribersGained', dimensions='video', sort='-views', maxResults=12); s += ['  A ' + ' '.join(map(str, q)) for q in r.get('rows', [])]
        y = g(A + 'commentThreads', part='snippet', allThreadsRelatedToChannelId=c['id'], maxResults=12)
        for i in y['items']: q = i['snippet']['topLevelComment']; s.append(f"  Y {q['snippet']['publishedAt'][:10]} {i['snippet']['videoId']} {q['id']} cevap:{i['snippet']['totalReplyCount']} {q['snippet']['authorDisplayName']}: {q['snippet']['textOriginal'][:140]!r}")
    except urllib.error.HTTPError as e: s.append(f'  {k} HTTP {e.code} {e.read()[:200]}')
    return '\n'.join(s)
with ThreadPoolExecutor(5) as ex: print('\n'.join(ex.map(rapor, ['ase', 'ng', 'en', 'da', 'dv'])))
