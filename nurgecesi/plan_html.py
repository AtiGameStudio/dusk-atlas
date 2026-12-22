"""Nur Gecesi yayın planı (HTML): D:\\NurGecesi\\YAYIN_PLANI.html
python nurgecesi/plan_html.py [--bekle kod1,kod2]   (bekle: yeni hali bulutta olan, henüz yüklenmemeli)
Kartlar: tarih/saat, kapak, dosya adı, başlık/açıklama/etiket kopyala, "Yükledim" işareti (tarayıcıda saklanır)."""
import json, os, sys, base64, io, html, glob
from PIL import Image

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ISO = KOK + '/iso'; D = 'D:/NurGecesi'
bekle = set(sys.argv[sys.argv.index('--bekle') + 1].split(',')) if '--bekle' in sys.argv else set()

UZUN = [  # no, kod, tarih, gün, kısa ad, varsayılan yüklendi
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


def kart(id_, no, tar, gun, saat, dosya, kapak, baslik, acik, etiket, durum, varsayilan, ek=''):
    e = html.escape
    alan = lambda ad, deger, cok=False: (f'<div class="alan"><div class="etk">{ad}<button onclick="kopyala(this)">Kopyala</button></div>'
                                         + (f'<textarea readonly rows="6">{e(deger)}</textarea>' if cok else f'<div class="deger">{e(deger)}</div>') + '</div>')
    return f'''<div class="kart" id="{id_}" data-v="{varsayilan}">
<div class="ust"><div class="no">{no}</div><div class="tarih"><b>{tar} {yil(tar)}</b> {gun} · <b class="saat">{saat}</b></div>
<label class="isaret"><input type="checkbox" onchange="isaretle(this)"> Yükledim</label></div>
<div class="govde"><img src="{kapak}"><div class="bilgi">
<div class="dosya">📁 {e(dosya)} <span class="durum {durum[0]}">{durum[1]}</span></div>{ek}
{alan('Başlık', baslik)}{alan('Açıklama', acik, True)}{alan('Etiketler', etiket)}
<div class="plan">Planla → <b>{tar} {yil(tar)}, saat {saat}</b> · Kapak: aynı adlı <b>.jpg</b> · Kitle: çocuklar için yapılmamış</div>
</div></div></div>'''


kartlar = []
for no, kod, tar, gun, kisa, v in UZUN:
    ad = uzun_ad(no, tar, kisa); tp = f'{D}/{ad}.txt'; jp = f'{D}/{ad}.jpg'
    if os.path.exists(tp): b, a, t = txt_oku(tp)
    else:
        y = json.load(open(f'{ISO}/videolar/{kod}.json', encoding='utf8'))['yt']; b, a, t = y['title'], y['description'], ', '.join(y['tags'])
    kp = jp if os.path.exists(jp) else (glob.glob(f'C:/Users/ASUS/AppData/Local/Temp/claude/s/846102888150/scratchpad/plan/{kod}/*.png') or [None])[0]
    kapak = resim(kp) if kp else ''
    if v: durum = ('ok', 'yüklendi')
    elif kod in bekle: durum = ('bek', 'yeni hali iniyor, henüz YÜKLEME')
    elif os.path.exists(f'{D}/{ad}.mp4'): durum = ('ok', 'klasörde hazır')
    else: durum = ('bek', 'henüz inmedi')
    kartlar.append(kart(f'u{no}', no, tar, gun, '21:00', ad + '.mp4', kapak, b, a, t, durum, v))

skart = []
for pj in sorted(glob.glob(f'{ISO}/nur_shorts/*.json')):
    for s in json.load(open(pj, encoding='utf8')):
        no = int(s['ad'][1:3]); i = no - 1; uz = UZUN[i]
        ad = f"S{no:02d} - {SHORT_TARIH[i]} - Short"; mp = f'{D}/{ad}.mp4'
        uzun_baslik = json.load(open(f'{ISO}/videolar/{s["kaynak"]}.json', encoding='utf8'))['yt']['title']
        acik = s['description'] + f"\n\nTamamı kanalda: {uzun_baslik}\n\n#shorts"
        kp = f'{D}/{uzun_ad(uz[0], uz[2], uz[4])}.jpg'
        ek = f'<div class="ilgili">İlgili video olarak bağla → <b>{uz[0]:02d} · {html.escape(uzun_baslik)}</b></div>'
        durum = ('ok', 'klasörde hazır') if os.path.exists(mp) else ('bek', 'henüz inmedi')
        skart.append(kart(f's{no}', 'S' + str(no), SHORT_TARIH[i], SHORT_GUN[i], '19:00', ad + '.mp4', resim(kp, 180) if os.path.exists(kp) else '', s['title'], acik, ', '.join(s['tags']), durum, 0, ek))

CSS = '''body{font-family:"Segoe UI",system-ui,sans-serif;background:#f4efe4 radial-gradient(circle at 50% -200px,#e9dcc0,#f4efe4 700px);color:#1f1a14;margin:0 auto;padding:0 28px 40px;max-width:1100px}
.bas{background:linear-gradient(135deg,#0f1838,#24305a 60%,#3a2f5a);color:#f6e7c2;margin:0 -28px 16px;padding:26px 28px 20px;border-radius:0 0 18px 18px;position:relative;overflow:hidden}
.bas h1{color:#ffd88a;font-family:Georgia,serif;font-size:34px}.bas .alt{color:#d9cfe9}.bas:after{content:'☾ ✦ ✧ ✦';position:absolute;right:30px;top:18px;font-size:40px;color:rgba(255,216,138,.35);letter-spacing:8px}
h1{color:#24305a;margin:0}.alt{color:#7a6a50;margin:4px 0 14px}h2{color:#24305a;margin:26px 0 8px;border-bottom:2px solid #d8c9a8;padding-bottom:4px}
.ozet{background:#24305a;color:#fff;border-radius:10px;padding:12px 16px;font-size:17px;margin-bottom:10px}.ozet b{color:#ffd88a}
.kart{background:#fff;border-radius:10px;margin:12px 0;box-shadow:0 1px 4px rgba(0,0,0,.12);overflow:hidden}
.kart.bitti{opacity:.45}.kart.bitti .govde{display:none}.kart.siradaki{outline:3px solid #e0a12a}
.ust{display:flex;align-items:center;gap:14px;padding:10px 14px;background:#faf6ec}.no{font-size:26px;font-weight:800;color:#b88a3a;min-width:46px}
.tarih{flex:1;font-size:16px}.saat{color:#24305a}.isaret{font-size:16px;font-weight:700;cursor:pointer;background:#e9f3ea;padding:6px 12px;border-radius:8px}
.isaret input{transform:scale(1.5);margin-right:6px}.govde{display:flex;gap:16px;padding:12px 14px}.govde img{width:320px;height:auto;border-radius:6px;align-self:flex-start}
.bilgi{flex:1;min-width:0}.dosya{font-weight:700;color:#24305a;margin-bottom:8px}.durum{font-size:12px;padding:2px 8px;border-radius:10px;margin-left:6px}
.durum.ok{background:#dcefdc;color:#2d7a3a}.durum.bek{background:#fbe6c4;color:#9a5a00}
.alan{margin:6px 0}.etk{font-size:12px;color:#7a6a50;font-weight:700;display:flex;justify-content:space-between;align-items:center}
.etk button{background:#24305a;color:#fff;border:0;border-radius:6px;padding:4px 12px;cursor:pointer;font-size:13px}.etk button.ok{background:#2d7a3a}
.deger{background:#f7f4ee;border:1px solid #e3d9c4;border-radius:6px;padding:6px 8px;font-size:14px}
textarea{width:100%;box-sizing:border-box;border:1px solid #e3d9c4;border-radius:6px;background:#f7f4ee;font:13px "Segoe UI",sans-serif;padding:6px 8px}
.plan{font-size:13px;color:#555;margin-top:6px}.ilgili{background:#eef0fa;border-radius:6px;padding:6px 8px;font-size:13px;margin-bottom:6px}'''
JS = '''function kopyala(b){const a=b.closest('.alan'),t=a.querySelector('textarea')||a.querySelector('.deger');navigator.clipboard.writeText(t.value??t.textContent);b.textContent='Kopyalandı ✓';b.classList.add('ok');setTimeout(()=>{b.textContent='Kopyala';b.classList.remove('ok')},1500)}
function durumlar(){document.querySelectorAll('.liste').forEach(l=>{let ilk=null;l.querySelectorAll('.kart').forEach(k=>{const c=k.querySelector('input').checked;k.classList.toggle('bitti',c);k.classList.remove('siradaki');if(!c&&!ilk)ilk=k});if(ilk)ilk.classList.add('siradaki')});
const u=[...document.querySelectorAll('#uzun .kart input')],s=[...document.querySelectorAll('#short .kart input')];
document.getElementById('say').innerHTML=`Uzun videolar: <b>${u.filter(x=>x.checked).length}/${u.length}</b> yüklendi · Shorts: <b>${s.filter(x=>x.checked).length}/${s.length}</b> yüklendi · Turuncu çerçeveli kart = sıradaki`}
function isaretle(i){localStorage.setItem('ng_'+i.closest('.kart').id,i.checked?'1':'0');durumlar()}
document.querySelectorAll('.kart').forEach(k=>{const v=localStorage.getItem('ng_'+k.id);k.querySelector('input').checked=v===null?k.dataset.v==='1':v==='1'});durumlar()'''
sayfa = f'''<!doctype html><html lang="tr"><meta charset="utf-8"><title>Nur Gecesi · Yayın Planı</title><style>{CSS}</style><body>
<div class="bas"><h1>Nur Gecesi · Yayın Planı</h1><div class="alt">Videolar D:\\NurGecesi klasöründe. Uzun videolar 21:00, Shorts 19:00 (uzun videodan 1 gün sonra). Yükleyince “Yükledim”i işaretle; sayfa hatırlar.</div></div>
<div class="ozet" id="say"></div>
<h2>Uzun videolar</h2><div class="liste" id="uzun">{''.join(kartlar)}</div>
<h2>Shorts</h2><div class="alt">Yüklerken: “İlgili video” olarak yazan uzun videoyu bağla. Kalan Shorts videolar indikçe eklenecek.</div><div class="liste" id="short">{''.join(skart)}</div>
<script>{JS}</script></body></html>'''
open(f'{D}/YAYIN_PLANI.html', 'w', encoding='utf8').write(sayfa)
print('ok', len(kartlar), len(skart))
