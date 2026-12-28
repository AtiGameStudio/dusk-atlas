# Asecko Studio — kanal planı (25 Ara 2026)

> **28 Ara 2026 kararı:** One Screw Left uzun simülasyonlarının Türkçesi buraya da gelir (haftada 2). Short'larda aynı deney iki açılışla denenir. Ayrıntı: `../VIRAL_ARGE.md`.

@aseckostudio · Türkçe · yönetim Claude'da. Kullanıcı: "AI slop olmasın, deneysel, YouTube'da olmayan, her video farklı format + tarz + içerik; tutandan devam."

## Sınırlar
- Kullanıcının KİŞİSEL hesabı: habersiz abone olma/çıkma YOK; başkasına beğeni ve yorum da yok. Kanaldaki yorumlara cevap serbest.
- Logo değişmez. Eski 33 video silinmez.
- Yapay zeka resmi/videosu, stok görüntü, yapay anlatıcı sesi yok.

## INSTAGRAM: @atigamestudio (kullanıcı 25 Ara: Asecko'nun videoları burada da paylaşılsın)
- Hesap kimliği 17841477706975152; "insta secim" dizisi 15 Aralık'taki finalle bitti. Her Short aynı saatte Reel olur: `python nurgecesi/ig.py ekle --hesap ati --tur reels --dosya x.mp4 --zaman ".." --baslik .. --metin-dosya ..` (≤25 MB; Facebook'a kopyalanmaz).
- 25 Ara: hesap Meta portföyüne eklendi; yayın, yorum, mesaj ve İZLENME izinleri tam. Tek giriş iki Instagram'ı da kapsar: SECIM kasasında `ng:token`; dizinin botu aynı anahtarın kopyasını SECIM `token` kaydından okur. Giriş yenilenirse İKİ hesabı da seç ve `token` kopyasını güncelle (`ati:token` eski ve geçersiz).
- Dizinin yorum botu "devam", "merak" gibi yorumlara dizi bağlantısı yolluyordu; yayıncı her Asecko videosu için `rk:<medya>` = asecko yazar, bot o videoda susar.
- **SADECE YENİ SERİ (kullanıcı 25 Ara):** kanalın 25 Aralık öncesi eski videoları burada paylaşılmaz; müdür videoları dahil yeni seri paylaşılır. Sırada: müdürden kaçmak 25 Ara 20:00, gel gel gel 26 Ara 18:30, müdür ve kahve 27 Ara 13:00, klasör 29 Ara 18:30, katman 1 Oca 19:00. Sonraki her yeni Short YouTube ile aynı saatte buraya da konur.
- **YORUMDAN KONU (kullanıcı 25 Ara):** her videoda "sırada ne öğretelim?" diye sor; her oturumda YouTube ve Instagram yorumlarını oku, uygun olanı yenilik kapısından geçirip takvime al, sahibine cevap yaz. Yeni özel mesaj ancak bize yazana.

## YENİLİK KAPISI (25 Ara, Bluetooth videosu bu yüzden çöpe gitti)
Kullanıcı: "1 milyon tane yapıldı bu videodan, bu mu deneysel?" Bilinen bilgiyi süslü çizmek deneysel DEĞİL. Üretimden önce:
1. Konu ezbere biliniyor mu? (Bluetooth, WiFi adı, QWERTY, Excel 1900…) → at.
2. Videonun KENDİSİ bir deney mi? Sonucu biz de önceden bilmiyoruz ya da videonun biçimi içeriğin kendisi. İkisi de değilse → at.
3. `python araclar/konu_ara.py TR|US "..."` ile fikri kısa cümleyle ara; aynı kurgu varsa → at.
4. Ses kapalı ilk 2 saniyede tuhaf bir şey görünüyor mu?
Bilgi videosu (3D baskı, dilimleyici, teknoloji, köken, tarih) aynı kapıdan geçer.

## Hat
- Sahne `iso/sahneler/as_*.js/.json` → ses `cd iso && python as_ses.py <sahne> x.wav` → `node iso/kaydet.js <sahne> --v sahneler/<sahne>.json --ses x.wav --cikti x.mp4` (FFMPEG env).
- Fizik: `asecko/fizik/` (planck; NODE_PATH ile ver).
- Yükleme `python nurgecesi/ase.py yukle|liste|tasi|kanal`, metinler `asecko/videolar.json`. Kare tablosuna BAKMADAN yükleme.

