# One Screw Left / Dört Vida — kanal planı (25 Ara 2026)

> **28 Ara 2026 kararı:** ana iş artık haftada 2 uzun (8–12 dk) İngilizce yapay zekâ simülasyonu. Gerçek öğrenme, tek kural değişince kırılma, kırmızı vida yine saklı. Aşağıdaki Short kuralları geçerli. Ayrıntı: `../VIRAL_ARGE.md` "Gelir yolu".

Dil: İngilizce ana; başlık/açıklama + ses Türkçe ek. Durum: kullanıcı anlatım istedi, ilk 3 deneme onay bekliyor.

## Değişmeyen (bizi tanıtan) şeyler
- Olay elle tutulur bir maketin üstünde geçer: tahta, metal, toprak, su. Yapay zeka resmi, stok görüntü, yapay yüz yok.
- Ses önde: her malzemenin sesi var. Konuşma yalnız gerektiğinde.
- Her videoda bir yere saklı tek kırmızı vida (izleyici arar).
- Gerçek olay, en az 2 kaynak; kaynaklar açıklamada. Kaynaklar çelişiyorsa söyle.

## Görüntü dili (25 Ara, kullanıcının iki isteği)
- "Alex Vede gibi dış kontur" + "ortamlar anime gibi, karakterler değil". Kopya yok; ilke alınır: kopan/kalınlaşan mürekkep çizgisi, tek parça gölge lekesi, 2–3 renk, kuru fırça tarama; boyanmış kümülüs gökyüzü, yanan pencere, ışık huzmesi.
- Çizgi ve tarama TİTREMEZ (kullanıcı 25 Ara): desen modele yapışık, saniyede yeniden çizim yok, mum/ışık titremesi en az.
- Figürler yüzsüz torna tahtası kalır. Yazılar fırça lekesi üstünde; altın çerçeveli kutu yok.
- Her video kendi paletini alır: göl = turkuaz + toprak, Türk = bordo + mum, bira = mor akşam + kehribar.
- Kod: `iso/sahneler/osl_kit.js` (`kur0({cizgi:{murek,golge,isik,ton,esik,kalin,tara}})`, `gokyuzu(S, renkler, tohum)`, `levhalar`), sahneler `osl_gol|osl_turk|osl_bira.js`, ses `python iso/osl_ses.py <sahne> x.wav`. Video yerelde ~5 dk: `node iso/kaydet.js osl_gol --v sahneler/osl_gol.json --ses x.wav --cikti x.mp4` (FFMPEG env). Yuvarlak parçalar en az 56 dilim olmalı, yoksa çizgi tel kafes çıkarır.

- Shorts güvenli alanı (kullanıcı 25 Ara): yazı alttaki %25'e ve sağdaki ~140 px'e girmez; `levhalar` bunu kendisi yapar. Sahne yazının altında kalıyorsa `kur0({kay:.11})` ile görüntüyü yukarı al.

