"""Annelerin YouTube ve Google'a yazdığı soruları toplar (otomatik tamamlama). Çıktı: oneri.json"""
import json,urllib.request as U,urllib.parse as P,concurrent.futures as C,os,sys
sys.stdout.reconfigure(encoding='utf-8')
KOK=['bebeğim neden','bebek neden','bebekler neden','bebek ne zaman','bebekler ne zaman','bebeğim ne zaman','bebeklerde','yenidoğan','yenidoğan bebek neden','yenidoğan bebek kaç','1 aylık bebek','2 aylık bebek','3 aylık bebek','4 aylık bebek','6 aylık bebek','9 aylık bebek','1 yaş','2 yaş','3 yaş','hamilelikte','hamileyken','hamilelikte neden','hamilelikte ne zaman','hamilelikte bebek','hamilelik belirtileri','doğum','doğum nasıl','normal doğum','sezaryen','doğum sonrası','lohusalık','emzirme','emzirirken','anne sütü','anne sütü nasıl','sütüm','ek gıda','ek gıdaya','bebeklere ne zaman','bebeklere','çocuğum neden','çocuklar neden','çocuk neden','çocuğum yemek','çocuklarda','tuvalet eğitimi','2 yaş sendromu','bebek uykusu','bebek uyku','bebek kaç','bebek gaz','bebek kusma','bebek kaka','annelik','anne olmak']
def g(a):
    q,ds=a
    try:
        r=json.loads(U.urlopen(U.Request('https://suggestqueries.google.com/complete/search?'+P.urlencode({'client':'firefox','hl':'tr','gl':'tr','q':q,**({'ds':'yt'} if ds else {})}),headers={'User-Agent':'Mozilla/5.0'}),timeout=20).read().decode('utf-8','replace'));return q,ds,r[1]
    except Exception as e:return q,ds,['HATA '+str(e)]
with C.ThreadPoolExecutor(4) as h: R=list(h.map(g,[(k,d) for k in KOK for d in (1,0)]))
json.dump([dict(kok=q,yer='yt' if d else 'google',oneri=o) for q,d,o in R],open(os.path.join(os.path.dirname(__file__),'oneri.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=0)
for q,d,o in R: print(('YT ' if d else 'GG ')+q+': '+' | '.join(x.replace(q,'~') for x in o))
