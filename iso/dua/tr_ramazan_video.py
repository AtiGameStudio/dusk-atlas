"""Nur Gecesi Ramazan serisi: iso/tilavet/r0N.json + sahne + yt -> iso/videolar/<ad>.json
python iso/dua/tr_ramazan_video.py r01"""
import json, sys

ORTAK = "\n\nAyet ve hadislerin anlamı sade bir Türkçeyle, kaynağıyla verilmiştir. Anlatım yapay zekâ sesiyle seslendirilmiştir. Tilavet yoktur. Kişiler tasvir edilmemiştir.\n\nHayırlı geceler."
V = {
 'r01': dict(ad='r01_ramazan_dualari', sahne='ramazan', ortam='gece',
   faz={"Bir Ramazan günü": "gece", "Hilal görününce": "aksam", "Sahurun bereketi": "sahur", "Niyet": "seher", "Dilin orucu": "gunduz", "Ben çok yakınım": "ikindi", "İftar vakti": "iftar", "Fenerler yanınca": "fener", "Her gece için bir dua": "son"},
   thumb={"hazir": True, "t": 100, "yazi": [{"m": "RAMAZAN DUALARI", "b": 88, "y": 296}, {"m": "sahurdan iftara, her vaktin duası", "b": 44, "y": 362, "k": 1, "w": 400}, {"m": "HİLAL  ·  SAHUR  ·  İFTAR  ·  GECE", "b": 34, "y": 658, "w": 600, "renk": "#ffd48a"}]},
   title="Ramazan Duaları: Sahurdan İftara Her Vaktin Duası | Peygamberimiz İftarda Ne Derdi?",
   giris="Hilalden teravihe bir Ramazan günü: hilal duası, sahurun bereketi, duaların yükseldiği saat, iftar duası ve sofrasını açana edilen dua. Eski bir şehrin damlarında, ışık geceden seher vaktine, oradan gün batımına değişirken yavaşça anlatılır.",
   kay="Kaynaklar: Tirmizî 3451 (hilal) · Bakara 185, 186, 201 · Buhârî 1923, Müslim 1095 (sahur) · Buhârî 1145 (gecenin son üçte biri) · Buhârî 1901 (Ramazan orucu) · Buhârî 1904 (oruçluyum) · Ebû Dâvûd 2356, 2357 (iftar) · Ebû Dâvûd 3854, Tirmizî 807 (iftar verene) · Buhârî 6 (cömertlik) · Buhârî 6389 (en çok ettiği dua)",
   tags=["ramazan duaları", "iftar duası", "sahur duası", "oruç duası", "iftar duası türkçe", "ramazan 2027", "hilal duası", "peygamberimizin iftar duası", "niyet duası", "uyumadan önce dinle", "ramazan", "nur gecesi"],
   hash="#ramazan #iftarduası #dua"),
 'r02': dict(ad='r02_kadir_gecesi', sahne='kadir', ortam='sessiz',
   thumb={"hazir": True, "t": 130, "yazi": [{"m": "KADİR", "b": 150, "y": 300}, {"m": "GECESİ", "b": 128, "y": 420}, {"m": "bu gecenin duası", "b": 48, "y": 490, "k": 1, "w": 400}]},
   title="Kadir Gecesi Duası ve Hikâyesi | Bin Aydan Hayırlı Gece Neden Gizlendi? · Uyumadan Önce",
   giris="Kadir gecesinin yanında biraz oturuyoruz: Kadir Suresi'nin anlamı, Hira'daki ilk kelime, tarihin neden gizlendiği ve Âişe annemize öğretilen kısacık dua. Bir pencerenin önünde, yumuşak bir fecre kadar.",
   kay="Kaynaklar: Kadir Suresi 1-5 · Buhârî 3 (ilk vahiy) · Buhârî 2023 (tarihin kaldırılması) · Buhârî 2017 (son on günün tek geceleri) · Buhârî 2024 (son on gün) · Buhârî 1901 · Tirmizî 3513 (Kadir gecesi duası) · Zümer 53 · Buhârî 6406 (iki söz) · Müslim 762 (sabahın işareti)",
   tags=["kadir gecesi", "kadir gecesi duası", "allahümme inneke afüvvün", "kadir suresi anlamı", "kadir gecesi ne zaman", "ramazan son on gün", "bin aydan hayırlı gece", "ramazan 2027", "hira mağarası", "uyumadan önce dinle", "dini hikayeler", "nur gecesi"],
   hash="#kadirgecesi #ramazan #dua"),
}


def zt(s): s = int(s); return f"{s // 60:02d}:{s % 60:02d}"


k = sys.argv[1]; C = V[k]; T = json.load(open(f'iso/tilavet/{k}.json', encoding='utf-8'))
bol, gor = [], {}
for t0, t1, et, _ in T['altyazi']:
    if et not in gor: gor[et] = t0; bol.append((t0, et))
bol[0] = (0, bol[0][1])
desc = C['giris'] + "\n\n" + "\n".join(f"{zt(t)} {e}" for t, e in bol) + "\n\n" + C['kay'] + ORTAK + "\n" + C['hash']
assert len(C['title']) <= 100, len(C['title'])
v = {"sahne": C['sahne'], "buyut": "yumusak", "fps": 24, "altyazi": False, "ortam": C['ortam'], "sure": T['sure'], "thumb": C['thumb'], "dil": "tr"}
if 'faz' in C:
    assert all(e in gor for e in C['faz']), [e for e in C['faz'] if e not in gor]
    v['fazlar'] = sorted([[0 if e == bol[0][1] else round(gor[e], 1), f] for e, f in C['faz'].items()])
if k == 'r02':
    son = gor['Fecre kadar']; v['safak'] = [round(son - 6, 1), round(T['sure'] - 28, 1)]
    v['magara'] = [round(gor['İlk kelime'] + 8, 1), round(gor['Tarihi neden bilmiyoruz'], 1)]
v['tilavet'] = T
v['yt'] = {"dil": "tr", "title": C['title'], "description": desc, "tags": C['tags']}
json.dump(v, open(f"iso/videolar/{C['ad']}.json", 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(C['ad'], round(T['sure'] / 60, 1), 'dk,', len(bol), 'bölüm,', len(C['title']), 'karakter başlık', v.get('fazlar') or v.get('safak'))