## Biçimler
| biçim | ilk video | durum |
|---|---|---|
| Fizik Oyuncular: senaryoyu oynamayı deneyerek öğrenen müdür | as_kahve | yayında |
| Paylaşılan Klasör: bütün diyalog dosya adında | as_klasor | planlı |
| Her Kare Bir Katman: video = 3D baskı | as_katman | planlı |
| **Saçma Eğitim (ana format)** | as_ofis | yayında |

## Karar kuralı
Her biçime ilk video; 7 gün sonra izlenme + izlenen yüzde. En iyi 2 biçim haftalık olur, haftada en az 1 yeni deneme sürer.

## ANA FORMAT (kullanıcı 25 Ara): "Yapay zekaya komik, saçma sapan şeyler öğreten kanal"
Sıfırdan öğrenen gerçek simülasyon: ödül, ceza, nesil, canlı grafik. Short + anlatımlı uzun. Yürümek ve sıradan av-yırtıcı gibi çok yapılmış konular yetmez; konu tuhaf, sonucu merak edilir olacak. "Basit bilinç koyduk" şakası serbest, ama hesap gerçek, sayılar uydurulmaz ve açıklamada ne yaptığımız yazar. Her videoda konu ve görüntü farklı (siyah konturlu çizim, 3B maket, başkaları).
- Teknik ders: hesap Node'da BİR KEZ çalışır, dosyaya yazılır, çizim oradan okur (`asecko/ofis_pisir.mjs`). Chrome'da yeniden hesaplanınca sonuç değişti (74 yerine 69 müdür).
- Anlatıcı: sahne json'unda `anlatim` {ses, satir[]} → `python iso/as_anlat.py <sahne> <klasör>` → süreleri `anlat`/`akis`a yaz → `as_ses.py <sahne> x.wav <klasör> [olay.json]`.

### AÇIKLAYICI OL (kullanıcı 25 Ara: "kim ne yapar, piramit nasıldır anlat, daha açıklayıcı olsun")
Kullanıcı bu formatı "çok çok beğendi". Her simülasyon videosunda, sonuçtan ÖNCE şunlar görünür:
1. Kim kim: her tür kendi isim etiketiyle tanıtılır (ne görür, ne yapar, ne yapamaz).
2. Piramit: kim kimi yer / kim kime bağlı. Birden çok tür varsa şema şart.
3. Kural: neyden puan alır, neyden kaybeder, kim elenir. "Nesil" kelimesi bir cümleyle açıklanır.
Short'ta toplam ~15 sn. Örnek: as_gel.js (`etk` etiketleri, puan kartı).

### HER SHORT'UN UZUN HALİ (kullanıcı 25 Ara, format fikri)
Sistemi merak eden uzun videodan izlesin. 8–12 dk, yatay, anlatımlı. Akış: roller ve piramit → beyin ne görüyor, ne karar veriyor → puan → ilk nesillerin rezaleti → öğrenme eğrisi → Short'ta olmayan yeni deneyler (kural değiştir, tekrar çalıştır) → sonuç. Short'un açıklamasına uzun videonun linki konur. Short'u uzatıp doldurmak yok: her uzun videoda en az iki yeni deney olur.

### GÜNCEL TAKVİM (27 Ara 13:30, aşağıdaki eski tabloyu ezer) — hepsi YT, Short'lar IG'de de
| yayın | ad | görünüm (TEKRAR KULLANMA) | sonuç |
|---|---|---|---|
| 31 Ara 19:00 | as_baklava | kuşbakışı masa, fısıldayan belgesel | son baklavayı kim yedi |
| 2 Oca 18:30 | as_cay | spor kupası yayını, MuJoCo | 825. nesil, tepsi başın üstünden |
| 5 Oca 19:00 | as_kazi | kazı kazan kartı, izleyici yarışır | tavuğa %99 "kedi" |
| 7 Oca 18:30 | as_aidat | WhatsApp grubu | kuralsız %63, liste %83, kart %60 |
| 9 Oca 18:30 | as_anne | terlik, ev kesiti | 400. nesil iki duvardan sektirme |
| 10 Oca 14:00 | as_dilkursu (UZUN 2) | 80'ler televizyon dil dersi, 2:52 | 132 yabancı çift, 26.400 denemede 0 park |
| 12 Oca 18:30 | as_kuyruk | ahşap masada kutu oyunu | kuyruk ensesine yapışmayı buldu; eski kaynakçı geri gelince 1.000/1.000 |
| 14 Oca 18:30 | as_hesap | 360x640 piksel atari dövüşü | arkadaşta ısrar 10→0 (Alman usulü), dünürde 20'ye dayandı |

