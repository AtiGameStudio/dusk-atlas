"""Anne kanallarında son uzun ve Short'ların izlenmesi: hangi tür ne getiriyor, hangi sıklıkta"""
import yt_dlp,json,os,sys,datetime as D,statistics as S,concurrent.futures as C
sys.stdout.reconfigure(encoding='utf-8');K=os.path.dirname(os.path.abspath(__file__))
H={x['kid']:x['k'] for v in json.load(open(K+'/izlenme.json',encoding='utf-8')).values() for x in v if x['kid']}
AD=['Osman GÖNÜLAL','Jinekolog Dr. Kağan Kocatepe','ebebek','PD.Barış ŞAHİN','Ferzan Ebe','Uzm. Dr. Cihangir Ertekin','Baby Sleep Academy','Dr. Ayşe Duman','Kaptan Pediatri','Bir Zamanlar Uykusuzduk','Dr. Mehmet Çelik','Hatice Kübra Tongar','Uzm. DKT Alperen Ünal ile Konuş Benimle','Emzirme Danışmanı Ebe Tülin Bulur','Dr.Serhat Duman ile Çocuk Sağlığı Rehberi: 101','Psikoloji Okulu','Doktoramcam','Özlem Karahasanoğlu']
def g(a):
    kid=next((i for i,k in H.items() if k.strip()==a),None)
    if not kid:return a,None
    o={}
    for t in('videos','shorts'):
        try:
            r=yt_dlp.YoutubeDL(dict(quiet=True,extract_flat=True,no_warnings=True,playlistend=60,extractor_args={'youtubetab':{'approximate_date':['']}})).extract_info(f'https://www.youtube.com/channel/{kid}/{t}',download=False)
            o[t]=[dict(id=e['id'],b=e['title'],iz=e.get('view_count') or 0,z=e.get('timestamp'),sn=e.get('duration')) for e in r['entries']];o['abone']=r.get('channel_follower_count') or o.get('abone')
        except Exception as e:o[t]=[]
    return a,o
with C.ThreadPoolExecutor(4) as h:R=dict(h.map(g,AD))
json.dump(R,open(K+'/oran.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
n=D.datetime.now().timestamp()
for a,o in R.items():
    if not o:print(a,'yok');continue
    v=o['videos'];s=o['shorts'];y=[x for x in v if x['z'] and n-x['z']<100*86400]
    print(f"{a[:34]} | abone {o['abone'] or 0:,} | son 100 gün uzun {len(y)}{'+' if len(y)==60 else ''}, ortanca {S.median([x['iz'] for x in y]) if y else 0:,.0f} | son 60 Short ortanca {S.median([x['iz'] for x in s]) if s else 0:,.0f}, en çok {max([x['iz'] for x in s] or [0]):,} ({len(s)})")
    for x in sorted(y,key=lambda x:-x['iz'])[:4]:print('     U',f"{x['iz']:,}",round((x['sn'] or 0)/60,1),'dk',x['b'][:90])
    for x in sorted(s,key=lambda x:-x['iz'])[:3]:print('     S',f"{x['iz']:,}",x['b'][:90])
