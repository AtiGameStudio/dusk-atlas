"""Nur Gecesi yayın planı (HTML): D:\\NurGecesi\\YAYIN_PLANI.html
python nurgecesi/plan_html.py [--bekle kod1,kod2]   (bekle: yeni hali bulutta olan, henüz yüklenmemeli)
Kartlar: tarih/saat, kapak, dosya adı, başlık/açıklama/etiket kopyala, "Yükledim" işareti (tarayıcıda saklanır)."""
import json, os, sys, base64, io, html, glob
from PIL import Image

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ISO = KOK + '/iso'; D = 'D:/NurGecesi'
V, M, G = D + '/videolar', D + '/metinler', D + '/gorseller'  # alt klasörler
bekle = set(sys.argv[sys.argv.index('--bekle') + 1].split(',')) if '--bekle' in sys.argv else set()

UZUN = [  # no, kod, tarih, gün, kısa ad, varsayılan yüklendi, [saat]
 (0, 't01_tesbihat', '23 Aralık', 'Çarşamba', 'Yatmadan Önce Tesbihat', 0, '20:00'),
 (1, 'y02_az_bilinen_1', '24 Aralık', 'Perşembe', 'Az Bilinen Hikâyeler 1', 1),
 (2, 'y03_yatmadan_once_hat', '26 Aralık', 'Cumartesi', 'Yatmadan Önce Okudukları', 1),
 (3, 'y08_mesnevi_papagan', '28 Aralık', 'Pazartesi', 'Mesnevî Papağan', 1),
 (4, 'y11_cocuklar_icin_dua', '30 Aralık', 'Çarşamba', 'Çocuklar İçin Dualar', 1),
 (5, 'y04_yuz_yil_uyuyan', '1 Ocak', 'Cuma', '100 Yıl Uyuyan Adam', 0),
 (6, 'y06_mirac_isra', '3 Ocak', 'Pazar', 'Miraç Kandili', 0),
 (7, 'y09_peygamber_dualari', '5 Ocak', 'Salı', 'Peygamber Duaları', 1),
 (8, 'y07_esma', '7 Ocak', 'Perşembe', 'Esmâ-ül Hüsnâ', 0),
 (9, 'y12_az_bilinen_2', '9 Ocak', 'Cumartesi', 'Az Bilinen Hikâyeler 2', 0),
 (10, 'y05_anne_baba_dua', '11 Ocak', 'Pazartesi', 'Anne Baba Duaları', 0),
 (11, 'y10_yasin_meali', '13 Ocak', 'Çarşamba', 'Yasin Meali', 0),
 (12, 'y01_mulk_kapadokya', '15 Ocak', 'Cuma', 'Mülk Suresi', 0),
]
# Shorts: uzun videodan 1 gün sonra 19:00
SHORT_TARIH = ['25 Aralık', '27 Aralık', '29 Aralık', '31 Aralık', '2 Ocak', '4 Ocak', '6 Ocak', '8 Ocak', '10 Ocak', '12 Ocak', '14 Ocak', '16 Ocak']
SHORT_GUN = ['Cuma', 'Pazar', 'Salı', 'Perşembe', 'Cumartesi', 'Pazartesi', 'Çarşamba', 'Cuma', 'Pazar', 'Salı', 'Perşembe', 'Cumartesi']


def yil(tar): return '2027' if 'Ocak' in tar else '2026'


def uzun_ad(no, tar, kisa): return f"{no:02d} - {tar} - {kisa}"


def resim(p, w=320):
    im = Image.open(p).convert('RGB'); im = im.resize((w, int(w * im.height / im.width)), Image.LANCZOS); b = io.BytesIO(); im.save(b, 'JPEG', quality=80)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()


def txt_oku(p):
    s = open(p, encoding='utf8').read(); r = {}
    for blok in s.split('=== ')[1:]:
        bas, _, govde = blok.partition(' ===\n'); r[bas.strip()] = govde.strip()
    return r.get('BAŞLIK', ''), r.get('AÇIKLAMA', ''), r.get('ETİKETLER', '')


