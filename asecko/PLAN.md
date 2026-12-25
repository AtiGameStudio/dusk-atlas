# Asecko Studio — kanal planı (25 Ara 2026)

@aseckostudio · Türkçe · yönetim Claude'da. Kullanıcı: "AI slop olmasın, deneysel, YouTube'da olmayan, her video farklı format + tarz + içerik; tutandan devam."

## Sınırlar
- Kullanıcının KİŞİSEL hesabı: habersiz abone olma/çıkma YOK; başkasına beğeni ve yorum da yok. Kanaldaki yorumlara cevap serbest.
- Logo değişmez. Eski 33 video silinmez.
- Yapay zeka resmi/videosu, stok görüntü, yapay anlatıcı sesi yok.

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

### Short fikirleri (sıra = takvim; 26 Ara'dan sonrası ÜRETİLMEDİ)
25 Ara müdürden kaçmak (as_ofis) · 28 Ara batıl inanç: ödülü rastgele ver, kendi kendine tören uydursun · **26 Ara (SIRADAKİ İŞ, yeni sohbet buradan)** "gel gel gel": biri görüyor, biri sürüyor, park için ortak dil uydurmaları gerek · 30 Ara halay: el ele tutuşan gevşek bedenler aynı adıma girer mi · 1 Oca dolmuşta para uzatmak · 3 Oca kanepeyi merdivenden çıkarmak · 5 Oca son baklava: "yok sen ye" ısrar oyunu · 7 Oca bayramda el öpme kuyruğu · 9 Oca sandalye icat etmek (`asecko/fizik/sandalye.js`, test zorlaşacak) · 11 Oca kuyruğa kaynamak · 13 Oca yorumdan seçilen saçma görev · 15 Oca değerlendirme.

Kullanıcının en çok beğendikleri (25 Ara): gel gel gel, halay, dolmuşta para uzatmak. Bunlara özen göster.

### Uzun, anlatımlı (8–12 dk; acil değil)
1. İki yapay zeka park etmeyi öğreniyor ve kendi dillerini uyduruyor. 2. Ofis 2: çaycı, insan kaynakları ve zam eklenirse şirket yaşar mı. 3. Kanepeyi üçüncü kata çıkaran yapay zeka. 4. Bin nesil halay.

## İKİNCİ SERİ: "Bu ne? Tahmin et" (kullanıcı as_katman'ı çok beğendi; komikleşsin)
Kurgu: kesitler akar, ekrandaki acemi yapay zeka yüksek güvenle saçma tahmin yapar ("%97 iki lahmacun"), son katmanlarda her şey değişir, sonra kareler üst üste konur. Nesne hep bizden: kimsenin baskısını almayacağı şeyler. İzleyici "kaçıncı karede bildin" yazar.
27 Ara terlik (sonunda anne eli çıkar) · 31 Ara kediye benziyor, son 40 katmanda müdür kafası · 4 Oca döner (kesit döndükçe incelir) · 8 Oca 180. katmanda kedi yazıcıya çarpar, müdür ikiye kayar · 12 Oca izleyicinin istediği nesne.
Tahminler şaka olarak yazılırsa açıklamada "tahminleri biz yazdık" de; gerçek sınıflandırıcı eğitilirse onu söyle.

### Yedek fikirler
28 karelik film, kendini bozan video, tersten izle, her 5 sn'de bir harf ölür, yanlış dilimleyici ayarını bul, desteksiz baskı.
Elenen: Bluetooth adı (ezbere biliniyor), duvar mı dolgu mu (çok yapılmış), Excel 1900 (yapılmış).
Her fikir üretimden önce yenilik kapısından yeniden geçer.