15 Oca değerlendirme, 17 Oca UZUN 3 (en çok izlenen). Yorumdan görev önerisi gelirse sıradaki Short o.

**Üretim hattı:** simülasyon → `iso/sahneler/<ad>.json` `anlatim` → `as_anlat.py <ad> <klasör>` → `asecko/<konu>/pisir.py` (uzun: `gel/uzun_kur.py`, `uzun_pisir.mjs`) → `cd iso && python as_ses.py <ad> <wav> <klasör>` → `araclar/onizle.sh` → `araclar/parca_kaydet.sh ... 4` → `araclar/teslim.sh` → `videolar.json` → `ase.py yukle` (uzunda `ase.py kapak <ad> <jpg>`) → `ig.py ekle --hesap ati`.
**Dersler:** `nice` KULLANMA (Windows 8 kat yavaşlatıyor), eğitimde tamhiz. Puan hep tam 0 ise önce simülasyonu elle sına. Kayıtla aynı anda ağır eğitim çalıştırma (Chrome düşüyor). Metindeki her nesil/sayı ekrandaki sayaçla aynı mı bak. Yazı tipinde Ğ Ş İ var mı fontTools ile kontrol et (Corben, Bree Serif, Press Start 2P tam; Cooper Black, Caprasimo EKSİK). Halı pazarlığı denendi, altı eğitim altı ayrı sonuç verdi, bırakıldı.

### ESKİ TAKVİM (25 Ara)
| tarih | tür | video | roller ve piramit | puan / ceza | bilmediğimiz |
|---|---|---|---|---|---|
| 26 Ara Cmt 18:30 | Short | **Gel gel gel** (as_gel) | değnekçi görür, şoför sürer | girip duran + / çarpan − | hangi kelime ne demek olacak |
| 27 Ara Paz 19:00 ✔ yüklendi | Bu ne? | Terlik | kesitler akar, acemi yapay zeka tahmin eder | | kaçıncı karede bilinir |
| 27 Ara Paz 21:00 ✔ | Short | **Otopark, 16 kamera** | değnekçi + şoför | park + / çarpma − | kaçıncı nesilde park eder |
| 28 Ara Pzt 19:30 | Short | **Halay 2** | damat, sonra beş kişi el ele | figür + / düşme − / tekme + | halayı öğrenecek mi, kaçıncı nesilde |
| 30 Ara Çar 19:00 | **UZUN 1** | Halay deney defteri | aynı | + üç deney | ödülsüz halay, hızlı davul, omuz |
| 27 Şub'a ertelendi | Short | **Dolmuşta para uzatmak** | arka yolcu, aradakiler, şoför; para ve para üstü ters yönde | yerine ulaşan + / düşen, kaybolan − | aradakiler parayı cebine atmayı öğrenir mi |
| 31 Ara Per 19:00 | Bu ne? | Kediye benziyor | son 40 katmanda müdür kafası çıkar | | |
| **2 Oca Cmt 18:30** | Short | **Askılı tepsiyle çay** (`asecko/rl/cay_egit.py`) | yürüyen beyin + zincirli tepsi, 6 bardak | yol alan + / dökülen çay − / düşen − | kaçıncı nesilde çayı dökmeden getirir |
| sonra | Short | Klima kumandası | üşüyen, terleyen, müdür; tek kumanda | rahat sıcaklık + / yakalanan − | ortak derece mi, gizli savaş mı |
| **10 Oca Paz 14:00** | **UZUN 2** | Gel gel gel: kendi dilini uyduran ikili | aynı roller | aynı | yeni: değnekçileri takas et; 12 eğitimin sözlükleri; 2 kelimeyle park; şoför de konuşursa |
| 4 Oca Pzt 19:00 | Bu ne? | Döner | kesit döndükçe incelir | | |
| 5 Oca Sal 19:30 | Short | Son baklava | ev sahibi, misafir, çocuk | yiyen + / ilk isteyen ayıplanır − | ısrar kaç tur sürer, çocuk ne yapar |
| 7 Oca Per 18:30 | Short | Aidat piramidi | yönetici, kapıcı, ödeyen, ödemeyen; asansör ortak | çalışan asansör + / ödenen aidat − | asansörü kim ayakta tutar, kaç kaçak apartmanı batırır |
| 8 Oca Cum 19:00 | Bu ne? | 180. katmanda kaza | kedi yazıcıya çarpar | | |
| 9 Oca Cmt 18:30 | Short | BOŞ: yeni fikir gerek | | | sandalye elendi |
| sonra | uzun | Ofis: piramit nasıl çöker | çay → çalışan → müdür; yeni: çaycı, insan kaynakları | yaşayan çoğalır | yeni: zam, uzaktan çalışma, tek müdür |
| 11 Oca Pzt 19:30 | Short | Kuyruğa kaynamak | sıradaki, kaynayan, "sıra burada" diyen | erken varan + / yakalanan − | itiraz etmek öğrenilir mi |
| 12 Oca Sal 19:00 | Bu ne? | İzleyicinin nesnesi | yorumdan | | |
| 13 Oca Çar 18:30 | Short | Yorumdan seçilen görev | | | |
| 15 Oca Cum | | Değerlendirme | izlenme, izlenen yüzde, abone; en iyi 2 konu devam | | |
| **17 Oca Paz 14:00** | **UZUN 3** | O güne kadar en çok izlenen Short'un uzunu (veri yoksa Halay) | | | |