def kart(id_, no, tar, gun, saat, dosya, kapak, baslik, acik, etiket, durum, varsayilan, ek='', dosyalar=()):
    e = html.escape
    alan = lambda ad, deger, cok=False: (f'<div class="alan"><div class="etk">{ad}<button onclick="kopyala(this)">Kopyala</button></div>'
                                         + (f'<textarea readonly rows="6">{e(deger)}</textarea>' if cok else f'<div class="deger">{e(deger)}</div>') + '</div>')
    return f'''<div class="kart" id="{id_}" data-v="{varsayilan}" data-f='{e(json.dumps(list(dosyalar), ensure_ascii=False))}' data-yok="{0 if durum[0] != 'yok' else 1}">
<div class="ust"><div class="no">{no}</div><div class="tarih"><b>{tar} {yil(tar)}</b> {gun} · <b class="saat">{saat}</b></div><div class="ozb">{e(baslik)}</div>
<label class="isaret"><input type="checkbox" onchange="isaretle(this)"> Yükledim</label><button class="sil" onclick="sil(this)">🗑 Klasörden sil</button><span class="silindi-yazi">silindi ✓</span></div>
<div class="govde"><img src="{kapak}"><div class="bilgi">
<div class="dosya">📁 {e(dosya)} <span class="durum {durum[0]}">{durum[1]}</span></div>{ek}
{alan('Başlık', baslik)}{alan('Açıklama', acik, True)}{alan('Etiketler', etiket)}
<div class="plan">Planla → <b>{tar} {yil(tar)}, saat {saat}</b> · Kapak: aynı adlı <b>.jpg</b> · Kitle: çocuklar için yapılmamış</div>
</div></div></div>'''


kartlar = []
for no, kod, tar, gun, kisa, v, *sa in UZUN:
    ad = uzun_ad(no, tar, kisa); tp = f'{M}/{ad}.txt'; jp = f'{G}/{ad}.jpg'; mp = f'{V}/{ad}.mp4'
    if os.path.exists(tp): b, a, t = txt_oku(tp)
    else:
        vj = f'{ISO}/videolar/{kod}.json'
        y = json.load(open(vj, encoding='utf8'))['yt'] if os.path.exists(vj) else {'title': '(hazırlanıyor)', 'description': '', 'tags': []}
        b, a, t = y['title'], y['description'], ', '.join(y['tags'])
    kp = jp if os.path.exists(jp) else (glob.glob(f'C:/Users/ASUS/AppData/Local/Temp/claude/s/846102888150/scratchpad/plan/{kod}/*.png') or [None])[0]
    kapak = resim(kp) if kp else ''
    if v: durum = ('ok', 'yüklendi')
    elif kod in bekle: durum = ('bek', 'yeni hali iniyor, henüz YÜKLEME')
    elif os.path.exists(mp): durum = ('ok', 'klasörde hazır')
    else: durum = ('bek', 'henüz inmedi')
    if v and not os.path.exists(mp): durum = ('yok', 'klasörden silinmiş')
    kartlar.append(kart(f'u{no}', no, tar, gun, (sa or ['21:00'])[0], ad + '.mp4', kapak, b, a, t, durum, v, dosyalar=[f'videolar/{ad}.mp4', f'gorseller/{ad}.jpg', f'metinler/{ad}.txt']))

skart = []
for pj in sorted(glob.glob(f'{ISO}/nur_shorts/*.json')):
    for s in json.load(open(pj, encoding='utf8')):
        if 'tarih' in s:  # özel tarihli Short (parti dosyasında tarih/gun/saat/uzun_no/dosya)
            uz = next(u for u in UZUN if u[0] == s['uzun_no']); ad = s['dosya']; tar, gun, saat, etk = s['tarih'], s['gun'], s['saat'], s['etiket']
        else:
            no = int(s['ad'][1:3]); uz = next(u for u in UZUN if u[0] == no); ad = f"S{no:02d} - {SHORT_TARIH[no - 1]} - Short"; tar, gun, saat, etk = SHORT_TARIH[no - 1], SHORT_GUN[no - 1], '19:00', str(no)
        mp = f'{V}/{ad}.mp4'
        uzun_baslik = json.load(open(f'{ISO}/videolar/{s["kaynak"]}.json', encoding='utf8'))['yt']['title']
        acik = s['description'] + f"\n\nTamamı kanalda: {uzun_baslik}\n\n#shorts"
        kp = f'{G}/{uzun_ad(uz[0], uz[2], uz[4])}.jpg'
        ek = f'<div class="ilgili">İlgili video olarak bağla → <b>{uz[0]:02d} · {html.escape(uzun_baslik)}</b></div>'
        durum = ('ok', 'klasörde hazır') if os.path.exists(mp) else ('bek', 'henüz inmedi')
        skart.append(kart('s' + etk, 'S' + etk, tar, gun, saat, ad + '.mp4', resim(kp, 180) if os.path.exists(kp) else '', s['title'], acik, ', '.join(s['tags']), durum, 0, ek, dosyalar=[f'videolar/{ad}.mp4']))