## Ses ve tempo (25 Ara)
- Kullanıcı stili çok beğendi; titremeyi, sessizliği ve yavaşlığı eleştirdi. Süre 35–41 sn; `osl_X.json` içindeki `zaman` [[sahne, video]] hem görüntüyü hem sesi hızlandırır, `anlat` = anlatıcı cümlelerinin başlangıç saniyeleri.
- Anlatıcı: `python iso/osl_anlat.py <sahne> <klasör>` (tek TTS çağrısı, whisper ile kesilir). Göl bilerek konuşmasız: hangisi tutuyor karşılaştır.
- Efektler `iso/osl_sesler/` (CC0 Freesound kayıtları + Earshot; kaynak.json). Yeni ses: `araclar/ses_bul.py` (Openverse, sadece CC0, anahtarsız günlük sınır var; 429 gelirse ertesi gün) ya da `earshot make "..."` (`%APPDATA%/uv/tools/earshot/Scripts/earshot.exe`, iş PC'sinde kurulu). Claude duyamaz: seçimi `araclar/ses_sec.py`, karışım kontrolünü Earshot `match` + whisper ile yap. ffmpeg PATH'te olmalı.

## Değişen: anlatım biçimi (aynı biçim art arda gelmez)
1. TEK KESİT: kesintisiz tek çekim, konuşma yok, ekranda saat. → Lake Peigneur 1980
2. NEREDE SAKLI?: izleyici tahmin eder, dolap kapak kapak açılır. → Mekanik Türk (satranç makinesi)
3. GERİYE DOĞRU: felaketten başlar, geri sara sara tek küçük sebebe iner. → Londra bira seli 1814
4. EŞYA ANLATIR: olayı orada duran eşya anlatır (kurgu anlatıcı olduğu belli). → Mona Lisa 1911, boş kalan duvar
5. SADECE EVRAK: masa üstünde belge, mühür, daktilo. → Eyfel Kulesi'ni satan adam
6. SADECE SES/MORS: karanlık ekran, telgraf ışığı. → Halifax 1917, Vince Coleman
7. DİKEY ŞEHİR: katman katman aşağı inen tek gün. → Derinkuyu
8. SEN OLSAN: elde 4 eşya, tek çıkış. → Colditz planörü (sahte duvar ayrıntısı kaynakla doğrulanacak)

## Yön (kullanıcı 25 Ara): deneysel ve etkileşimli
- Kullanıcı: "dümdüz hikâye anlatan reels olmasın, algoritmaya uysun". 10 Ocak'a kadarki 22 videonun yaklaşık yarısı hikâye. YENİ düz hikâye videosu yapma; yenisi oyun, tahmin, yanılsama, fizik deneyi, simülasyon olsun.
- 1 Ocak'ta bak: ortalama izlenen yüzde ve kaydırıp geçme oranı. Etkileşimli (göz, kulak, penaltı, trafik, lig) ile hikâyeyi karşılaştır, tutanı çoğalt.
- Yapılan biçimler: örgü ses yanılsaması, piksel penaltı oyunu, sohbet ekranı, mantar ağı, trafik halkası, kuş gözü, virgül davası, yer altı kesiti, yaprak tabela, evrak, fizik ligi.

## Tahta Adamlar Ligi (1. sezon bitti)
- Fizik: `node dortvida/arac/lig_fizik.mjs <bölüm> <cannon-es.js yolu> --yaz` → `iso/sahneler/osl_lig<b>_iz.json`. Sonuç beğenilmedi diye yeniden çekilmez; metin sonuçtan sonra yazılır. Metinler `dortvida/arac/metin_lig.py`.
- Deprem: Varnish. Yıkım topu: Oak FC. Köprü: Loose Nails. Kupa: Glue Club 20 puan (bölüm kazanmadan); Loose Nails ve Varnish 17.
- 2. sezon parkuru 3. bölümün yorumlarından seçilecek (videoda söz verildi).

## Türkçe ses ve altyazı
- Konuşmalı video: `osl_anlat.py <sahne> <klasör> tr` → `dv_ses.py|osl_ses.py` → m4a. API ses parçası kabul etmiyor, Studio'dan: video → Diller → Türkçe → Ses Ekle → dosya → Yayınla → **Güncelle** (basılmazsa hiçbir şey kaydedilmez). Satırda sayfa yenilenince "Yayınlandı" yazmalı.
- Konuşmasız video: `python nurgecesi/dv.py altyazi <ad> <srt>`.
- `dortvida/arac/metin_ekle.py` yeniden çalıştırılırsa yayın tarihlerini eski hâline döndürür; çalıştırma.

## Karar kuralı
İlk 8 video 8 ayrı biçim. Her biçime en az 2 şans. Bakılan: ilk 30 sn'de kalan, ortalama izlenen yüzde, tıklama oranı, abone. En iyi 2–3 biçim sürer, her 4 videodan 1'i yeni deneme kalır.

## Düzenli görev: konu araştırması (her oturum + "ne durumdayız" sorulunca)
1. `python araclar/konu_ara.py US "..."` ile en az 10 yeni arama (kaçış/soygun dışına da çık).
2. Tutan ama hep aynı anlatılmış konu + bizim biçimimizle ilk kez gösterilecek açı ara.
3. En az 3 yeni konu, 1 yeni anlatım biçimi, 1 elenen konu (sebebiyle) aşağıya yaz.
4. Kullanıcıya sonucu AÇIK anlat: ne buldum, neden, nasıl yapacağız.

## Araştırma günlüğü
### 25 Ara 2026 (YouTube araması, en çok izlenen sonuç)
- Lake Peigneur 6,9M; Short 19M. Kesit için en uygun konu.
- Mekanik Türk 8,6M. Londra bira seli Short 8,3M. Mona Lisa 4,9M; Short 18M. Eyfel satışı 1,4M; Short 2,8M. Derinkuyu 11M.
- Colditz planörü 90B, ortadaki 9B: ilgi düşük, ilk video olmaz.
- Halifax telgrafçısı: 1 dk'lık film 828B, diğerleri çok az. Boş alan ama ilgi belirsiz.
- Elenen: Alcatraz, Emu Savaşı (çok yapılmış, bizim ekleyeceğimiz şey yok).

### 25 Ara 2026, 2. tur (13 arama) — "izlerim ama abone olmam" sorusu
Kullanıcının itirazı: tek seferlik hikâye izlenir ama abone getirmez. Abone = "sıradakini merak ediyorum" sebebi. Aranan: devamı olan, dili olmayan, sonucu önceden bilinmeyen biçimler.
- Bilye ligi: Jelle's Marble League 2019 elemeleri 14,6M; Riley Marbles lig videosu 5,8M, diğerleri 0,8–2,2M. Ülke bilye yarışı ortanca 298B, tepe 15,6M. AMA sıradan "marble race league season" ortanca 1,4B: takımı/karakteri olmayan bilye tutmuyor.
- Felaket benzetimi: "Simulating the Apocalypse for 100 Days" 19,5M; malzemeler 10 depremde 8,6M; BeamNG seli 7–25M; "100 Years to Prepare for Zombies" 9 günde 991B.
- Kendi başına yaşayan dünya: 1000 yapay zekâ Minecraft'ta 6,4M; "Every Country Restarted as 1 Dot" 3 günde 183B.
- YENİ BİÇİM ADAYI (öneri, kullanıcı onayı BEKLİYOR): **Tahta Adamlar Ligi**. Aynı mürekkepli maket dünyası, renkli/adlı 8 tahta takım, her bölüm başka parkur (sel, çöken köprü, deprem, dev top). Sonuç gerçek fizik hesabından çıkar, senaryo yok. Puan tablosu bölümden bölüme taşınır, sonraki parkuru yorumlar seçer. Gerçek hikâyeler aynı dünyada ara sıra özel bölüm olur.
- Yeni konular: selde ayakta kalan ev (saman/tahta/taş), depremde 5 yapı, tek vida sökülünce çöken köprü.
- Elenen: köprü tasarım testi (tek başına çok az izleniyor), "her abone kasabaya taşınır" (çok az), sıradan bilye yarışı.

### 25 Ara 2026, 3. tur (10 arama) — oyun, yanılsama, simülasyon
**KULLANICI ONAYLADI (25 Ara): göz yanılsaması, sesinden bil, seviye seviye zorlaşan test ve benzerleri. İlerleyen videolarda yapılacak.**
- Yanılsama en güçlü alan: "optical illusion you can't unsee" ortanca 2,2M, bir Short 1 ayda 17M; "Stare at the dot" 7,6M; 13 seviyeli yanılsama testi 3 ayda 3,2M.
- Ses tahmini: ortanca 316B; "arabayı hızlanma sesinden bil" 3,4M.
- Öğrenen yapay zeka hâlâ büyüyor: Code Bullet'ın uçan arabası 3 günde 2,4M. Asecko'nun halay, dolmuş, klima fikirlerinin aynısı ilk sonuçlarda yok.
- YENİ KONULAR (yenilik araması üretimden önce ayrıca yapılacak): (1) 15 sn akan suya bak, sonra duran duvar akıyor gibi görünsün; (2) sen bakarken sahnede 7 şey yavaşça değişir, sonda geri sarılıp gösterilir; (3) karanlık ekran, düşen eşyayı sesinden bil.
- YENİ BİÇİM: seviye seviye zorlaşan tek test (Short 5 seviye, uzun hali 13+).
- Elenen: "kim kazanır" top arenası (Short'lar 1–6B izlenme, çok benzeri var).

### 26 Ara 2026 (6 arama)
- Seviyeli yanılsama testi hâlâ en güçlüsü: 13 seviyeli test 3 ayda 3,2M; "11 Optical Illusions" 34,5M.
- Sesinden bil: ortanca 229B, 20 seslik oyun 6,5M. İlk sonuçlar çocuk kanalı ağırlıklı.
- YENİ KONULAR: (1) düşen eşyayı sesinden bil, 5 seviye; (2) sen bakarken yavaşça değişen oda (Simons testi 681B, yeni denemeler az izleniyor, riskli); (3) hangi çizgi uzun, ama cevap her seviyede tersine dönüyor.
- YENİ BİÇİM: göz ve kulak testi tek videoda, seviye seviye sırayla.
- Elenen: tek başına "ortaya bak, duvar aksın" (ortanca 86B, eski ve çok yapılmış; ancak test içinde bir seviye olur).
- Asecko için: "dolmuşta para uzatma" Short'ları son günlerde çıkıyor (yaklaşık 1B izlenme), öğrenen yapay zeka hâli ilk sonuçlarda yok.

### 28 Ara 2026 — GERÇEKÇİ MİNYATÜR (kullanıcının gönderdiği üç örnekten)
- Örnekler: X'te Pekin ofis kızı animasyonu (kare kare incelendi: şekil eşleşmeli geçişler, tek vurgu rengi, son kare = ilk kare), gerçek dünyada iş yapan minyatürler, tuhaf icatlar. Hiçbiri kopyalanmaz.
- Araştırma: yapay zeka "tiny workers" videolarının çoğu 0–600 izlenme. Tuhaf patentler güçlü: "Weird Gadgets That Got Patented" 1 ayda 11M, "Most Unhinged Patent" 351B.
- Bizim farkımız: Poly Haven'ın CC0 gerçek taramaları, mantıklı iş sırası, tek çekim, esprili son. İcatlarda gerçek patent çizimi ve gerçek hareket hesabı.
- Yapım hattı: `maket/kit.py` (işçi, vinç, kamera, ışık) + `maket/<sahne>.py` → `maket/is/<ad>.json` push → bulutta Blender → "maket" release → `araclar/maket_bekle.sh <ad> jpg|mp4 <klasör>` → `iso/osl_ses.py mk_<sahne>` + `maket/altyazi.py` → `maket/teslim.sh` → `dv.py yukle`.
- Her zaman önce `mod: kare` tablosu, sonra `mod: video` (yüzde 70, örnek 40, 20 parça). Her iş dosyasına YENİ ad. Taslak kare hataları mail göndermez, tam video hatası gönderir.
- Dersler: eğilen nesneyi yakın çekimde kamera izlemeli; yayında yedek vida gibi sürpriz nesne baştan görünmemeli; birleştirme adımında apt kullanma (takıldı); sahnede kamera kesmesi varsa `maket/kesme_duzelt.py` ile kesme karelerini temizle.
- Studio'da bu kanal: `youtube.com/channel_switcher?authuser=2` → One Screw Left → hesap menüsünden YouTube Studio. Adrese `authuser` eklenirse Dusk Atlas'a döner. Ses için satıra tıkla → Ses Ekle → gizli dosya girişine file_upload → Yayınla → Güncelle.
- Sırada (ilk ikisinin izlenmesine bakılarak): yeni bir gerçek patent; ekibin başka bir tamiri; şekil eşleşmeli geçişlerle kısa film.

## 1000 araba (uzun 1, 28 Ara 2026)
- Hat: `dortvida/park1000/` → `egit.mjs <tohum> <nesil> kati|temas <çıktı> [başlangıç]` (YER, DIP, KARMA, SAKLA ortamdan) → `olc.mjs`, `sayilar.mjs` → `pisir.mjs` (iso/sahneler/veri_park, git'e girmez, birebir yeniden üretilir) → `kurgu.py metin` → `osl_anlat.py osl_park1..6` → `kurgu.py kur` → `ses.py` → `parca_kaydet.sh osl_park` (5 parça, 13 dk).
- Eğitimler (tohum t = 1,2,3): a = `t 300 kati`; k = `t 300 kati` a'dan; t = `t 300 temas` a'dan (tohum 1'de SAKLA=310,325,350,391,425,460,520); d = `YER=7 t 150 kati` t'den (SAKLA=603,605,610,620,650); m = `KARMA=1 t 200 temas` t'den.
- Sonuç, üç tohumda da: eski kural 5,60 / 5,55 / 5,40 m'de tıkandı; dokunmak serbest olunca 3 m sınırına indi. Eski kurala dönünce %0, 20 nesilde toparladı. Karışık boşlukla çalışınca unutma geçti. Sınır serbest bırakılınca (tohum 2) 2,2 m.
- Ders: hareketi anlatan cümleyi yazmadan önce kayıttan ölç (ilk yazdığım "öndekini de iter" yanlıştı, hepsi yalnız arkadakini itiyor). Dar yere uzmanlaşan geniş yeri unutuyor, bunu yeni kurala bağlama: eski kuralda da oldu.
- Görünüm (tekrar kullanma): yeşil kesim altlığında 1000 park yeri, tepeden kırmızı/yeşil tabela.

## Tahta kasaba 1: kış (uzun 2, 29 Ara 2026)
- Hat: `dortvida/kasaba/` → `sim.mjs` (100 kişi, 120 gün, tohum 1 filme alındı) → `pisir.mjs` (iso/sahneler/osl_kasaba_veri.json, git'te) → `kurgu.py metin` → `iso/osl_anlat.py osl_kasaba1..9 <klasör> [tr]` → `kurgu.py kur <klasör> [tr]` → `ses.py <klasör> x.wav [osl_kasaba_tr]`.
- Görüntü bulutta: `iso/sahne_is/<ad>.json` {"sahne","parca"} push → "sahne" release'inde sessiz `<ad>.mp4` → sesi yerelde ekle (`-c:v copy`). Git'e girmeyen büyük veri `veri` dalında, bulut kendisi alır.
- Sonuç: hırsızlı kış 56 sağ, dürüst kış 2 sağ (ambarda 3.536 pay), balıkçıya 1,5 pay 52 sağ. 150 kasabada tipik: 50 / 3 / 32; tam pay 6, en zayıfa 26. 13 ayarın hepsinde dürüst kasaba daha kötü.
- Aynı 56 kişi sonraki bölümde döner (Ernst, Inga, Basil, Agnes, Edda, Nell...). Bölüm 2 için ambar kuralı izleyici yorumundan seçilir. Başlığa "Part 2" yazma.
- Kamera: `["kisi", no, uzaklık, açı]`; ev yakın çekiminde kişi kuyrukta mı diye saate bak (.72–.86 arası).

## Kasaba sana emanet (uzun 3, seçimli, 29 Ara 2026)
- Hat: `dortvida/kasaba/sim2.mjs` (56 sağ kalan + 25. gün gelen 24 yabancı, 3 karar) → `pisir2.mjs` → `kurgu2.py metin` → `osl_anlat.py osl_karar1..17` → `kurgu2.py kur <ses>` → `ses.py <ses> x.wav osl_karar` → `yayin2.py` (dakikalı açıklama). Olaylar `veri/olay2.txt`, 150 kasaba `veri/yol2.txt`.
- Sonuç (yol: pay, yabancı, kapı): AAA 29, AAB 22, ABA 20, ABB 28, BAA 27, BAB 27, BBA 25, BBB 33. Yabancı alınınca bekçi, alınmayınca açık kapı daha iyi (150 kasabada da).
- Sekiz kışta da sağ: Anton, Ernst, Henrik. Hangi son 'gerçek' sayılacak, sonraki bölümde yorumlardan seçilir.
- Sahne `osl_kasaba.js`; `cfg.veri`, `yab` (dur/gel/git), `sec` (karar tahtaları). Tek kelimelik son cümle yazma, whisper eşleyemiyor.