Kullanıcının en sevdikleri: gel gel gel, halay, dolmuş, ofis. Görüntü her videoda değişir: gel = halı ve oyuncak araba; ofis = mürekkep; halay, dolmuş, klima için yeni stil seç. Simülasyonun sonucu takvimdeki beklentiye uymazsa sonuç neyse o anlatılır.
**Elenenler (27 Ara, konu_ara):** sandalye icat etmek ("I Asked AI to Invent a Chair Without Showing It One", 6 saat önce), düz yürüme yarışı (Türkçede bu hafta 3 tane). Yürüme beyinleri çaycı eğitiminin başlangıcı oldu.
**Elenenler (25 Ara, konu_ara):** batıl inanç ("We Rewarded 200 AIs for Nothing", 11 gün önce; güvercin deneyi de çok), kanepeyi merdivenden çıkarmak ("I Made Two AIs Move a Couch Upstairs", 4 gün önce), kulaktan kulağa (yapılmış). Bayramda el öpme kuyruğu → Ramazan Bayramı haftasına.

### Gel gel gel nasıl üretilir
`node asecko/gel/egit.mjs 7 300 e7.json` (~35 sn) → `node asecko/gel/bak.mjs e7.json` (sınav) → `python iso/as_anlat.py as_gel an` (sesler %8 hızlandırıldı: atempo 1.08, süreler an2/as_gel.json) → `node asecko/gel/pisir.mjs e7.json olay.json an2/as_gel.json` → `cd iso && python as_ses.py as_gel gel.wav an2 olay.json` → kaydet.js, üç parça paralel (`--bas/--son`), ffmpeg concat.
Tohum 1–12, 300 nesil: 11'i park etmeyi öğrendi, 12 sözlüğün hiçbiri aynı değil. Videodaki 7 numara: 1000 denemede %90,6 park; Türkçe bilen şoförle 1000'de 0 hareket.

### Halay nasıl üretilir
`node asecko/halay/dene.mjs 2 160 h2.json` (~40 sn; eğitim + tempo sınavı) → `tara.mjs h2.json` (150 denemelik sınav) → `python iso/as_anlat.py as_halay ha` → `node asecko/halay/pisir.mjs h2.json ha/as_halay.json holay.json` → `cd iso && python as_ses.py as_halay halay.wav ha holay.json` → kaydet.js üç parça paralel.
Ders: 30 denemelik ölçüm yanılttı (halaybaşı %3 çıktı, 150 denemede %23). Videoya girecek her oran en az 150 denemeyle ölçülür. Üç uzun eğitimde de çocuk en az, dayı ilk ikide.
Stil: kanaviçe (`as_halay.js` içindeki `dik()`), başka videoda tekrar kullanma.

