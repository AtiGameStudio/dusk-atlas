"""Soruların YouTube'daki gerçek karşılığı: her arama için ilk 25 video (süre, izlenme, kanal). Çıktı izlenme.json"""
import yt_dlp,json,os,sys,concurrent.futures as C,collections as Q,statistics as S
sys.stdout.reconfigure(encoding='utf-8')
A='''bebek neden uyumaz|bebek neden ağlar|bebek neden kusar|bebek neden hıçkırır|bebek neden emmek istemez|bebekler neden gülerek uyur|bebekler neden öpülmez|yenidoğan bebek kaç saat uyur|yenidoğan bebek kaç dakika emer|bebek ne zaman emekler|bebek ne zaman yürür|bebek ne zaman konuşur|bebek ne zaman oturur|bebekler ne zaman diş çıkarır|bebekler ne zaman görmeye başlar|bebeklere ne zaman su verilir|bebeklere bal ne zaman verilir|bebek gazı nasıl çıkarılır|bebeklerde kabızlık|bebeklerde burun tıkanıklığı|bebekte sarılık|1 aylık bebek gelişimi|3 aylık bebek gelişimi|4 aylık bebek gelişimi|6 aylık bebek gelişimi|ek gıdaya ne zaman başlanır|ek gıdaya nasıl başlanır|6 aylık bebek kahvaltısı|anne sütü nasıl artar|anne sütü yetiyor mu nasıl anlarım|anne sütü nasıl saklanır|emzirirken kilo vermek|emzirme nasıl yapılır|doğum sonrası saç dökülmesi|lohusalık depresyonu|hamilelikte mide bulantısı neden olur|hamilelikte bebek hareketleri ne zaman hissedilir|hamilelikte beslenme|hamilelik hafta hafta bebek gelişimi|doğum nasıl başlar|normal doğum mu sezaryen mi|hamileyken saç boyanır mı|çocuğum yemek yemiyor|çocuğum söz dinlemiyor|çocuklar neden geç konuşur|2 yaş sendromu|tuvalet eğitimi nasıl verilir|çocuk neden vurur|bebeklerde uyku eğitimi|bebeklerde ateş nasıl düşürülür|çocuklarda ekran süresi|bebeğin zeka gelişimi için ne yapmalı|bebekle hangi oyunlar oynanır'''.split('|')
def g(q):
    try: r=yt_dlp.YoutubeDL(dict(quiet=True,extract_flat=True,no_warnings=True,ignoreerrors=True,extractor_args={'youtube':{'lang':['tr']}})).extract_info('ytsearch25:'+q,download=False)
    except Exception as e: return q,[]
    return q,[dict(id=e['id'],b=e['title'],sn=e.get('duration') or 0,iz=e.get('view_count') or 0,k=e.get('channel'),kid=e.get('channel_id')) for e in (r or {}).get('entries',[]) if e]
with C.ThreadPoolExecutor(4) as h: R=dict(h.map(g,A))
json.dump(R,open(os.path.join(os.path.dirname(__file__),'izlenme.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=0)
T=[]
for q,v in R.items():
    u=[x for x in v if x['sn']>180]; s=[x for x in v if x['sn']<=180]
    T.append((S.median([x['iz'] for x in u]) if u else 0,q,len(u),max([x['iz'] for x in u] or [0]),len(s),S.median([x['iz'] for x in s]) if s else 0))
print('UZUN ortanca | en çok | adet | kısa ortanca | soru')
for m,q,n,mx,ns,ms in sorted(T,reverse=True): print(f'{m:>9,.0f} {mx:>10,} {n:>3} {ms:>9,.0f}  {q}')
H={x['id']:x for v in R.values() for x in v}
print('\nEN ÇOK İZLENEN UZUNLAR')
for x in sorted([x for x in H.values() if x['sn']>180],key=lambda x:-x['iz'])[:60]: print(f"{x['iz']:>10,} {x['sn']/60:5.1f}dk {x['k']} | {x['b']} | {x['id']}")
c=Q.defaultdict(list)
for x in H.values(): c[x['k']].append(x['iz'])
print('\nEN SIK KANALLAR'); [print(len(v),f'{S.median(v):,.0f}',k) for k,v in sorted(c.items(),key=lambda a:-len(a[1]))[:35]]