CSS = '''body{font-family:"Segoe UI",system-ui,sans-serif;background:#f4efe4 radial-gradient(circle at 50% -200px,#e9dcc0,#f4efe4 700px);color:#1f1a14;margin:0 auto;padding:0 28px 40px;max-width:1100px}
.bas{background:linear-gradient(135deg,#0f1838,#24305a 60%,#3a2f5a);color:#f6e7c2;margin:0 -28px 16px;padding:26px 28px 20px;border-radius:0 0 18px 18px;position:relative;overflow:hidden}
.bas h1{color:#ffd88a;font-family:Georgia,serif;font-size:34px}.bas .alt{color:#d9cfe9}.bas:after{content:'☾ ✦ ✧ ✦';position:absolute;right:30px;top:18px;font-size:40px;color:rgba(255,216,138,.35);letter-spacing:8px}
h1{color:#24305a;margin:0}.alt{color:#7a6a50;margin:4px 0 14px}h2{color:#24305a;margin:26px 0 8px;border-bottom:2px solid #d8c9a8;padding-bottom:4px}
.ozet{background:#24305a;color:#fff;border-radius:10px;padding:12px 16px;font-size:17px;margin-bottom:10px}.ozet b{color:#ffd88a}
.kart{background:#fff;border-radius:10px;margin:12px 0;box-shadow:0 1px 4px rgba(0,0,0,.12);overflow:hidden}
.kart.bitti,.kart.silindi{opacity:.55}.kart.bitti .govde,.kart.silindi .govde{display:none}.kart.bitti .ust,.kart.silindi .ust{cursor:pointer;padding:6px 14px}
.ozb{display:none;font-size:13px;color:#555;flex:2;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.kart.bitti .ozb,.kart.silindi .ozb{display:block}.kart.bitti .tarih,.kart.silindi .tarih{flex:0 0 auto;font-size:14px}.kart.bitti .no,.kart.silindi .no{font-size:18px}
.kart.acik .govde{display:flex!important}.kart.acik .govde img{width:160px;filter:grayscale(.7)}.kart.acik .alan,.kart.acik .plan,.kart.acik .ilgili{display:none}.kart.acik .alan:first-of-type{display:block}.kart.siradaki{outline:3px solid #e0a12a}
.ust{display:flex;align-items:center;gap:14px;padding:10px 14px;background:#faf6ec}.no{font-size:26px;font-weight:800;color:#b88a3a;min-width:46px}
.tarih{flex:1;font-size:16px}.saat{color:#24305a}.isaret{font-size:16px;font-weight:700;cursor:pointer;background:#e9f3ea;padding:6px 12px;border-radius:8px}
.isaret input{transform:scale(1.5);margin-right:6px}.govde{display:flex;gap:16px;padding:12px 14px}.govde img{width:320px;height:auto;border-radius:6px;align-self:flex-start}
.bilgi{flex:1;min-width:0}.dosya{font-weight:700;color:#24305a;margin-bottom:8px}.durum{font-size:12px;padding:2px 8px;border-radius:10px;margin-left:6px}
.durum.ok{background:#dcefdc;color:#2d7a3a}.durum.bek{background:#fbe6c4;color:#9a5a00}.durum.yok{background:#eee;color:#888}
.alan{margin:6px 0}.etk{font-size:12px;color:#7a6a50;font-weight:700;display:flex;justify-content:space-between;align-items:center}
.etk button{background:#24305a;color:#fff;border:0;border-radius:6px;padding:4px 12px;cursor:pointer;font-size:13px}.etk button.ok{background:#2d7a3a}
.deger{background:#f7f4ee;border:1px solid #e3d9c4;border-radius:6px;padding:6px 8px;font-size:14px}
textarea{width:100%;box-sizing:border-box;border:1px solid #e3d9c4;border-radius:6px;background:#f7f4ee;font:13px "Segoe UI",sans-serif;padding:6px 8px}
.sil{background:#fbe3e0;color:#a32a1a;border:0;border-radius:8px;padding:7px 12px;font-weight:700;cursor:pointer}.sil:hover{background:#f6c9c3}.silindi-yazi{display:none;color:#a32a1a;font-weight:700}
.kart.silindi .sil{display:none}.kart.silindi .silindi-yazi{display:inline}
.bag{background:#e0a12a;color:#1f1a14;border:0;border-radius:10px;padding:10px 18px;font-size:16px;font-weight:800;cursor:pointer;margin-bottom:10px}.bag.bagli{background:#dcefdc;color:#2d7a3a}
.sekme{display:flex;gap:8px;margin:6px 0 10px}.sekme button{flex:1;font-size:18px;font-weight:800;padding:12px;border:0;border-radius:10px;cursor:pointer;background:#e3d9c4;color:#5a4a30}.sekme button.on{background:#24305a;color:#ffd88a}
body.s1 .kart.bitti,body.s1 .kart.silindi{display:none}body.s2 .kart:not(.bitti):not(.silindi){display:none}body.s2 .kart.bitti,body.s2 .kart.silindi{opacity:.85}.bos{display:none;color:#7a6a50;padding:10px}
.plan{font-size:13px;color:#555;margin-top:6px}.ilgili{background:#eef0fa;border-radius:6px;padding:6px 8px;font-size:13px;margin-bottom:6px}'''
JS = '''function kopyala(b){const a=b.closest('.alan'),t=a.querySelector('textarea')||a.querySelector('.deger');navigator.clipboard.writeText(t.value??t.textContent);b.textContent='Kopyalandı ✓';b.classList.add('ok');setTimeout(()=>{b.textContent='Kopyala';b.classList.remove('ok')},1500)}
function durumlar(){document.querySelectorAll('.liste').forEach(l=>{let ilk=null;l.querySelectorAll('.kart').forEach(k=>{const c=k.querySelector('input').checked;k.classList.toggle('bitti',c);k.classList.remove('siradaki');if(!c&&!ilk)ilk=k});if(ilk)ilk.classList.add('siradaki')});
const u=[...document.querySelectorAll('#uzun .kart input')],s=[...document.querySelectorAll('#short .kart input')];
document.getElementById('say').innerHTML=`Uzun videolar: <b>${u.filter(x=>x.checked).length}/${u.length}</b> yüklendi · Shorts: <b>${s.filter(x=>x.checked).length}/${s.length}</b> yüklendi · Turuncu çerçeveli kart = sıradaki`}
const vt=()=>new Promise(r=>{const q=indexedDB.open('ng',1);q.onupgradeneeded=()=>q.result.createObjectStore('h');q.onsuccess=()=>r(q.result)});
async function hAl(){const d=await vt();return new Promise(r=>{const q=d.transaction('h').objectStore('h').get('kok');q.onsuccess=()=>r(q.result);q.onerror=()=>r(null)})}
async function hKoy(h){const d=await vt();d.transaction('h','readwrite').objectStore('h').put(h,'kok')}
async function bagla(){try{if(!window.showDirectoryPicker){alert('Bu tarayıcı klasöre dokunamıyor. Sayfayı Chrome ya da Edge ile aç.');return}
const h=await showDirectoryPicker({id:'nurgecesi',mode:'readwrite'});try{await h.getDirectoryHandle('videolar')}catch(e){alert('Yanlış klasör: D: sürücüsündeki NurGecesi klasörünü seçmelisin.');return}
await hKoy(h);bagDurum(true)}catch(e){if(e.name!=='AbortError')alert('Bağlanamadı: '+e.message)}}
async function bagDurum(ok){const b=document.getElementById('bag');if(ok===undefined){const h=await hAl();ok=!!h}b.textContent=ok?'📁 Klasör bağlı ✓':'📁 Klasörü bağla (bir kere)';b.classList.toggle('bagli',ok)}
async function sil(b){const k=b.closest('.kart');
try{const h=await hAl();if(!h){alert('Önce üstteki “📁 Klasörü bağla” düğmesine bas ve NurGecesi klasörünü seç.');return}
if((await h.queryPermission({mode:'readwrite'}))!=='granted'&&(await h.requestPermission({mode:'readwrite'}))!=='granted'){alert('Klasör izni verilmedi.');return}
if(!confirm('Bu içeriğin dosyaları (video, kapak, metin) klasörden silinsin mi? Geri alınamaz.'))return;
for(const f of JSON.parse(k.dataset.f)){const [a,n]=f.split('/');try{await (await h.getDirectoryHandle(a)).removeEntry(n)}catch(e){if(e.name!=='NotFoundError')throw e}}
localStorage.setItem('ng_'+k.id,'1');localStorage.setItem('ngsil_'+k.id,'1');k.querySelector('input').checked=true;k.classList.add('silindi');durumlar()}catch(e){alert('Silinemedi: '+e.message)}}
document.addEventListener('click',e=>{const u=e.target.closest('.ust');if(!u||e.target.closest('label,button,input'))return;const k=u.closest('.kart');if(k.matches('.bitti,.silindi'))k.classList.toggle('acik')});
function sekme(n){document.body.className='s'+n;localStorage.setItem('ng_sekme',n);document.getElementById('t1').classList.toggle('on',n==1);document.getElementById('t2').classList.toggle('on',n==2);document.querySelectorAll('.liste').forEach(l=>{const g=[...l.querySelectorAll('.kart')].some(k=>getComputedStyle(k).display!=='none');let p=l.previousElementSibling;while(p){p.style.display=g?'':'none';if(p.tagName==='H2')break;p=p.previousElementSibling}l.style.display=g?'':'none'})}
function isaretle(i){localStorage.setItem('ng_'+i.closest('.kart').id,i.checked?'1':'0');durumlar();sekme(+(localStorage.getItem('ng_sekme')||1))}
document.querySelectorAll('.kart').forEach(k=>{const v=localStorage.getItem('ng_'+k.id);k.querySelector('input').checked=v===null?k.dataset.v==='1':v==='1';if(k.dataset.yok==='1'||localStorage.getItem('ngsil_'+k.id))k.classList.add('silindi')});durumlar();bagDurum();sekme(+(localStorage.getItem('ng_sekme')||1))'''
sayfa = f'''<!doctype html><html lang="tr"><meta charset="utf-8"><title>Nur Gecesi · Yayın Planı</title><style>{CSS}</style><body>
<div class="bas"><h1>Nur Gecesi · Yayın Planı</h1><div class="alt">Dosyalar D:\\NurGecesi içinde: videolar, gorseller (kapaklar), metinler. Yükleyip bitirince “Klasörden sil”e bas: dosyalar klasörden de silinir. Uzun videolar 21:00, Shorts 19:00 (uzun videodan 1 gün sonra). Yükleyince “Yükledim”i işaretle; sayfa hatırlar.</div></div>
<button id="bag" class="bag" onclick="bagla()">📁 Klasörü bağla (bir kere)</button><div class="sekme"><button id="t1" onclick="sekme(1)">📤 Yüklenecekler</button><button id="t2" onclick="sekme(2)">✅ Yüklenenler</button></div><div class="ozet" id="say"></div><div class="bos" id="bos">Bu sayfada içerik yok.</div>
<h2>Uzun videolar</h2><div class="liste" id="uzun">{''.join(kartlar)}</div>
<h2>Shorts</h2><div class="alt">Yüklerken: “İlgili video” olarak yazan uzun videoyu bağla. Kalan Shorts videolar indikçe eklenecek.</div><div class="liste" id="short">{''.join(skart)}</div>
<script>{JS}</script></body></html>'''
open(f'{D}/YAYIN_PLANI.html', 'w', encoding='utf8').write(sayfa)
print('ok', len(kartlar), len(skart))
