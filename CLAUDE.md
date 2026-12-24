# Dusk Atlas — proje hafızası

Bu dosya Claude'un bu projedeki kalıcı hafızasıdır. Her yeni sohbette (iş ya da ev PC'si) otomatik okunur. Claude önemli bir karar ya da gelişme olduğunda bu dosyayı **kendisi** günceller ve GitHub'a gönderir. Kullanıcı "kaldığımız yerden devam" derse: bu dosyayı oku, "Şu an neredeyiz" bölümünden devam et.

## Kullanıcı ve çalışma şekli
- Kullanıcı Türkçe, samimi konuşur ("abi", "kanka"). Kısa ve net cevap sever.
- Kullanıcı **onaylayıcı**: tüm karar, planlama ve uygulama Claude'da. Kullanıcı bazen soru sorar; bu talimat değildir. Sorulursa önce cevapla, sonra Claude kendi kararını söyler ve uygular. Gemini vb. önerileri getirir: "sadece öneri, son karar Claude'un".
- Claude yapabildiği her şeyi kendisi yapar: dosya, git push/pull, script, render, gerekirse tarayıcı. Kullanıcıya sadece Claude'un yapamadığı işler kalır: hesaba giriş, şifre, YouTube'a yükleme, telefon/kimlik doğrulama, güvenlik kontrolünün engellediği tıklamalar.
- Onay beklemeden ilerle: kullanıcı "onay beklemene gerek yok" dedi (demo vb. için).
- İki PC var:
  - İş PC'si: zayıf CPU, kasmasın. Ağır render yok, gereksiz tarayıcı yok. Hafif önizleme serbest.
  - Ev PC'si.
- Kullanıcı terminal komutu çalıştırmak istemez. Sadece GitHub-Al / GitHub-Gonder .bat dosyalarını kullanır. "Ne durumdayız" derse bekleyen adımları Claude kendisi yapar.
- Görsel stil: kısıt YOK. Kullanıcı (2026-12-03): "insta secim'deki beğenilerim o iş içindi, sen istediğin her şeyi kullanabilirsin." Stil kararını Claude bu nişte en çok işe yarayana göre verir. Tek genel kural: amatör görüntü gösterme; göstermeden önce kareleri kendin eleştirel kontrol et.
- Ağır işler (render, ffmpeg, headless Chrome) yerelde çalışacaksa düşük öncelikte çalıştır (`start /low`). İş PC'sinde aynı anda SolidWorks açık olabilir.
- Ev PC'si genelde sadece ~21:00'de birkaç saat açık; mümkün olan her şey bulutta otomatik çalışmalı.
- Token tasarrufu: büyük iş başına yeni sohbet; dosyayı baştan yazmak yerine küçük düzenleme yap; az ve küçük görsel kontrol.
- B2B / SaaS fikirleri **kesinlikle istenmiyor**. Odak: YouTube reklam geliri.
- Para hedefi: ayda $1000 (~50.000 TL) "harika", $2000 olursa işi bırakır. Gerçekçi beklenti:
  - Para kazanma onayı 6–12 ay.
  - İyi senaryoda 9–12. ayda $300–1000.
  - Garanti yok; dürüst ol.