### Halay 2 (27 Ara, gerçek öğrenme) nasıl üretilir
`asecko/rl/halay_egit.py` PPO. Sıra: tek kişi 367 nesil (`TEKME=0`) → `TEKME=1` 125 nesil (tekme ödülü; yalnız sol ayak kalktı) → tekme ödülü genişletildi 310 nesil (iki ayak 34–35 cm, 48/48 ayakta) → beşli zincir (`5`, el ele). Ölçümler: `halay_kos.py`, `halay_deney.py` (hızlı davul, omuz).
Kurnazlık: ilk beyin düşmemeyi ayağını kaldırmayarak öğrenmişti (en fazla 7 cm). Ödülde neyi ayrıca ölçmezsen onu atlar; her eğitimden sonra hareketin kendisini ölç.
Çizim: `halay_video.py <senaryo> tek.pt zincir.pt <anlatım> t2=.. t3=..` → `as_ses.py` → `araclar/parca_kaydet.sh`. Short = sokak düğünü (`as_dugun.js`); uzun = deney defteri (`cfg.defter`). İki stil de başka videoda tekrar kullanılmaz.

DERS (27 Ara): MuJoCo'da qpos sırası gövde ağacına göredir (bel, kollar, bacaklar), `EKLEM` sırası değil. `halay_egit.py` referans eklem açılarını yanlış eklemle karşılaştırıyor; damat figürü ayak ve gövde ödülünden öğrendi. Ayakta kalma ve ayak yüksekliği doğrudan fizikten ölçüldüğü için videolardaki sayılar geçerli. Yeni halay eğitiminde `cay_egit.QS` sıralamasını kullan.

### Dolmuş nasıl üretildi (26 Ara)
`node asecko/dolmus/tara.mjs 1 24` (24 eğitim) → `python iso/as_anlat.py as_dolmus do` → `node asecko/dolmus/pisir.mjs do/as_dolmus.json olay.json` → `cd iso && python as_ses.py as_dolmus x.wav do olay.json` → kaydet.js beş parça paralel (~40 sn).
İki kalabalık birlikte öğrenir (çalan ve suçlayan). Sonuç: 13. eğitimde 1. nesil %93 cebe, 400. nesil %32 ve %99,9'u çukurda, asfaltta %0,1. 24 eğitimin 14'ünde hırsızlık çukura saklandı, 2 numaralıda herkes çaldı ve düzen çöktü (uzun video için iyi malzeme).
Stil: uçak emniyet kartı (`as_dolmus.js`), başka videoda tekrar kullanma. Uzun hali için yeni deney fikri: arkadaki parayı kimin aldığını da görse; şoför de para üstünü eksik verebilse.

## İKİNCİ SERİ: "Bu ne? Tahmin et" (kullanıcı as_katman'ı çok beğendi; komikleşsin)
Kurgu: kesitler akar, ekrandaki acemi yapay zeka yüksek güvenle saçma tahmin yapar ("%97 iki lahmacun"), son katmanlarda her şey değişir, sonra kareler üst üste konur. Nesne hep bizden: kimsenin baskısını almayacağı şeyler. İzleyici "kaçıncı karede bildin" yazar.
Tarihler yukarıdaki takvimde. Terliğin sonunda anne eli çıkar; kaza videosunda müdür 180. katmanda ikiye kayar.
Tahminler şaka olarak yazılırsa açıklamada "tahminleri biz yazdık" de; gerçek sınıflandırıcı eğitilirse onu söyle.

### Yedek fikirler
28 karelik film, kendini bozan video, tersten izle, her 5 sn'de bir harf ölür, yanlış dilimleyici ayarını bul, desteksiz baskı.
Elenen: Bluetooth adı (ezbere biliniyor), duvar mı dolgu mu (çok yapılmış), Excel 1900 (yapılmış).
Her fikir üretimden önce yenilik kapısından yeniden geçer.
