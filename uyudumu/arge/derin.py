"""Anne konusundaki en çok izlenen videoların tarihi, günlük izlenmesi, beğeni/yorum, tekrar izlenen anları, altyazısı. Çıktı derin.json"""
import yt_dlp,json,os,sys,re,datetime as D,concurrent.futures as C,urllib.request as U
sys.stdout.reconfigure(encoding='utf-8');K=os.path.dirname(os.path.abspath(__file__))
R=json.load(open(K+'/izlenme.json',encoding='utf-8'))
AT=re.compile(r'oyunca|oyunları|oyunu|şarkı|çizgi|MiniYo|Cem Yılmaz|Müge|Yeni Gelin|Neşet|Türkü|CoComelon|Sözler Köşkü|Hayalhanem|KızVız|Baby Born|KUZEY|Dua|Köprü|Yumurcak|Bibiligo|Farmees|Kız oyun|Turk Sevdali|Fatih',re.I)
H={x['id']:x for v in R.values() for x in v if not AT.search(x['b']+' '+(x['k'] or ''))}
uz=sorted([x for x in H.values() if x['sn']>180],key=lambda x:-x['iz'])[:90]; ks=sorted([x for x in H.values() if 0<x['sn']<=180],key=lambda x:-x['iz'])[:50]
def g(x):
    try:
        i=yt_dlp.YoutubeDL(dict(quiet=True,no_warnings=True,skip_download=True,ignore_no_formats_error=True)).extract_info('https://www.youtube.com/watch?v='+x['id'],download=False)
        g_=max(1,(D.date.today()-D.datetime.strptime(i['upload_date'],'%Y%m%d').date()).days)
        a=(i.get('automatic_captions') or {}).get('tr-orig') or (i.get('automatic_captions') or {}).get('tr') or (i.get('subtitles') or {}).get('tr') or []
        t=next((s['url'] for s in a if s['ext']=='json3'),None)
        return dict(id=x['id'],b=i['title'],k=i['channel'],abone=i.get('channel_follower_count'),sn=i['duration'],iz=i['view_count'],tarih=i['upload_date'],gunluk=round(i['view_count']/g_,1),begeni=i.get('like_count'),yorum=i.get('comment_count'),isi=[(round(h['start_time']),round(h['value'],2)) for h in (i.get('heatmap') or [])],kapak=i.get('thumbnail'),altyazi=t,bolum=[c['title'] for c in (i.get('chapters') or [])])
    except Exception as e: return dict(id=x['id'],hata=str(e)[:120])
with C.ThreadPoolExecutor(4) as h: O=list(h.map(g,uz+ks))
json.dump(O,open(K+'/derin.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
ok=[o for o in O if 'hata' not in o];print('tamam',len(ok),'hata',len(O)-len(ok),[o['hata'] for o in O if 'hata' in o][:2])
for ad,f in(('UZUN',lambda o:o['sn']>180),('KISA',lambda o:o['sn']<=180)):
    print('\n'+ad+' günlük izlenmeye göre')
    for o in sorted(filter(f,ok),key=lambda o:-o['gunluk'])[:45]: print(f"{o['gunluk']:>7.0f}/gün {o['iz']:>9,} {o['tarih']} {o['sn']/60:4.1f}dk {o['k'][:24]} ({o['abone'] or 0:,}) | {o['b'][:95]} | {o['id']}")