## ÖNCELİK (kullanıcı 2026-12-23) — EN ÜSTTE OKU
- **1. Nur Gecesi YouTube** (büyüt; kullanıcı yükler, Claude üretir + tarih/saat verir).
- **2. Instagram @nur_gecesi = Claude'un kontrolünde** ("sen sosyal medya yöneticisisin"): Reels, görsel/kaydırmalı gönderi, hikâye; takipçi + izlenme topla, sonra para kazanma yolu. Ad "Nur Gecesi" bilerek öyle, değiştirme. IG user ID **17841459733142856**; token `../insta secim/imza/ig_token.txt` (app "Ati Secim Hikaye" 2607249023021787, Unified login; nur_gecesi Instagram Tester + işletme portföyü 2166535890063789'a eklendi, token erişimi doğrulandı 23 Ara). API sürümü v27.0, graph.facebook.com.
  - **IG DURUM 2026-12-23:** 1. Reel (Fatıma tesbihi) YAYINDA; 2. Reel (Birlikte sayalım) 23 Ara 20:00 planlı. Kullanıcı 21:00'de PC başında değil → **Reels her gün 20:00**, önceden zamanla. Token nur_gecesi'yi OKUYOR ama `POST /media` → "(#10) Application does not have permission" (yayın yetkisi yok; Generate token popup'ları token döndürmedi; business settings artık "blocked_ig_user_in_mbs"). Geçici yöntem: Meta Business Suite web Reels composer (asset_id 1570330796157311, business_id 2166535890063789) + "Planla". Dosya yükleme hilesi: HTMLInputElement.prototype.click/showPicker'ı yamala → input DOM'a eklensin (aria-label) → file_upload ile scratchpad'den (<10MB) ver. Saat alanı: saat ve dakika ayrı tıklanıp yazılır. HEDEF: yayın yetkili token al (instagram_content_publish) → bulutta cron ile otomatik paylaşım.
  - Plan: Reel her gün 20:00, kaydırmalı dua kartı haftada 3 (13:00), hikâye 07:30/22:30. Para Ofisi SİLİNMEYECEK → "Nur Gecesi Paneli"ne dönüştürülecek (yükleme listesi, IG takvimi, istatistik, kullanıcı görevleri). Para: fiziksel ürün (Dolap) şimdilik yok.
  - aethellily hesabı SİLİNDİ (kullanıcı 2026-12-23).
  - **IG BULUT YAYINI KURULDU (2026-12-23):** Worker `nur-gecesi` (kod `nurgecesi/yayinci/`, https://nur-gecesi.asckoala.workers.dev; kendi cron'u YOK, hesapta cron sınırı dolu → insta-secim-bot'un */10 cron'u service binding NUR ile `/calis`'ı dürter; gizli PANEL_ANAHTAR = secim NUR_ANAHTAR = Pages NUR_ANAHTAR). Kuyruk KV para-ofisi-kayit `ng:sira`, istatistik `ng:istat` (saatlik), log `ng:log`, medya `m:<ad>` (≤25MB, yayından sonra silinir, Instagram /m/<ad>?k= adresinden çeker). Token: secim DURUM KV `ng:token`, `secim.ascdijital.com/ig-giris` yazar (FB Login for Business, config 1452237706495846, redirect secim/ig-giris). Uygulama gizli anahtarı secim'deki APP_SECRET YANLIŞ (Instagram'ınki olabilir, dokunma); doğru FB app secret'ı kullanıcı panele yapıştırır → SECIM KV `ng:fbsecret`. Ekleme: `python nurgecesi/ig.py ekle --tur reels|gorsel|kaydirmali|hikaye --dosya .. --zaman "YYYY-MM-DD HH:MM" --baslik .. --metin-dosya ..`; `ig.py liste|sil|istat|log`. Business Suite yöntemi artık YEDEK.
  - Kullanıcı IG'yi BAĞLADI (23 Ara, token uzun ömürlü). Kuyruk: S01 24 Ara 18:00, S02 26 Ara 21:00, S03 28 Ara 18:30.
  - **SAAT KURALI (kullanıcı 23 Ara):** Reels hep aynı saatte DEĞİL; 18:00–21:00 arası dönüşümlü. Plan panelde: REELS_SAAT = [18:00,19:30,21:00,20:00,18:30,20:30,19:00][floor(gün öğlen TR epoch/86400000)%7]; dua kartı Pzt/Çar/Cum 13:00. Yeni gönderiyi bu saatlere koy (panel boş slotları "Claude hazırlayacak" diye gösterir).
  - **DUA KARTI (YAPILDI 23 Ara):** motor `nurgecesi/kart/` (kart.html stiller `.s-<stil>`: murekkep, kagit; Google Fonts Amiri + EB Garamond; sayfa tipleri kapak/arapca/okunus/anlam/kaynak) + `nurgecesi/muzik.py` (ney + makam dem, hicaz/ussak/rast/nihavend). Yeni `nurgecesi/kartlar/kNN_x.json` push → `nur_kart.yml` → "kartlar" release: `<ad>_<i>.jpg` + `<ad>_<i>.mp4` (8 sn, müzikli) + `<ad>.txt`. Müzikli = mp4'leri, müziksiz görsel = jpg'leri kaydırmalı olarak kuyruğa koy; dönüşümlü. HER KARTTA YENİ STİL ekle (sıradaki adaylar: art deco, risograf, tezhip çerçeve, ebru, hat levha, gece çölü). Yayinci video çocukları VIDEO olarak ekler (durum 'cocuk' = çocuklar işleniyor).
  - Fon müziği: `iso/tilavet.py karisim` TTS bölümü olan her videoya otomatik çok kısık (~-36 dBFS) ney+makam koyar, tilavet bölümlerinde susar; `cfg.fon` = {makam, db, tohum} ya da false.
  - Panel: YouTube sekmesinde istatistik (`/api/ytistat`: RSS son 15 video izlenme/beğeni + kanal sayfasından abone; izlenme saati yok → ileride YouTube Analytics OAuth), "⬇ Videoyu indir" linkleri (release), Planlar sekmesi = durum.json `nur.planlar` [{grup,baslik,detay,durum: fikir|sirada|hazirlaniyor|hazir|yayinda|deneme,zaman,kanal}] → Claude günceller.
  - Panel "Claude'un işleri" listesi otomatik: boş Reels/dua kartı slotları (7 gün), eksik Shorts (12 gün), hatalı gönderiler, durum.json nur.claude. Kullanıcı "Hepsini kopyala" ile sohbete yapıştırır. Yeni sohbette paneldeki bu listeyi sırayla yap.
  - YouTube sekmesi verisi: `python nurgecesi/panel_veri.py` (yt.json + kapaklar) → ofis deploy. "Yükledim" KV `yt:yuklendi`. Varsayılan: klasörde yoksa yüklenmiş sayılır. Yeni Short/video eklenince panel_veri'yi çalıştır.
  - D:\NurGecesi\YAYIN_PLANI.html SİLİNDİ (23 Ara); plan_html.py artık kullanılmıyor, YouTube planı = panel YouTube sekmesi. Panelde "Klasörü bağla" (File System Access API, tutamak IndexedDB) → "Yükledim" SİLMEZ (kullanıcı istemedi), sadece Yüklenenler'e taşır; silme ayrı "Klasörden sil" düğmesi. Kullanıcıya haftada 1 "Hepsini kopyala" önerildi (1-2 haftalık içerik tek seferde).
  - S04–S12 Shorts `iso/nur_shorts/parti3.json` ile buluta gönderildi (23 Ara). Bitince `indir_short.py` ISTE listesini güncelle → indir → `panel_veri.py` → ofis deploy.
  - Panelde reklam engelleyici "ad"/"s-ad" sınıflarını gizliyor: sınıf adında "ad" kullanma. JS/CSS değişince index.html'de ?v=N artır.
  - **DURUM 23 Ara 15:30 (YENİ SOHBET BURADAN):** Gemini TTS üslup talimatını sesli okuyordu (tüm anlatımlı videolar). Düzeltme: `tilavet.py` sizinti/talimat_kes/hizala_whisper; Shorts `nur_short.py` whisper hizalama + temiz_pencere (parti8 son). YouTube'daki planlı S01–S04 YENİLERİYLE değiştirildi (25/27/29/31 Ara 19:00), eskileri silindi. IG kuyruğu medyaları yenilendi (27 Ara = S09 Cüleybib). D:\NurGecesi S05–S12 yeni (S07 ilk 4 sn kesildi). d2+d3 BİTTİ: 10 video v2 tek tek push edildi (23 Ara 16:30) → iso_uzun render ediyor (y03,y04,y05,y07,y08,y09,y10,y11,y12 _v2 → "hazir" release). y02 meal 403 ile düştü → d3.txt (UA düzeltmesi) çalışıyor; bitince d3.zip → repoya aç → y02_az_bilinen_1_v2 push → indir → kullanıcı Studio'ya sürükler, Claude detay/plan/eski sil. Planlı uzunlar: y02 24 Ara, y03 26, y08 28, y11 30 Ara, y04 1 Oca, y09 5 Oca. ses_tara raporu "rapor" release ses_tarama_tum1.txt. Studio yükleme: gizli input'a aria-label ver → find → file_upload (<10MB); "Aynı bilgileri kullan"; saat listesi JS ile tp-yt-paper-item '19:00' tıkla; Escape diyaloğu kapatır (taslak olur).
  - **YENİ SOHBET BURADAN (23 Ara ~19:00, iş PC'si kapatıldı):** Bugün yapılanlar: t01 tesbihat v2 GEÇTİ → yt kuyruğu 23 Ara 21:00 (eski FLP8AGxn514 silinecek); yeni Shorts t01c (Sübhânallah, 23 Ara 22:30) + t01d (Fatıma, 24 Ara 13:00, eski TuoSKOxPDvQ silinecek) parti10 ile render; IG'ye 3 Oca 20:00 (t01d) ve 5 Oca 20:30 (t01c) eklenecek/eklendi (ig.py liste ile kontrol). Noor at Night: en001 (25 Ara 03:00), en002 (28 Ara), en003 (31 Ara) GEÇTİ, kuyrukta; profil resmi+banner kondu. Dusk 003 GEÇTİ, 24 Ara 21:00. IG kuyruğu 5 Oca'ya kadar dolu (Reels S10,S08,S11,S12,S06 + kartlar k05–k07 yeni stiller tezhip/artdeco/risograf). Panelde YT analiz üstte. Noor at Night özel kapak 403 (kanal telefonla doğrulanmamış): worker artık 403'te videoyu yükleyip `kapak_bekliyor:true` işaretler; kullanıcı doğrulayınca (panel 'senden') en001–en003 kapaklarını thumbnails.set ile koy (küçük script yaz). YARIN SIRA: (1) kuyruk/yükleme kontrolü (`yt.py liste`, `ig.py liste`, panel uyarıları) (2) Dusk Atlas yeni deneme (yeni sahne: iso tren istasyonu / yağmurlu kulübe penceresi) + 2 Short/uzun (3) Pinterest (4) Dublaj ID/AR. İsimli dua, site, gelir, Facebook SONRA. Yeniden render: dosyayı `git mv` ile taşıma (rename sayılır, tetiklemez) → sil+push, geri ekle+push. GitHub API saatte 60 sorgu: takipte release indirme linkine HEAD at.
  - **BOZUK SES DERSİ (23 Ara, kullanıcı çok kızdı):** t01 tesbihat (uzun + ST1/ST2 Shorts) zikirleri tek kelimelik ayrı TTS çağrılarıyla (Umbriel) üretilmişti → kalın, cızırtılı "korku filmi" sesi; ayrıca giriş talimatı sesli okunmuş. Düzeltme: `tilavet.py` plan bölümü `{"zikir":"Sübhânallah.","adet":33,"ara":3.4}` (tek çağrıda 10 tekrar → sessizlikten kes, birleşik/kesik kayıtlar atılır); <4 kelimelik TTS artık HATA verir; Türkçe/İngilizce uzun üslup talimatı Gemini'de sık okunuyor → `uslup:""` (Charon doğal) tercih et. `kalite.py`: "ses var ama konuşma anlaşılmıyor" (konuşma bandı aktif sn / tanınan kelime), kısa satır (zikir) whisper karşılaştırması, anlaşılmazlık oranı. Eski bozuk Short'ta test edildi → KALDI. t01 v2 + yeni ST1/ST2 (parti9) yapıldı; eski FLP8AGxn514 ve TuoSKOxPDvQ gizlendi; IG 20:00 Reel taslağa alındı; IG'de 12:12 yayınlanan Fatıma Reel'i de talimatlı (silmek için kullanıcı onayı lazım).
  - **KALİTE KAPISI (23 Ara, kullanıcı: "bir daha böyle hata olmasın"):** `iso/kalite.py` her uzun video (iso_uzun merge) ve her Short (nur_short) için: sesli okunan TTS talimatı (tüm plan/kod 'uslup' metinleri), altyazı-ses uyumu (whisper örnek), ses seviyesi, 25 sn+ sessizlik, siyah ekran, süre. KALDI → "hazir"/"shorts"a YÜKLENMEZ (rapor hata release / .kaldi). Yerel test: `FFMPEG=<imageio ffmpeg> python iso/kalite.py x.mp4 rapor.txt [--cfg iso/videolar/x.json | --short]`. Teslimden önce raporu oku.
  - **iso_uzun.yml her push'ta SADECE İLK yeni json'u render eder** (head -1): birden çok video = her biri ayrı push.
  - **YouTube yükleme artık Claude'da (kullanıcı onayladı):** Shorts <10MB file_upload; büyük dosya: Studio sekmesinde JS `fetch('https://nur-gecesi.asckoala.workers.dev/gh/hazir/<ad>.mp4')` → Blob → File → DataTransfer → input.files + change (worker /gh/ yalnız hazir|shorts release'i CORS'la aktarır; Studio CSP izin veriyor, test edildi). Yerel localhost sunucu YOK (Chrome yerel ağ izni takılıyor). İş bitince açılan sekmeleri KAPAT (kullanıcı istedi).
  - **YouTube Analytics bağlı (23 Ara):** `nurgecesi/yt_giris.py` (boingbot Google projesi, production, desktop OAuth) → KV `yt:oauth`; panel /api/ytistat `resmi` alanı: gerçek abone, tüm videolar (planlılar dahil, `planli`), 12 ay izlenme saati/abone. Kanal istatistiği ve Analytics yeni kanalda 2–3 gün gecikmeli.
  - **YENİ SOHBET BURADAN (23 Ara ~17:30):** (1) Uzun video değişimi: y02 YAPILDI (yeni LNtXBsoYXRk 24 Ara 21:00, eski silindi). Kalan, "hazir" release'te `<ad>_v2.mp4` + `_kalite.txt` (GEÇTİ olmalı) çıktıkça: Studio'ya worker /gh/ yöntemiyle yükle, "Aynı bilgileri kullan" (AÇIKLAMA HARİÇ: yeni `<ad>_v2.txt` açıklamasını yaz, bölüm zamanları yeni; ilk satır 00:00 değilse "00:00 Giriş" ekle), kapak `<ad>_v2.jpg` file_upload, çocuklara özel değil, plan 21:00, eskisini sil. Eski planlılar (video id → tarih): De390YUCMAM y03 26 Ara, 4ujjXa8Qoto y08 28 Ara, Jns1l83yIqU y11 30 Ara, EfuBadjARhA y04 1 Oca, G_qDNjKzU3Q y09 5 Oca. Henüz yüklenmemiş uzunlar (21:00): y06 Miraç 3 Oca (D:\NurGecesi'de, temiz), y07 Esmâ 7 Oca, y12 Az Bilinen 2 9 Oca, y05 Anne Baba 11 Oca, y10 Yasin Meali 13 Oca (bunlar için D:'deki ESKİ dosyaları sil, v2'yi yükle), y01 Mülk 15 Oca (temiz). Shorts S05–S12 D:\NurGecesi\videolar'da (yeni, temiz), tarih dosya adında, 19:00; yükledikçe klasörden sil. Planlı videoları/saatleri doğrulamak için yt:oauth ile Data API (videos?part=status → publishAt). (2) Gelir: aşağıdaki GELİR PLANI.
  - **GELİR GÜNCELLEME (kullanıcı 23 Ara akşam, aşağıdakini EZER):** dijital ürünler ERTELENDİ (sonra, Shopier'den; Dolap'ta değil). **Dolap = sadece fiziksel ürün.** Kullanıcı (sonra): **ÖNCE ORGANİK BÜYÜME** (YT+IG düzelt, videoları değiştir); affiliate ve toptan SADECE araştırma/potansiyel listesi, uygulama sayfalar büyüyünce. Ramazan'a dijital ürün yetiştirme baskısı yok.
  - **GELİR PLANI (kullanıcı onayladı 23 Ara):** Satış kanalları **Shopier + Dolap** (kullanıcı Dolap'ı aktif kullanıyor; kargo/paketleme kullanıcıda). Claude: dijital ürünleri üretir (yazdırılabilir dua kartı setleri, çizimli çocuk uyku duaları PDF, Ramazan/kandil planlayıcısı, kandil mesajı görsel paketi; Ramazan ~8 Şub'a yetiştir), Shopier/Dolap ilan metin+görsellerini hazırlar, **satış ortaklığı linklerinin (Trendyol/Hepsiburada/Amazon TR) TAMAMI Claude'da** (program başvurusu kullanıcı kimliği isterse kullanıcıya kalır), **toptan alınabilecek ürünleri Claude bulur** (tesbih, seccade, dua kartı baskı, çocuk dini kitap; tedarikçi + fiyat + kâr hesabı) → kullanıcı alır/satar. **İngilizce kardeş kanal**: Claude açabilir (kullanıcı izin verdi, tarayıcıdan); 3 video deneme. Panel Planlar "Para (gelir yolları)" grubu güncel tutulacak. Hatim/dua hizmeti satışı YOK.
- **KANALLAR (kullanıcı 23 Ara akşam):** Claude 2 YouTube + 1 IG büyütür ve 3. olarak Dusk Atlas'ı da kullanır, hepsi AYNI ANDA: (1) Nur Gecesi TR YouTube, (2) İngilizce kardeş kanal (Claude açar, tarayıcıdan; "Islamic bedtime stories / duas before sleep"; NG hikâyeleri EN anlatım, kopya değil uyarlama), (3) IG @nur_gecesi, (4) Dusk Atlas (EN ambient uyku; iso hattı hazır; Claude üretir + Studio'dan yükler). Önce organik büyüme; gelir işleri sadece araştırma. Her oturumda dört kanalın işini toplu yap (üretim bulutta, yükleme kullanıcının Chrome'undan).
- **EV PC (23 Ara):** Cloudflare'e wrangler OAuth ile GİRİLİ (tam yetki): `env -u CLOUDFLARE_API_TOKEN npx wrangler@4 deploy` / pages deploy çalışır; `ig.py`/`yt.py` token_ofis yoksa wrangler girişini kullanır. KULLANICI (kızdı): "kapakları koy" gibi düğme/iş KULLANICIYA BIRAKMA; yetki yoksa tarayıcıdan gir, kendin al/yap. Panel v22: mobil çekmece menü; eski hata raporu (sonradan hazir/shorts'a başarıyla yüklenen) bekçide ve panelde gizlenir. Noor at Night telefonla doğrulandı; en001–en003 kapakları kuyrukta durum=kapak ile yeniden konuyor.
- **3. Dusk Atlas** artık aktif (yukarıdaki KANALLAR).
- **24 Ara (iş PC'si):** Kullanıcı isteği: planlamadan HEMEN 2 Short + 2 Reel → s13 ağlayan kütük (y02_v2 343–390, sonu yerelde 53,3 sn'de kesildi) + s14 şikâyet eden deve (y12_v2 299–343) `parti11.json`; YT `yt.py yerel` (artık --yayin yoksa HEMEN public) qSMchjZcjoQ, cob2s0tKUO4; IG DhUcFvLtU2A, DhUcQ_Eo4Ga. Shorts kaynağı fikri: uzun videolarda Short'u yapılmamış hikâyeler (y02/y12'nin 2.–3. hikâyeleri: kuş, kadın…); tilavetli kesitleri nur_short otomatik atlar. **Dusk 004 = yağmurlu orman kulübesi** `iso/sahneler/kulube.js/.json` (kesit maket, şömine, figür kitap, gri tekir kedi, camda yağmur shader, fener; ortam "kulube" → ses.py şömine çıtırtısı, şehir/araba yok; uret.py atesSon/lambaSon) + `iso/taslak/004.json` (kapak plan figur). iso.yml varsayılan demo sahnesi kulube. iso.yml artık `iso/demo_tetik.txt` değişip push edilince çalışır (önceden sadece elle tetikleniyordu, kulube demosu bu yüzden başlamamıştı). Noor at Night en001 (XGQThqdiSZM) kanal boş görünmesin diye 24 Ara'da HEMEN public yapıldı; en002 28 Ara, en003 31 Ara planlı; EN Shorts yok → sonraki iş. 24 Ara öğle: parti12/13 → s15 kuşun yası feIFnl2YUnE 26 Ara, s17 kel papağan rlqFkooo4Ww 28 Ara, s20 Hasan-Hüseyin 30 Ara (bulut kuyruğu), s18 karınca tS8GyNHFjGI 3 Oca, s16 mescidi süpüren kadın pAQCeVKs530 5 Oca (hepsi 18:00); IG 6,7,8,9,10 Oca. `nur_short.py` `sabit:true` = temiz_pencere kaydırması yok (v2 kaynaklarda yanlış alarm verip pencereyi kaydırıyordu). Short ≤58 sn (kalite 60 sn üstünü KALDI sayar); `son`'a +0,8 sn eklendiği için sonraki cümlenin ilk kelimesi girebiliyor → kontrol et, gerekirse yerelde kes. s19 İbrahim'in kuşları LOpqykiDBEQ 1 Oca 18:00 + IG 11 Oca (kalite.py `--bek`: Short altyazısındaki kelimeler talimat sayılmaz; nur_short `_metin.bek` yazar). Dusk 004 demo İndirilenler'de DuskAtlas_demo_iso_kulube.mp4, onay bekliyor. Sıra: demo → kullanıcı onayı → `python iso/uret.py iso/sahneler/kulube.json iso/videolar/004_rainy_cabin.json --sure 3600 --tohum 4 --ek iso/taslak/004.json` → push → yt.py ekle --kanal da --dil en --kategori 10.
- **YENİ SOHBET BURADAN (24 Ara ~11:00):** (1) DUBLAJ: YouTube "ek ses kanalı" Noor at Night'ta AÇIK (Studio → video → Diller → Dil ekle → Ses "Ekle"; başlık/açıklama da dile göre). Araç `iso/dublaj.py iso/dublaj/en001_id.json <çıktı.m4a>` (çeviri metinleri `iso/dublaj/en001_id.json` + `en001_ar.json` hazır, TTS önbelleği iso/dua/ses/d<dil>_*.ogg → yarıda kaldıysa aynı komutu tekrar çalıştır, kaldığı yerden devam eder; FFMPEG env = imageio ffmpeg). Sonra: faster_whisper (numpy girdi, language=id/ar) ile dil/kesik kontrolü → Studio'da en001 (XGQThqdiSZM) Endonezce + Arapça ses + başlık/açıklama yükle (file_upload <10MB; m4a 8 dk ~10MB) → izlenmeye göre diğer videolar. Sonra PINTEREST: kullanıcının hesabına tarayıcıdan bak; boş/uygunsa işletme hesabına çevir, kişisel doluysa yeni "Nur Gecesi" hesabı aç (ayrı pano). (2) Bekçi düzeltildi: worker `calis()` bekçiyi en başta çalıştırır (büyük YT yüklemesi süreyi doldurunca atlanıyordu), deploy edildi (iş PC'de CLOUDFLARE_API_TOKEN=GoJump/imza/cloudflare/token_ofis.txt). (3) tilavet.py TTS: ücretsiz anahtarlar bitince ücretli anahtar, günlük 20 TL sınır (`_ucretli_gunluk.json`, Sesli Kitap/cikti). (4) Dusk 005 GEÇTİ; 006/007 render bulutta, yükleme kuyrukta otomatik. Tarayıcı sekmesini iş bitince KAPAT.
- **24 Ara öğle (iş PC'si) — YENİ SOHBET BURADAN:** (1) Dublaj en001 ID+AR m4a yüklendi (Studio Diller → satır → Ses Ekle; input.click yaması + file_upload), başlık/açıklama çevirileri API localizations ile. (2) Panel: EN/Dusk proje sayfalarında kanal istatistiği (`/api/ytistat?k=en|da`, yt:oauth:<k>), planlı videolar, kanal başına kuyruk; TR sayfasında yalnız ng. (3) `nurgecesi/yt_buyut.py ng|en|da`: oynatma listeleri + açıklama alt bilgisi (görünmez işaret U+2063) YAPILDI 3 kanal; kanal yorumu `--yorum` youtube.force-ssl kapsamı ister (yok). (4) FB sayfası **facebook.com/nurgecesi** açıldı (İçerik üreticisi, logo+kapak); @nur_gecesi sayfaya BAĞLANDI (portföy 'Abdüssamet Can'ın işletmesi'; popup hilesi: window.open'ı features'sız çağır → sekme grubuna düşer). Asecko DigitalArt SİLİNDİ (24 Ara). Sonra: sayfa token (pages_manage_posts) → worker IG Reels'i sayfaya da paylaşsın, panelde FB sekmesi. KİŞİSEL FB'DE ASLA PAYLAŞIM YOK. (5) Shopier ONAYLANDI (24 Ara) → ilk dijital ürünleri Claude hazırlar + ilan. Kullanıcı: 'onay bekleme, hepsini yap'. (6) IG büyütme: günlük ~15 gerçek yorum turu (tarayıcı), az takip (günde 3–5), açıklamalarda soru kancası + yorum CTA. Kullanıcı: "her şey senin sorumluluğunda, para kazandır; fiziki/dijital fark etmez".
- **FACEBOOK BAĞLI (24 Ara):** sayfa Nur Gecesi id 1498331730035039; süresiz SAYFA token KAYIT KV `fb:sayfa` {id,token} (pages_manage_posts/engagement, read_insights; pages_manage_metadata YOK → sayfa bilgisi/website ve sabitleme API'den olmaz, Business Suite ayarları 'blocked_ig_user_in_mbs'). Worker: IG yayınından sonra `fbPaylas` (reels → video_reels + rupload file_url; resim → photos / albüm); medya artık 3 sa sonra silinir (`silZaman`). `fbIstat` saatte bir (dk 30–39) → KV `fb:istat` (takipçi, 28 gün page_media_view/page_total_media_view_unique/page_post_engagements/page_views_total/page_daily_follows_unique/page_video_views, son 25 gönderi). Panel Facebook proje sayfası bunu gösterir; gelir sayfası KV `shopier:istat` (2FA sonrası). Shopier linki: IG biyografi, NG YouTube alt bilgi (yt_buyut.py eski alt bilgiyi değiştirir), FB ürün gönderisi.
- **24 Ara sabah (iş PC'si) — DUSK FREKANS SERİSİ:** kullanıcı: "her videoya yağmur koyma; beyin frekansı (uyku/odak) + spiritüel dene". `ses.py` `ortam:"frekans"` modu (doğa sesi yok: drone + akor pedi + kâse + kayan binaural; `cfg.frekans` = nefes, kok, a4 (432 akort), inis [[t,1..0]], binaural [[t,Hz]] faz integralli, tasiyici, kase_sn, akorlar, akor_sn; kazanç ×0.5). Yeni WebGL shader sahneleri (960x540 → 1280x720, `buyut:"yumusak"`, `thumb.hazir` kapak yazısını sahne çizer): `nefes.js` (kozmik lotus mandala, 11 sn nefes), `ipek.js` (ipek ışık şeritleri, gece→gün doğumu), `mum.js` (taş niş, mum, pirinç kâse, tütsü dumanı). 1 saatlik cfg `uret.py` kullanmadan doğrudan yazıldı. Kuyruk (kanal da): 004 27 Ara, 005_delta_sleep 30 Ara, 006_alpha_focus 2 Oca, 007_singing_bowls_432 5 Oca (21:00). Noor at Night 6 Short (`yt.py yerel --kanal en --dil en`): BcjOZydMBCc 25 Ara, NmrN6Q8iYM0 26, 96EDnXT7pOU 27, DC9ePkJI6JI 29, znjd_7Y_fmU 30 Ara, Xh6-0Vlz2cs 1 Oca (02:00 TR). kulube.js `cfg.onYagmur` (Shorts 0: önden yağan yağmur odanın üstüne biniyordu) → s005 7-WOOoqHGGA 25 Ara, s006 3otRw84yPrc 28 Ara 20:00; s003/s004 KULLANILMAZ. yt.py txt_ayir artık "TITLE (EN):" biçimini okur. Yerel whisper: faster_whisper'a dosya yolu değil numpy dizi ver (av sürüm hatası).
- **PROJELER + YÜKLEME (23 Ara akşam, kullanıcı onayladı "hepsini yap"):** Panel v15: sol menü proje kartları = durum.json `projeler` [{id,ad,ikon,kisa,durum,ozet,linkler,istat,adimlar}] (ng-en, dusk, kandil, facebook, dublaj, isim, pinterest, gelir) + ana sayfada `promptlar` [{id,baslik,metin}] (kullanıcı kopyalar; "Verdim" = tamamlar pr:<id>). Her iş sonrası ilgili projenin adimlar/durum'unu güncelle.
  - **YouTube BULUT YÜKLEME (YAPILDI):** YouTube 2 Kas 2026'da onaysız API projesi kısıtını kaldırdı (videolar artık gizliye kilitlenmiyor). `nurgecesi/yt_giris.py --kanal ng|en|da` (yükleme+yönetim kapsamı; ng → KV yt:oauth, diğerleri yt:oauth:<kanal>; marka hesabını "Hesabınızı veya marka hesabınızı seçin" ekranında seç). Kuyruk KV `yt:sira`; `python nurgecesi/yt.py ekle --ad <release dosya adı> --yayin "YYYY-MM-DD HH:MM" [--eski ID] [--kanal]` / `liste` / `tekrar` / `sil`. Worker `yayinci/yt.js`: GitHub release'ten Range ile 160MB parça → resumable upload, kapak, eski sil. Kota: proje başına günde ~6 video (10k birim, insert 1600). Studio tarayıcı yöntemi artık YEDEK. `nurgecesi/yt_liste.py` = kanaldaki tüm videolar + plan zamanı.
  - **KANALLAR BAĞLI (23 Ara):** ng = Nur Gecesi (KV yt:oauth), da = Dusk Atlas (Google hesap adı "Uyku ve Meditasyon", afacanrakun; yt:oauth:da), en = **Noor at Night @nooratnight** (YENİ, asckoala marka kanalı; yt:oauth:en). Dusk Atlas metin dosyası TITLE (EN)/BAŞLIK (TR çeviri) → yükleyici TR'yi localizations olarak ekler (--dil en --kategori 10). Worker parça 64MB (büyük gövde "Network connection lost" veriyordu) + kopunca durum sorgusu. Kuyrukta: y03..y01 uzunlar + S05–S12 (S07 yerelden yüklendi wPuCbhYRnkc) + Dusk 003 (24 Ara 21:00). D:\NurGecesi boşaltıldı (kullanıcı izin verdi; asılları release'te).
  - Kullanıcının örnek IG hesapları (format ilhamı, BİREBİR KOPYA YOK): rota_islam, ibretlik.dusunce, oval.pencere, zikir.hanesi (mutlaka bak), 1seyogrendim, kelam.incelikleri.
    - İNCELEME (23 Ara): zikir.hanesi 49 gönderi/197B takipçi. (1) "Deprem duası" 779B izl, 33,5B PAYLAŞIM: soru kancası ("Depremden korunmak için dua var mı?") → "Var." → hadis râvisi → Arapça + okunuş + kaynak (Ebû Dâvûd 5074); düz 2B vektör animasyon cami, gece. (2) "33 kere istiğfar" 262B: 3B birinci şahıs oyun POV'u, her zıplamada sayaç +1, yol ateşten cennete döner; açıklamada CTA "33'ü tamamladıysan yorumlara 'Estağfirullah' yaz" (4,1B yorum) + "sevdiğine gönder" + "yol temsilidir" notu. Kapak: krem zemin + yırtık kâğıt kalın başlık + tek 3B obje (tanınır seri). oval.pencere: "Borç omzuna yük olduysa…" 86B (dua kaydet). rota_islam: 16B, düz animasyon kıssalar (peygamber yüzlü çiziyor, BİZ ÇİZMEYİZ), Shopier linki.
    - UYGULAMA: hayat anına dua (deprem, borç, sınav, hastalık, nazar, yolculuk) + soru kancası; etkileşimli sayaçlı zikir (oyun POV); yorum/paylaşım CTA her açıklamada; kendi sabit kapak dili.
  - Gelir fikirleri onaylı: kandil/cuma mesajı sitesi (AdSense), Facebook Reels, Endonezya+Arapça dublaj, isimli uyku duası (örnek isimler), Pinterest. Hepsi Claude'da.
- **Nur Gecesi Paneli = ofis.ascdijital.com (YAPILDI 2026-12-23):** tek sayfa: senden beklenenler, 7 günlük takvim (YT+IG), IG kuyruğu (şimdi paylaş/tekrar/sil), son IG gönderileri + istatistik, YouTube planı, log. Veri: `ofis/durum.json` → `nur` bölümü (ozet, senden[], youtube[]) + KV. Pages bağlamaları KAYIT, SECIM, NUR(service), NUR_ANAHTAR. Eski Dusk Atlas ofis ekranı kaldırıldı (durum.json'daki eski alanlar duruyor). Ana ascdijital.com ve diğer alt alan adlarına DOKUNMA.

## Kanal
- Kanal: youtube.com/@uykuvemeditasyonn → yeniden markalanıyor.
  - 251 abone, 1 video: 45 dk delta dalgaları, 84B izlenme, 7 yıllık.
  - Videonun müziği kullanıcının kendi eseri; telif sorunu yok.
- Ad: **Dusk Atlas · Sleep & Meditation**
  - TR çeviri: Dusk Atlas · Uyku ve Meditasyon
  - Handle: @duskatlas (yedek @duskatlassleep)
  - Elenenler: "Slow Hours" (tüm handle'lar alınmış), "Moonward" (@moonwardsleep adlı başka uyku kanalı var).
- Dil: başlık ve açıklama İngilizce, Türkçesi YouTube çeviri özelliğiyle eklenir. İkinci kanal yok.
- Telefon doğrulaması yapıldı: orta seviye özellikler etkin (15 dk+ video, özel küçük resim). Gelişmiş özellikler "uygun", henüz açılmadı; para kazanma başvurusundan önce aç.
- Kanal anahtar kelimeleri Studio'ya girildi.
- Marka dosyaları `brand/`: `logo_800.png`, `banner_2560x1440.png`, `kanal_aciklamasi.txt` (EN+TR), `make_brand.py`.
- Para kazanma şartı: 1000 abone + son 12 ayda 4000 saat izlenme. Eski izlenmeler sayılmaz.

## İçerik stratejisi (Claude'un kararları)
- **Para kolu, ana format:** 1 saatlik "evrilen dünya" videoları.
  - Işık ve ses zamanla değişir: uyku için alacakaranlık → gece, odak için gece → şafak.
  - Değişim ilk 15–20 dakikada hızlı, sonra yavaş (preset'te `ease`).
  - Ekran hiç donmaz: bulut, su, yıldız, ateş böceği sürekli hareketli.
  - Ses yavaşça sağ-sol gezinir.
- **Büyüme kolu:** 30–60 sn hareketli Shorts. Fizik simülasyonu, hücresel büyüme, mekanik/kinetik kum. Abone getirir; Shorts izlenmesi 4000 saate sayılmaz. Her Short uzun videoya yönlendirir.
- **Stil politikası (kullanıcı 2026-12-03):** "Tek stile bağlı kalma; izometrik, PS1 stili, atmosferik… sanatsal stilize güzel şeyler yapalım." Birden çok stil denenecek, her video tek stil. Hangi stilin tuttuğunu 30 günlük test verisi söyler.
  - Aday stiller: (a) atmosferli illüstrasyon (numpy motoru, VAR); (b) PS1 / düşük poligon retro 3D (düşük çözünürlük, titreyen köşeler, dither); (c) izometrik maket (insta secim/motor6 esinli); (d) yağlı boya / ressamsı; (e) piksel sanat gece sahneleri.
  - **Kullanıcının çok beğendiği referanslar (2026-12-03):**
    - x.com/eddietree (Eddie Lee): izometrik piksel 3D maketler. Örnekler: gece sokakta sigara içen adam, yağmur, su birikintisi yansımaları, sıcak dükkân ışığı; kiraz çiçekli balkon, akşam lambası, uçuşan yapraklar.
    - x.com/threejs/status/2127926372995907764: izometrik yağmurlu gece sokak, neon tabela, araba, otobüs durağı, ıslak zemin yansıması.
    - Ortak dil: düşük çözünürlükte render edilip büyütülmüş piksel görünüm; izometrik/ortografik kamera; gece + yağmur + neon/sıcak ışık; küçük sakin bir karakter; lo-fi huzur. Uyku/odak "lofi rain" nişine birebir uyar.
  - **KARAR (sıradaki büyük iş):** stil (c) = "piksel izometrik gece maketi".
    - Three.js sahne 480×270 (ya da 640×360) render edilir, ffmpeg ile `-vf scale=1920:1080:flags=neighbor` büyütülür.
    - Düşük çözünürlük sayesinde GitHub'da GPU'suz (SwiftShader) bile hızlı olmalı.
    - Hazır parçalar: `iso/lib/` (three.module.min.js + addons, MIT, insta secim/motor6'dan kopya); `iso/cekirdek_ornek.js` (motor6 çekirdeği: ortografik kamera + son işlem örneği).
    - Kayıt yöntemi insta secim `araclar/kaydet.js` ile aynı: puppeteer-core + `window.render(t)` + canvas `toDataURL` → ffmpeg pipe. GitHub runner'da Chrome hazır kurulu (`/usr/bin/google-chrome`); `npm i puppeteer-core` runner'da yapılır.
    - İlk sahne: yağmurlu gece sokak köşesi (dükkân ışığı, neon, ıslak zemin yansıması, yağmur, bankta oturan küçük figür), 1 dk demo. Ses: yağmur + uzak şehir uğultusu + ara sıra damla (numpy sentez, `AudioSynth` gibi).
  - 3D stiller Three.js + headless Chrome ile; GitHub'da GPU yok, SwiftShader (yazılımsal WebGL) hızı test edilecek. PS1 doğası gereği düşük çözünürlük → bulutta ucuz.
- **Eski not, görsel stil (a):** gerçekçi değil, "atmosferli sıcak illüstrasyon": katmanlı dağlar, bulut, sis, ışık yanan kulübe, parlama, gren.
  - Sebep: bu nişte tıklamayı belirleyen bir numaralı şey küçük resmin güzelliği.
  - İlk demo düz ve "çizgi film gibi" bulundu; v2'de yükseltildi.
- **Algoritma notu:** tıklama oranı (küçük resim + başlık) ve izlenme süresi belirleyici. İzleyici ekrana bakmaz, açıp bırakır; durağanlık uzun izlenme için avantaj.
- **Kurallar:**
  - Sağlık iddiası yok ("tedavi eder", "beyni iyileştirir" yasak).
  - Her video gerçekten farklı olmalı: YouTube'un Temmuz 2025 "inauthentic/seri üretim içerik" politikası.
  - Başlık (EN ve TR) boşluk dahil **en fazla 100 karakter** (YouTube sınırı; kullanıcı 001'de elle kısaltmak zorunda kaldı). `write_meta` aşınca hata verir.
  - Başlık aranan kelimeyi hedefler, farklılık içerikte. Formül: `[Sahne] — [Ses] | [Süre] [Amaç]`.
  - Uyku videolarında ani/parlak olay yok.
  - Çözünürlük 1080p 30fps yeterli; 4K/60fps şimdilik gereksiz (render maliyeti).
- **Sahne yol haritası** (motor aynı, sahne modülleri eklenir):
  1. Göl + kulübe, alacakaranlık → gece (VAR)
  2. Yağmurlu kulübe penceresi (iç mekândan cama yağmur)
  3. Gece treni penceresi (akan ışıklar, ray sesi)
  4. Yağmurda araba ön camı (silecek, far yansımaları)
  5. Karlı göl / kış varyasyonu
- **Değerlendirilen dış öneriler (Gemini):**
  - Evet:
    - Zamanla evrilen gece (ana format).
    - Gece seyahati: tren/araba camı, sahne 3–4 olarak.
    - Mekânsal ses ve nadir olaylar: ana formata katman olarak.
    - Mekanik saat / kinetik kum ve fizik simülasyonları: Shorts için.
  - Belki sonra:
    - 40Hz/binaural odak serisi: sadece iddiasız "focus" başlıkla.
    - Hücresel büyüme: yan seri.
    - Uzay/radar telemetri ikinci ekranı: küçük niş.
  - Hayır:
    - Rehberdeki "aynı döngüyü 8 saate kopyala, günde 1 video" (seri üretim cezası).
    - B2B mekân ekranları (kullanıcı istemiyor).

## Teknik
- Repo: https://github.com/AtiGameStudio/dusk-atlas (public; ücretsiz sınırsız GitHub Actions).
- Motor: `engine/render.py` + `presets/*.json`.
  - Görüntü: numpy.
  - Ses: scipy ile sentez (brown noise, gezinen rüzgar, kıyı suyu, gece cırcır böcekleri, alacakaranlıktan geceye kayan yumuşak pad). Ses kullanıcı tarafından beğenildi.
- Yerel önizleme (hafif, ffmpeg gerekmez): `python engine/render.py presets/demo_lake.json --preview <klasör> --scale 0.5`. 6 kare PNG üretir. Önizlemeyi scratchpad'e yaz, kareleri gözle kontrol et.
- Render: `.github/workflows/render.yml`.
  - `engine/**` veya `presets/**` push edilince otomatik çalışır.
  - Çıktı "demo" release'ine yüklenir: https://github.com/AtiGameStudio/dusk-atlas/releases/tag/demo
  - Takip: `curl https://api.github.com/repos/AtiGameStudio/dusk-atlas/actions/runs?per_page=1` (gh CLI kurulu değil).
- Performans (2026-12-03): v2 kare başına ~0,45 sn (iş PC'si, tek çekirdek). Bloom büyütmesi PIL ile yapılıyor (scipy zoom yavaştı). Render Linux'ta tüm çekirdekleri kullanıyor (multiprocessing fork). v2'nin ilk render'ı tek çekirdekle ~25 dk sürdü.
- **Uzun video hattı (YAZILDI):** `videolar/NNN_ad.json` eklenip push edilince `.github/workflows/uzun.yml` çalışır.
  - plan: parça sayısı = süre × fps / 5400, en fazla 20.
  - video: parçalar paralel render edilir (`--part K --parts N`).
  - extras: tek parça ses (`--audio`, akışlı sentez, sabit bellek), küçük resim (`--thumb`, preset'teki `thumb`), başlık/açıklama (`--meta`, preset'teki `yt`: EN + TR).
  - merge: ffmpeg concat `-c copy` + AAC → **"hazir" release**'e mp4 + jpg + txt yüklenir.
  - 1 saatlik videolarda `crf` 21 ve `maxrate` 4M (dosya 2 GB release sınırının altında kalsın).
- `uzun.yml` sadece YENİ eklenen `videolar/*.json` dosyasında render eder. Değiştirmek yeniden render ETMEZ; yeniden render için yeni dosya adı ver.
- `kucuk-resim.yml`: preset/motor değişince ve her uzun video bitince, videosu hazır olan tüm presetlerin küçük resim + metnini yeniden üretip "hazir"a yükler.
- **Küçük resim kuralı** (YouTube araştırması 2026-12-03, en çok izlenen uyku/ambiyans videoları):
  - Canlı, kontrastlı gece sahnesi: soğuk mavi + tek sıcak ışık.
  - Büyük, temiz, büyük harf amaç satırı (SLEEP SOUNDS / DEEP FOCUS / RAIN SOUNDS).
  - Altında küçük ses listesi ve sağ altta süre rozeti ("1 HOUR").
  - Ay/odak noktası yazının altında kalmasın (preset `thumb.moon`, `thumb.clouds`).
  - Küçük resim videodan daha parlak ve mavi renklendirilir.
  - Kullanıcı ilk sürümü (küçük serif yazı, mor, amaç yok) beğenmedi; "AI slop" görünüm istemiyor.
- Videolar ve küçük resim/başlıkları preset'te. Başlık/açıklamayı Claude yazar (sağlık iddiası yok).
- İş PC'sinde ffmpeg yok; Python, numpy, scipy ve Pillow var.
- **Alternatif motor adayı:** `../insta secim/motor6/`.
  - Three.js izometrik maket. `cekirdek.js` içinde ortografik kamera, GTAO + bloom + tilt-shift + dither + gren son işlemi var. Kayıt `insta secim/araclar/kaydet.js` (headless Chrome).
  - GPU ile çok hızlı: ~12 sn video 30 sn'de render olur. Ama GitHub Actions'ta GPU yok; orada yazılımsal WebGL çok yavaş olur.
  - Fikir: "izometrik gece mini dünyaları" (kulübe, göl, tren istasyonu). Kullanıcının zevkine çok uygun, küçük resimde dikkat çekici. Denenecekse render ev PC'sinde ya da GPU'lu bulutta yapılır; önce 1 dakikalık demo ile karşılaştır.
- YouTube'a yükleme: şimdilik kullanıcı Studio'dan elle (toplu + zamanlanmış). API ile otomatik yükleme ancak YouTube API denetiminden sonra; onaysız projelerin yüklediği videolar "gizli"de kilitli kalır.
- Güvenlik notu: Claude Code'un otomatik güvenlik kontrolü bazı tarayıcı tıklamalarını engelleyebilir (örn. GitHub'da "Create repository"). O durumda kullanıcıya tek tıklama kalır.

## 30 günlük plan (2026-12-04'te kullanıcıya anlatıldı; kullanıcı planı görmek istiyor, gelişmeleri düzenli bildir)
- 4 seri: A izometrik gece dünyaları (ana), B meditasyon/beyin dalgası (neon halka, mandala), C prosedürel hipnotik döngü (dişli, kinetik kum, renk), D doğa illüstrasyonu (001 gibi). Her uzun videodan Shorts.
- Haftada 2 uzun + 3–4 Short. Takvim (güncel): H1 001 + 002 iso sokak (6 Ara); H2 003 karlı Noel iso (9–10 Ara, öne alındı) + 004 meditasyon #1 (yaratıcı, neon halka şart değil); H3 005 mekanik dişliler + 006 iso tren istasyonu; H4 007 meditasyon #2 + 008 karlı göl; ~2027-01-05 değerlendirme.
- Akış: demo → kullanıcı onayı → bulutta 1 sa → Claude kontrol + indirme → kullanıcı Studio'dan yükler/zamanlar.
- Kullanıcı (2026-12-04): Noel videosu 002'den hemen sonra (öne alındı). Meditasyon serisi illa neon halka değil: yaratıcı, yapılmamış, izlemesi keyifli olsun. Kullanıcı sadece yükler; **ne zaman paylaşacağını Claude söyler** (yayın tarihi/saatini her video için açıkça ver).
- Kullanıcı v2 sokak demosunu "çok iyi" buldu; tek istek: arka plan müziği daha duyulur olsun.

## Yeni gelir fikirleri (2026-12-04, Claude kararı; SaaS/B2B yok)
- **1 (ana): "Dusk Atlas Desk" Steam uygulaması.** Iso gece şehri masaüstünde canlı. Her odak saati şehre yeni bir bina/ışık ekler (Forest uygulamasının mekaniği, ama gece şehri). Sahne kullanıcının şehrindeki gerçek hava ve saate göre değişir: dışarıda yağmur varsa sahnede de yağar. Ekranın altında küçük mod (Bongo Cat tarzı). Ücretli ($4,99) + sahne paketleri. YouTube videoları reklam görevi görür, açıklamaya Steam linki eklenir. Emsal: Spirit City Lofi Sessions, tahmini ~$2,5M; Bongo Cat ücretsiz olduğu için zarar etti, bu yüzden ücretli. Kullanıcının işi: Steamworks hesabı, $100, vergi ve kimlik. Steam sayfası erkenden "yakında" olarak açılır, istek listesi toplanır.
- **2 (test): "İsminin ninnisi": kişiye özel piksel gece sahnesi (Etsy dijital hediye; bebek/çocuk, sevgili).** İsim, `ses.py` müziğinin tohumu olur, yani her isimden farklı bir melodi çıkar. Pencerede/tabelada isim yazar, evcil hayvan ve mevsim seçilir. Çıktı: animasyon + canlı duvar kâğıdı + 1 saatlik ninni. Form doldurulur, GitHub Actions render eder.
- **3 (büyüme): etkileşimli 7/24 canlı yayın, "izleyicilerin yaşadığı şehir".** Her üyenin adıyla bir pencere yanar ve şehir üye sayısıyla büyür. Sohbetten hava değiştirilebilir. YPP'den sonra Super Chat. Sunucu gerekir.
- Ek kazanç (aynı render'dan): Spotify/DistroKid albüm (melodili olsun, "gürültü" sayılırsa ödeme 1/5'e düşer); Adobe Stock döngüleri (TR için Payoneer gerekli).
- Sıra: 003 Noel'den sonra Desk prototipi.
- **GÜNCELLEME (2026-12-04, kullanıcı):**
  - Steam için $100 şu an YOK. Kullanıcının App Store + Google Play geliştirici aboneliği var. Microsoft Store bireysel hesap ücretsiz (Eyl 2025).
  - Site: her şey **ascdijital.com** üzerinden (atikalip.com kullanıcının çalışan işi, ona dokunma). Cloudflare hesabı açılabilir.
  - Etsy YOK. İsim ninnisi = mobil uygulama + YouTube'da isim videoları (huni).
  - Cloudflare 7/24 YouTube canlı yayını yapamaz (Workers uzun süre ffmpeg çalıştıramaz). Canlı yayın fikri iptal; yerine ascdijital.com'da ortak şehir (Cloudflare Pages + Workers + D1, ücretsiz katman).
- **Yeni plan:**
  - Tek "Dusk Atlas" evreni, tek kod: (1) "Ninni" mobil uygulaması; (2) ascdijital.com'da web Desk + ortak şehir; (3) aynı kod Microsoft Store'a; (4) Steam sonra, para gelince.
  - İsim videoları ayrı kanalda, çocuklara yönelik ("made for kids"). Sınırlı sayıda (en popüler ~100 TR + EN isim). Her isim farklı sahne ve melodi üretsin (seri üretim cezası riski).
  - İsim söyleyen ses (TTS fısıltı) kalitesi önce test edilecek.
- **Kullanıcı (2026-12-04, 2):**
  - Kabul edilenler: Microsoft Store, Boğaz piksel yavaş TV, ortak şehrin mobil oyunu, ninnide Gemini API ile fısıltı sesi.
  - ascdijital.com içeriği değişebilir; **alt alan adlarına dokunma**. Cloudflare hesabı açık, ascdijital zaten bağlı.
  - Noel acil değil.
  - Ek kanallar (video için kullanılabilir): @aseckostudio, @Kozmikbakis, @ElMisterioCientifico.
  - **Ana istek:** her şeyi Claude API ya da tarayıcıyla yapsın; kullanıcı ~%1 dokunsun (sadece onay ya da Claude'un hiçbir yolla yapamadığı şeyler).
  - Sadece kullanıcının görebildiği **komuta merkezi / "ofis"**: kim ne yapıyor, ne ne durumda, sırada ne var, kullanıcının yapması gereken var mı. Canlı olarak takip edilebilmeli.
- **Para Ofisi (YAPILDI 2026-12-04):** https://ofis.ascdijital.com. Cloudflare Pages projesi `para-ofisi` (pages.dev adresi Türkiye'den engelli, özel alan çalışıyor).
  - Kod `ofis/` klasöründe: `public/index.html` + `functions/_middleware.js` şifre kapısı (env `OFIS_SIFRE`; şifreyi kullanıcı biliyor).
  - Veri `ofis/durum.json`: raw GitHub'dan okunur; push edilince ofis güncellenir. Canlı iş durumu ve indirme linkleri GitHub API'den gelir.
  - Deploy: `cd ofis; npx wrangler@4 pages deploy public --project-name para-ofisi --branch main` (env: CLOUDFLARE_API_TOKEN, CLOUDFLARE_ACCOUNT_ID=a5d202dfc145ffdd3a0aa67cb45135d4).
  - **Her iş sonrası `durum.json`'u güncelle:** senin_isin, yuklenecekler, gunluk.
- **API anahtarları:** `../../OYUN/GoJump/imza/` (cloudflare, google/gemini_key, play/admob, apple p8, codemagic). GitHub'a ASLA koyma; gerekirse GitHub/Cloudflare secret yap.
  - Cloudflare token: Pages + DNS var; Workers, D1 ve Access yok.
- **Yeni ana kol (2026-12-04): web oyun fabrikası.** Tek HTML5 oyun → Playgama (YouTube Playables, MSN, Samsung, 15+ portal; geliştiriciye %50–90) + Yandex Games (TR dokümanı var) + Telegram Mini App (Stars) + Play/App Store (GoJump hattı). İlk oyun: gece şehri kurma (idle).
- **Bilim simülasyon kanalları:** @ElMisterioCientifico (ES) + @Kozmikbakis (TR). Aynı gerçek simülasyon görüntüsü + Gemini anlatım; slayt/stok görüntü YOK.
- **Dini kanal "Nur Gecesi" (@nurgecesi, 2026-12-22 açıldı):** ayrı TR kanal (Dusk Atlas'a karıştırma: kitle/algoritma). İçerik: uyku öncesi Kur'an (Mülk, Yasin, Vakıa, Ayetel Kürsi) + piksel gece camii sahneleri + TR meal; kandil/Ramazan özel; umre/hac adım adım piksel rehber. Marka `nurgecesi/brand/` (make_brand.py, logo, banner, kanal_aciklamasi.txt). Hedef: Miraç Kandili (~5 Oca 2027) ilk video; Ramazan ~8 Şub 2027.
  - Tilavet yapay zekaya OKUTULMAZ. Kaynak: everyayah.com ayet dosyaları (lisans net değil; kanal para kazanmadığı için risk düşük, yükleme sırasında Studio telif kontrolüne bak). Uzun vade: kendi hafız kaydı (YPP "tekrar kullanılan içerik" riski). Kullanıcı YouTube'dan ses indirmeyi önerdi: YAPMA (ToS).
  - **ÇEŞİTLİLİK KURALI (kullanıcı 2026-12-22, sinirli):** her video farklı format + yer + görsel stil + ses + hafız. "Yağmur + okuyan amca + altyazı" formülü tekrar YOK; görünür "ortak temel/şablon" YOK. Plan ve konu havuzu: `nurgecesi/PLAN.md` (18 format: siyer minyatür çizgi film, kâğıt kesik kıssalar, Mesnevi suluboya, yağlı boya sohbet, Diyanet kaynaklı hüküm Shorts, hat yazılan dualar, ebru meal, Esmâ tezhip, tesbih sayacı, çocuk uyku hikâyesi…). Peygamber/ehl-i beyt/sahabe ÇİZİLMEZ. Hadis sadece kaynaklı, hüküm sadece Diyanet. n001 yayında; n002/n003 silindi; eski cami çıktıları (n004, d001–d004, ns01–06) KULLANILMAZ.
  - **KULLANICI (23 Ara): her video çizgi film/sahne olmak zorunda değil.** Güzel arka plan + dua / ayet / hadis (kaynaklı) / Kur'an gibi SADE formatlar da denenecek; çok farklı şey dene, istatistiğe (panel YouTube/IG) bakıp tutana ağırlık ver.
  - Kullanıcı: ilk videolar ~30 dk (1 sa değil); 3–4 video birden, kullanıcı 2 gün arayla planlar. "Sahneler çocuksu olmasın."
  - Hat: `iso/tilavet.py hazirla --okuyucu X --parca 36 --parca 2:255 ... --cikti iso/tilavet/nNNN.json` (ayet zamanlaması + Elmalılı meal altyazısı) → `uret.py iso/sahneler/cami.json iso/videolar/nNNN_x.json --tilavet iso/tilavet/nNNN.json --ek iso/taslak/nNNN.json` → push → iso_uzun.yml. `ses.py` cfg.tilavet varsa `tilavet.karisim` (ayetler + şadırvan/rüzgâr; ortam yagmur/kar). Müzik YOK. `yt.dil:"tr"` → txt tek dil.
  - Sahne `iso/sahneler/cami.js`: havada duran maket (yıldızlı gök kameraya bağlı düzlem), kubbe+2 minare+şerefe ışıkları, revak + kandil ışığında Kur'an okuyan amca (sallanır, sayfa çevirir), şadırvan, kedi; `mahya` (≤~10 harf), `ortam` cami/yagmur/kar; meal altyazısı kameraya bağlı katman.
  - Dua videoları: `iso/dua/dNNN.json` planı (tilavet + Gemini TTS + boşluk) → `tilavet.py plan --plan ... --cikti iso/tilavet/dNNN.json`. TTS sesleri `iso/dua/ses/*.ogg` (repoya girer, önbellek). Anahtarlar: SADECE ücretsiz 3 (`DİĞER/Claude Sesli Kitap/cikti/_anahtarlar.json`, ucretli:false) + GoJump; ücretli (ReklamSes) sadece ücretsizler tükenince ve GÜNDE EN FAZLA 20 TL (~30 dk TTS sesi) (kullanıcı 2026-12-22); dolarsa ertesi gün ücretsizlerle devam. Model gemini-3.8-flash-tts, tek çağrı ≤~8 dk ses. Ses: Algieba (erkek), Sulafat (kadın, çocuk duası).
  - TTS baş/son cızırtısı (kullanıcı fark etti): `temizle/kenar_temizle` düzeltir. 22 Ara'da d001–d004 + ns01–ns06 ESKİ kodla işlendi → bitince `iso/ses_yenile/<x>.txt` (satır satır adlar) push et → `ses_yenile.yml` sadece sesi yeniler.
  - Teslim: videolar D:\NurGecesi (C dolu). Yardımcı dosyaları sil, sadece yüklenecekler kalsın; kullanıcı yükleyince siler.
  - Okuyucu her videoda farklı (farklılık): n001 Abdulbasit (Yasin+Fetih), n002 Hani Rifai (Secde+Mülk+Vakıa, yağmur), n003 Muhammed Eyyub (Rahmân+Müzzemmil..., kar), n004 Minşavi (İsrâ, mahya MİRAÇ). Miraç Kandili 4 Oca 2027 Pzt akşamı.
  - **İlk 12 video ÜRETİLDİ (2026-12-22)**: `iso/videolar/y01..y12`, takvim `nurgecesi/PLAN.md` §C + `D:\NurGecesi\YAYIN_PLANI.pdf` (24 Ara–15 Oca, 21:00). Sahne modülleri (her biri tek videoya özgü stil): minyatur, hat, kagit, kapadokya, tezhip, ebru, mirac, suluboya, yagliboya, yildiz, gecelambasi. 1280x720 + `buyut:"yumusak"`, `altyazi:false` (metin sahnenin içinde), `thumb.hazir:true` (kapak yazısını sahne çizer). Plan bölüm tipleri: tts / tilavet / meal / bosluk.
  - **DURUM 2026-12-22 akşam (YENİ SOHBET BURADAN):** Teslim klasörü D:\NurGecesi, dosya adları yayın sırası: `NN - tarih - ad.mp4/.jpg/.txt`, Shorts `SNN - tarih - Short.mp4`. Plan = `D:\NurGecesi\YAYIN_PLANI.html` (`python nurgecesi/plan_html.py --bekle <kodlar>` ile yeniden üret; yüklendi varsayılanları dosyada). Kullanıcı 01,02,03,04,07'yi yükledi (yayında/planlı; DOKUNMA). 05,06,09,10,11,12 altyazılı yeniden render bulutta → `python nurgecesi/indir_uzun.py` indirip eskisinin üstüne yazar (commit sha'ları `indir_hedef.txt`); sonra plan_html'i `--bekle` olmadan çalıştır. Shorts: `iso/nur_shorts/partiN.json` (yeni dosya push → `nur_short.yml` → "shorts" release; `nur_short.py`), S01–S03 hazır; S04–S12 kalan (her uzun videodan 1, uzundan 1 gün sonra 19:00; `indir_short.py`'deki ISTE listesini güncelle). Altyazı: `altyazi:true` + `altyaziStil` (font, boy, renk, kenar, cizgi, yan, marj, italik, kalin, konum, etiket:false); her videoda farklı stil.
  - Bulut hataları (çözüldü): altyazılı videoda `.ass` dosyaları parts/'a düşüp concat'i bozuyordu (artık sadece mp4); ebru damlasında 0/0. Birleştirme hatası olursa `hata` release'inde `<ad>_hata.txt`. Aynı adla yeniden render: dosyayı sil → push → geri ekle → AYRI push (tek push'ta GitHub değişiklik görmez).
  - **DURUM 2026-12-23:** Teslim klasörü alt klasörlü: `D:\NurGecesi\videolar|metinler|gorseller` (indir_uzun/indir_short/plan_html buna göre). Plan HTML'de sekmeler (Yüklenecekler / Yüklenenler), "📁 Klasörü bağla" + "Klasörden sil" (File System Access API). Kullanıcı 01–04 + S01–S03'ü yükledi, 01–04'ü sildi. 05–12 yeni altyazılı halleri indi (09 minyatur t=0 hatası düzeltildi). Yeni format F10: `t01_tesbihat` (sahne `tesbih.js`, 3B kehribar tesbih sayacı, tilavetsiz) + ST1/ST2 Shorts (`iso/nur_shorts/parti2.json`; özel tarihli Short alanları: etiket, tarih, gun, saat, uzun_no, dosya, altyazi). Yayın 23 Ara: uzun 20:00, ST1 21:00, ST2 22:30.
  - **23 Ara akşam:** kullanıcı t01 + ST1 + ST2'yi YÜKLEDİ ve klasörden sildi (YouTube günlük yükleme sınırı çıktı; çözüm: Studio → Ayarlar → Kanal → Özellik uygunluğu → Gelişmiş özellikler → video doğrulaması, QR'ı telefonla okut).
  - **SIRADAKİ: Instagram @nurgecesi** (kullanıcı açınca haber verecek). Kullanıcı: IG hesabı aç → profesyonel (içerik üreticisi) → Facebook sayfası "Nur Gecesi" + bağla. Claude: hesabı Meta işletmesine/system user'a ekle (insta secim'deki app "Ati Secim Hikaye" ID 2607249023021787, token `../insta secim/imza/ig_token.txt`, yükleme yöntemi = video_url, video KV/Worker'dan sunulur; ayrıntı insta secim CLAUDE.md git HEAD), IG user ID al, profil (logo/açıklama/YouTube linki). İçerik: her gün 21:00 1 Reel (Shorts + uzun videodan 60–90 sn kesit), haftada 2–3 kaydırmalı dua kartı; zamanlama bulutta (Worker cron, kapsayıcı 24 saat geçerli). Sonra yeni videolar (lofi tasavvuf → soru-cevap Shorts → yaşanmış hikâyeler → Berat Kandili ~22 Oca).
  - **KULLANICI (2026-12-23):** t01 TTS "robotik" bulundu. Kural: (1) her TTS üslup talimatlı ve doğal; kısa tekrarlar 10–15'lik akış halinde tek çağrıda, tek tek kesip döndürme YOK; (2) TTS opus ≥64k (40k'dan yükselt); (3) sıcak sesler: Charon, Algieba, Sulafat (Umbriel zayıf). (4) **Bundan sonra arka planda çok kısık, belli belirsiz müzik** (kendi sentez: ney benzeri uzun notalar + makam pedi) anlatım/dua/hikâye videolarına; **tilavet bölümlerinde müzik otomatik susar** (tilavet.karisim'e eklenecek, sonraki videoda yaz).
  - TTS notu: kısa metinde (tek kelime zikir) Gemini üslup talimatını SESLİ OKUR → kısa metinleri talimatsız (uslup boş) üret; tekrarlı zikir = metni 5 kez yazıp sessizliklerden kes.
  - Kullanıcı fikir havuzu `nurgecesi/PLAN.md` §F (lofi tasavvuf odak, soru-cevap, sohbet, tasavvuf dinletisi, yaşanmış hikâyeler, mevlit/meclis). Sıra: Instagram hesabı (Nur Gecesi Reels; insta secim'deki paylaşım yöntemine bak) → yeni videolar (önerilen: lofi tasavvuf → soru-cevap Shorts → yaşanmış hikâyeler → Berat Kandili ~22 Oca).
  - **TELİF KARARI (2026-12-22):** everyayah tilavetli TÜM videolara Content ID hak talebi geliyor (tilavetsiz 03 Mesnevî temiz). Bundan sonra hikâye/anlatım videolarına tilavet KOYMA; ayet gerekirse Türkçe meali anlatıcı okur. Tam tilavet videoları (Mülk, Miraç vb.) azınlıkta kalır, gelir beklenmez. Mevcut 12 video olduğu gibi kalır (kullanıcı: 'bozma').
  - n001'e Content ID hak talebi geldi (Abdulbasit kaydı): ceza değil, o videonun geliri hak sahibine. İtiraz etme. Para kazanan kol = kendi anlatımımız.
  - Elenen: AI hatim/dua satışı (dinen geçersiz, aldatma), vekâleten namaz/oruç, ortak hatim uygulaması (pazar dolu: Ortak Hatim, Hatim Dua, Hatemât, Online Hatim, E-Hatim).
- Elenenler:
  - Roblox: Türkiye'de Ağustos 2024'ten beri engelli.
  - Sesli kitap: Google Play otomatik anlatımı Türkçe desteklemiyor; YouTube'da "inauthentic" riski var.
  - Steam: $100 yok.
  - Etsy.
- Uyku dışı aday: gerçek veriyle piksel "yavaş TV" (ör. İstanbul Boğazı gemi trafiği; AIS verisi, aisstream.io). Hem kanala video hem siteye canlı.

## Yol haritası
1. [x] Kanal adı, marka, açıklama, anahtar kelimeler
2. [x] Repo + senkron (`GitHub-Gonder.bat` / `GitHub-Al.bat`)
3. [x] Video motoru + demo (v2: dağ, bulut, sis, kulübe, bloom).
4. [x] Uzun video altyapısı (paralel parça render) + küçük resim (thumbnail) üretici + başlık/açıklama üretici
5. [x] 001 yayında (4 Ara); 002 programlı (6 Ara 21:00)
6. [ ] 30 günlük test: 10 adet 1 saatlik video (farklı sahneler) + 10 Short
7. [ ] 30. gün değerlendirmesi: gösterim, tıklama oranı (>%4 iyi), izlenme süresi → büyüt / değiştir / bırak

## Şu an neredeyiz (2026-12-04 ~17:00, iş PC'si) — YENİ SOHBET BURADAN BAŞLAR
- **KULLANICI HER ŞEYİ YÜKLEDİ (2026-12-04):** 001, 002 (6 Ara 21:00 planlı), s001, s002; açıklamalar ve TR çeviriler yapıldı. Aşağıdaki eski "hatırlat/yükle" notları GEÇERSİZ.
- **KURAL (kullanıcı kızdı):** Kullanıcıya yapılmış iş önerme. Emin değilsen yapıldı say ya da ofise "Yaptım" düğmeli görev koy. Teknik dil (yml, commit, release) gösterme; sade Türkçe.
- **Ofis v2 yayında:** sayfalar Ofis/Deneyler/Videolar/Takvim/Günlük; hareketli piksel ofis (`ofis/public/sahne.js`); 12 deney `durum.json`'da. "Yaptım" düğmesi `/api/tamam`, KV bağlanana kadar 501 döner (kayıt tarayıcıda kalır).
  - YAPILDI: yeni token `imza/cloudflare/token_ofis.txt`.
    - Yetkiler: Workers, KV, D1, Pages (tüm hesap); DNS ve Workers Routes sadece ascdijital.com.
    - Bundan sonra deploy'da bunu kullan.
  - KV `para-ofisi-kayit` (id 4af95b043f764e7f8fe8b7e7fb68c81c), Pages'e `KAYIT` olarak bağlı. Anahtar `tamamlar` = kullanıcının "Yaptım" ve "cevap" kayıtları. **Her sohbette oku.**
  - `git credential` ile GitHub token almak güvenlik kontrolünce ENGELLENDİ; deneme.
- **Kullanıcı kararı (2026-12-04):**
  - Zamanlı bulut Müdür ve ofise "iş ver" kutusu İSTEMİYOR. İşleri sohbetten yazar.
  - Web oyununa henüz başlama; kullanıcı yeni sohbette ne yapılacağını söyleyecek.
- **Yeni sohbet başlangıcı:**
  1. Bu dosyayı oku.
  2. KV `tamamlar` kaydını oku (kullanıcının "Yaptım" ve cevapları): `curl -H "Authorization: Bearer $(cat imza/cloudflare/token_ofis.txt)" https://api.cloudflare.com/client/v4/accounts/a5d202dfc145ffdd3a0aa67cb45135d4/storage/kv/namespaces/4af95b043f764e7f8fe8b7e7fb68c81c/values/tamamlar`
  3. Kullanıcının isteğini yap.
  4. İş bitince `ofis/durum.json`'u güncelle ve push et: ozet, senden, deneyler.adimlar, videolar, takvim, gunluk. Sadece html/js değişince ofisi yeniden deploy et.
- **12 deney ve durumları** `ofis/durum.json` → `deneyler`. Kullanıcı ikisini onayladı: web oyunları, bilim kanalları (ES @ElMisterioCientifico + TR @Kozmikbakis). @aseckostudio'ya dokunma.
- Önerilen sıra (Claude): 1) web oyunu #1 Gece Şehri; 2) 003 Noel (9 Ara 21:00 yayın); 3) bilim bölüm 1 (ES+TR); 4) fizik Shorts; sonra Boğaz, Telegram, mobil, MS Store, stok.
- **001 Quiet Lake** (numpy motoru, göl): **YAYINDA (2026-12-04).** TR başlık: "Alacakaranlıkta Sessiz Göl | Cırcır Böcekleri ve Su Sesi | 1 Saat Uyku ve Rahatlama".
- **002 Rainy Night Café Corner** (iso motoru, yağmurlu sokak, 1 sa) **HAZIR**, İndirilenler'de: `DuskAtlas_hazir_002_rainy_street.mp4` (1,9 GB) + `.jpg` (YENİ piksel kapak; "hazir" release'indeki jpg ESKİ kapak, kullanma) + `.txt`.
  - **YÜKLENDİ, 6 Aralık Pazar 21:00 TR'ye programlandı (2026-12-04), Studio'da "Planlandı" doğrulandı.** Yerel mp4 kullanıcı tarafından silindi; kopya "hazir" release'inde. Yayından sonra kullanıcıya hatırlat: Altyazılar → Türkçe başlık/açıklama (txt'de).
  - Kontrol edildi: kareler iyi, süre tam 1 sa. Ses ortalama -25 dB (biraz kısık); ses.py kazancı 0.85'e çıkarıldı (sonrakiler için).
- **2026-12-07:** 002 yayında; kullanıcı 002 TR çeviri + s001→002 bağlantısını YAPTI. 003 Noel sahnesi YAZILDI (`iso/sahneler/noel.js/.json`, `cfg.ortam:"kar"` → ses.py rüzgâr+çan, `muzik.ses:"celesta"`; uret.py kar ise `can` olayları üretir). Demo İndirilenler'de (`DuskAtlas_demo_iso_noel.mp4`), kullanıcı onayı bekleniyor. Taslak `iso/taslak/003.json` (kapak test edildi, iyi). Onay gelince: `python iso/uret.py iso/sahneler/noel.json iso/videolar/003_christmas_snow.json --sure 3600 --tohum 3 --ek iso/taslak/003.json` → push. Yayın 10 Ara Perşembe 21:00. Kar parçacıkları bitrate'i artırır (demo crf18 28 Mbps); 1 sa'te 4M maxrate'te kare kalitesini kontrol et. `indir.ps1` kullanıcının sildiği eski videoları baştan indirir: tek dosya için doğrudan curl kullan.
- **(Eski not) 003 karlı Noel gecesi (iso motoru)**, hedef yayın 9–10 Aralık (Noel arama dönemi). Kullanıcı Noel'i öne aldı.
  - Yeni sahne modülü `iso/sahneler/noel.js` (+ `noel.json`): `sokak.js`'i kopyalayıp dönüştür. Kar yağışı (yağmur çizgisi yerine yavaş, sallanan piksel tanecikler; zeminde kar örtüsü, çatılarda kar), Noel ışıkları (tente/pencere kenarında yanıp sönen renkli ampuller; yumuşak, ani parlama yok), süslü ağaç (meydanda ya da vitrinde), çelenk, sıcak pencereler, şemsiyesiz/atkılı yayalar, belki kardan adam, bacadan duman.
  - Ses: rüzgâr + kar sessizliği (yağmur yok), uzak çan, `cfg.muzik` Noel havası akorlar (telifli melodi YOK, kendi melodi) + belki çelesta/çan tınısı; binaural hafif.
  - Akış: yerel kare kontrol (`node iso/kaydet.js noel --kare ...`) → 1 dk demo (`iso.yml` workflow_dispatch input `sahne: noel` ya da varsayılanı değiştir) → kullanıcıya göster → `uret.py` ile 1 sa → push → `iso_uzun.yml`.
  - DİKKAT: `iso_uzun.yml` video adımı `node iso/kaydet.js sokak --v ...` sabit "sokak" geçiyor; sahne modülü cfg.sahne'den yüklendiği için sorun yok ama `uret.py` çıktısında `"sahne": "noel"` olmalı (taban JSON'da `ad: noel`).
  - `uret.py`'deki kamera planları (`planlar`) sokak sahnesine göre; Noel sahnesi farklı yerleşimse taban JSON'a `planlar` ekle. Olaylar (araba/yaya/damla) sahneye uymuyorsa noel.js içinde karşılığını yaz ya da boş bırak.
- **SHORTS (2026-12-04 başladı):** kullanıcı "bugün 2 Short, sonraki günlerde de Short" dedi. Seslendirme YOK (niş ses+görüntü; Gemini TTS gereksiz).
  - Araç: `iso/shorts/<ad>.json` YENİ eklenince `iso_short.yml` → "shorts" release (`short_<ad>.mp4` + `.txt` başlık/açıklama). Iso sahnesi `"dikey": true` → 360×640, kaydet.js 3x neighbor → 1080×1920. `"motor": "numpy"` ise `engine/render.py` (width 1080, height 1920, duration 30 → dusk→night timelapse).
  - s001_sokak (36 sn, döngü, figür+tente), s002_gol (30 sn, gün batımı → yıldızlı gece timelapse). İkisi de 4 Ara'da yayınlanacak.
  - Yükleme: Studio'da Short'a "ilgili video" olarak uzun videoyu bağla (s002 → 001; s001 → 002 6 Ara'da yayına girince).
  - s001/s002 kullanıcı isteğiyle ETİKETSİZ (test). Sonrakilerde `short.tags` (+ isteğe bağlı `title_tr`, `description_tr`) yaz; `iso/short_txt.py` txt'ye koyar.
  - "İlgili video" özelliği için kullanıcı kimlik doğrulamasına gönderdi (2026-12-04, ~24 sa).
  - Fikir havuzu: her uzun videodan 1–2 dikey kesit + timelapse; sonra kinetik kum / dişli döngüleri.
- **Sonra:** 004 meditasyon serisinin ilki (kullanıcı: illa neon halka değil, yaratıcı/yapılmamış/izlemesi keyifli). Sonra 005 mekanik dişliler/hipnotik döngü, 006 iso tren istasyonu, 007 meditasyon #2, 008 karlı göl. Shorts: her uzun videodan 30 sn dikey kesit (henüz araç yok; 640×360'tan 202×360 orta kesit → 1080×1920 neighbor).
- **Her video için kullanıcıya yayın tarihi/saati açıkça söyle** (kullanıcı sadece yükler). Haftada 2 uzun video, ~2–3 gün arayla, 21:00 TR.
- **Durum takibi:** girişsiz GitHub API saatte 60 sorgu. `curl https://api.github.com/repos/AtiGameStudio/dusk-atlas/actions/workflows/iso_uzun.yml/runs?per_page=1`, işler: `.../actions/runs/<id>/jobs?per_page=30`. Sınır dolarsa web sayfasından `aria-label` oku. Bekleme için arka planda döngü (`run_in_background`), ön planda `sleep` engelli.
- Yerel ffmpeg: `C:/Users/ASUS/AppData/Local/Programs/Python/Python314/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe` (kare alma, ses seviyesi ölçme için).
- **Yedek yapay zeka (2026-12-04):** Claude limiti bitince kullanıcı VS Code'da **Kilo Code** eklentisini kullanır. Ayar: `~/.config/kilo/kilo.jsonc` (CLAUDE.md'yi okur, `imza` yasak). Modeller: Gemini Flash (varsayılan, ücretsiz, kullanıcının anahtarı), Nemotron 3 Ultra (OpenRouter ücretsiz), GLM 5.4 / 5.3 Flash (OpenRouter, ücretli; kredi gerekir). OpenRouter anahtarı `imza/openrouter/api_key.txt`. Ona küçük işler verilir; büyük işler Claude'da. Kullanıcı OpenRouter'a para YATIRMAYACAK (DeepSeek/GLM yok). Copilot Free hesapta açık ama VS Code'da "Sorry, something went wrong" (log: not licensed); çıkış-giriş işe yaramadı, sonra tekrar denenecek. Kilo'yu kullanıcı zayıf buldu.
- Kullanıcı "yeni sohbet aç" önerisinden hoşlanmadı: sohbet zaten yeniyse önerme; sadece gerçekten çok uzamışsa söyle.

## Iso motoru (piksel izometrik, Three.js) — nasıl çalışır
- `iso/index.html?s=<sahne>&v=<videolar/x.json>&t=<sn>&kapak=1`: sahne modülü `iso/sahneler/<cfg.sahne>.js` `kur(cfg)` → `{canvas, ciz(t)}`. 640×360 çizilir, ffmpeg neighbor 3x → 1920×1080. Her şey t'ye bağlı (deterministik).
- `iso/kaydet.js <sahne> [--v videolar/x.json] [--kapak] --kare 3,20 --cikti <klasör>` (PNG) ya da `--cikti x.mp4 --ses x.wav --bas --son --crf --maxrate`. Yerelde GoJump'taki puppeteer-core + Chrome; bulutta SwiftShader. Yerelde kare ~1,5 sn.
- `sokak.js` yapısı: `bina()` (pencere ızgaralı cephe dokusu + emissiveMap), `kaldirim()`, `direk()` lamba, `agac()`, durak, `araba()`, `yaya()`, kedi, `yansima()` (ıslak zemin titrek ışık şeridi, kameraya döner), yağmur (LineSegments shader, `yog` yoğunluk), halkalar (InstancedMesh), tente damlası, rögar buharı, figür (nefes, bakış, yudum). Son işlem: bloom + dither/palet (`PIKSEL`).
- cfg alanları: `sure, fps, kamera [[t,az,el,hx,hy,hz,zoom]...] (son=ilk → döngü), araba [[t,şerit,renk]], yaya [[t,z,yön,hız,sıra]], damla [t], yudum [t], yagmur [[t,yoğunluk]], pencere [başla,bitir] (komşu pencereler söner), ustSon, muzik {bpm,tohum,akorlar,olcek,yogunluk,pad,bas,seviye}, binaural [taşıyıcı,fark,kazanç], thumb {kamera,yagmur,lines,x,y,badge,t|plan}, yt {title,title_tr,description,description_tr,tags}`.
- `iso/ses.py <cfg> <wav>`: 60 sn bloklar + 4 sn örtüşme (1 sa ≈ 18 dk bulutta), olaylar cfg'den (görüntüyle senkron). Müzik: FM e-piyano + pad + bas + IR yankı; melodi akor başına tohumlu (deterministik).
- `iso/uret.py <taban.json> <videolar/NNN.json> --sure 3600 --tohum N --ek taslak/NNN.json`: olayları/kamerayı/yağmur eğrisini saate yayar; thumb.t'yi plan adından bulur.
- `iso/kapak.py <cfg> <kare.png> <jpg> <txt>`: kare `--kapak` moduyla alınır (thumb.kamera, yaya/araba gizli); yazı 640×360'ta yumuşatmasız piksel font + 2x neighbor + sıcak parıltı, sol üst karanlık köşe, sağ alt küçük "1 HOUR". Başlık >100 karakterse hata.
- Workflow: `iso.yml` (iso/** push, videolar/taslak hariç) → "demo" release'e `iso_<sahne>.mp4` + 4 kare. `iso_uzun.yml` (YENİ `iso/videolar/*.json` push) → 20 paralel parça (crf 22, maxrate 4M; 1 sa ≈ 1,9 GB, 2 GB sınırına yakın) + extras (kapak, txt, ses) → merge → "hazir" release. Toplam ~45–60 dk.
- Kapak kuralı (iso): videonun atmosferini yansıt; büyük beyaz yazı/koyu bant/soldurma YOK (kullanıcı "kötü" dedi). Yakın, sıcak-soğuk kontrastlı kadraj, figür görünür.

## Video fikirleri (sıra = öncelik)
1. **001 Quiet Lake**: göl + kulübe, alacakaranlık → gece, uyku. HAZIR (numpy motoru, stil a).
2. **[HAZIR = 002] Yağmurlu gece sokak köşesi, piksel izometrik** (stil c, yeni Three.js motoru `iso/`): dükkân ışığı, neon tabela, ıslak zemin yansıması, yağmur, bankta oturan küçük figür, ara sıra geçen araba/otobüs farı. Ses: yağmur + uzak şehir uğultusu + ara sıra damla. Amaç: "lofi rain" uyku/odak. Önce 1 dk demo, beğenilirse 1 saat.
3. Yağmurlu kulübe penceresi (içeriden cama yağmur, sıcak lamba).
4. Gece treni penceresi (akan şehir ışıkları, ray sesi). İzometrik versiyonu da olabilir: küçük istasyon maketi.
5. Yağmurda araba ön camı (silecek, far yansımaları).
6. Karlı göl / kış varyasyonu (001'in kış hali, farklı ses: kar, ateş çıtırtısı).
7. İzometrik mini dünyalar serisi: kiraz çiçekli balkon + akşam lambası; deniz feneri; dağ kulübesi; gece kütüphanesi. Her biri ayrı video, stil c.
8. Diğer stil denemeleri: PS1/düşük poligon (b), yağlı boya (d), piksel sanat (e). Her videoda tek stil.
9. **Meditasyon / beyin dalgası serisi (kullanıcı istedi, 2026-12-04):** kanalın eski 45 dk delta videosu gibi: ambiyans değil, meditasyon odaklı ses (delta/teta/alfa, binaural ya da isokronik) + sürekli dönen/nefes alan hipnotik geometri (daire, halka, mandala; yavaş, ani olay yok). Başlıkta sağlık iddiası yok. Eski video: https://www.youtube.com/watch?v=DriBm0twzyg (koyu zeminde mavi neon iç içe halkalar, tünel). Kullanıcı: illa neon halka değil, yaratıcı ol.
- **Shorts** (büyüme kolu, 30–60 sn): uzun videoların 30 sn'lik kesitleri + fizik simülasyonu / kinetik kum / hücresel büyüme. Her Short uzun videoya yönlendirir.
- 30 günlük test hedefi: 10 uzun video + 10 Short; sonra tıklama oranı ve izlenme süresine göre stil seçimi.

## İndirme
- `Videolari-Indir.bat` → `araclar/indir.ps1`: GitHub release'lerindeki (`hazir`, `demo`) videoları Windows **İndirilenler** klasörüne `DuskAtlas_<etiket>_<dosya>` adıyla indirir. Zaten inmişleri atlar; önizleme karelerini indirmez.
- Kullanıcı: "masaüstüne falan sakın klasör açma". Yeni klasör oluşturma, İndirilenler'e indir.
- Render bitince Claude bu PC'de indirmeyi kendisi yapar (aynı script).

## Senkron (GoJump ile aynı yapı)
- `GitHub-Gonder.bat`: iş bitince; değişiklikleri kaydeder ve GitHub'a yollar.
- `GitHub-Al.bat`: işe başlarken; son hali indirir. Gönderilmemiş yerel değişiklik varsa önce onları kaydeder.
- Asıl iş `araclar/github.ps1` içinde. Video/ses dosyaları gönderilmez (güvenlik kontrolü var).
- Yeni PC: GitHub → Code → Download ZIP → aç → `GitHub-Al.bat`. Klasörü GitHub'a kendisi bağlar.
- Claude da aynı işlemleri kendisi yapar; bat dosyaları kullanıcı için.
