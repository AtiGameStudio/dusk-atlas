# Dusk Atlas ve diğer kanallar: proje hafızası

Her sohbette otomatik okunur, bu yüzden KISA kalmalı (hedef 15 KB altı). Eski ayrıntıların tamamı [HAFIZA_ARSIV.md](HAFIZA_ARSIV.md) dosyasında: baştan sona OKUMA, gereken kelimeyi Grep ile ara. Yeni durum yazarken "Şu an" bölümünü DEĞİŞTİR, altına ekleme; biten işin notunu arşive taşı.
Repo HERKESE AÇIK: anahtar, şifre, kişisel bilgi, aile işi buraya yazılmaz (onlar PC'deki özel hafızada).

## Kullanıcı ve çalışma şekli
- Türkçe, samimi ("abi", "kanka"). Kısa, sade, teknik terimsiz cevap. Plan anlatırken ne, nasıl, neden açık yazılır; geçiştirme.
- Kullanıcı onaylayıcı; karar, plan ve uygulama Claude'da. Onay bekleme, deneme gösterme, kaliteyi kendin kontrol et. Soru sorarsa önce cevapla.
- Kullanıcıya yalnız Claude'un yapamadığı kalır (giriş, şifre, telefon/kimlik doğrulama). Yapılmış iş önerme. Terminal komutu verme.
- "Ne durumdayız" / "devam": ÖNCE `araclar/github.ps1 al` çalıştır (öteki PC daha yeni olabilir) ve bu dosyayı yeniden oku, sonra "Şu an"dan sürdür, BÜTÜN kanalları kontrol edip anlat.
- **Chrome:** sekmeyle iş biter bitmez, başka işe geçmeden kapat. Önce API/curl.
- İş PC'si zayıf, SolidWorks açık olabilir: ağır render bulutta, yerelde düşük öncelik ve TEK iş (29 Ara'da 4 paralel kayıt PC'yi dondurdu, kullanıcı kızdı). Uzun kaydı kullanıcı başındayken başlatma. Ev PC'si ~21:00'de açık.
- Masaüstüne klasör açma, İndirilenler'e video koyma (kullanıcı istemedikçe).
- Kişisel Facebook'ta paylaşım YOK. Asecko kişisel hesaptır: habersiz abone olma/çıkma YOK. Video silme YOK (gizlenir).
- KİŞİSEL klasörü, 3D baskı dosyaları ve SolidWorks'e dokunma: silme, taşıma yok.
- Yayına çıkan her metinde `insan-gibi-yaz`, logo/kapak/isimde `antialgorithm` becerisi.
- Dürüst ol, gelir garantisi verme. B2B/SaaS istenmiyor.

## Hedef ve ağırlık
- Hedef: tüm kanallar toplam ayda en az $1000 (12 ay sabır).
- Ağırlık (29 Ara arge kararı): One Screw Left %40 (tahta kasaba simülasyonu), Nur Gecesi %30 (uzun Osmanlı mahallesi uyku hikâyesi + IG dua Reel), Dusk Atlas %15 (saf frekans), Asecko %10 (kasabanın Türkçesi), Noor ve Bakakaldın %5. Abonelik sözleri ve kanıt: VIRAL_ARGE.md "İnsan neden abone olur?". Hiçbir kanal KAPATILMAZ. Facebook'a ayrı emek yok.
- **Uzun video temposu:** One Screw Left haftada 1–2, Nur Gecesi 1, Dusk 1–2; Asecko'ya simülasyonların Türkçesi. Tempo kaliteyi düşürürse azalt, şablon seri üretim yapma. 6 simülasyonda hiçbiri 5.000 izlenmeyi geçmezse biçim değişir.
- Tutana öncelik ver ama her kanalda haftada en az 1 yeni biçim dene. Tutmayan format 2 haftada bırakılır. Kuyruk hep 7–10 gün ileri dolu.
- YouTube şartı 1 Şub 2027'den sonra: 1000 abone + 8000 saat (Shorts sayılmaz). One Screw Left 1460 abone / 501 saat, Dusk 255 / 940 (28 Ara).
- DONDU (1 Mart'a kadar): yeni ürün, ürün tanıtımı, Pinterest, dublaj, yeni kanal. BEKLİYOR, kullanıcı açmadan başlama: Ramazan serisi ("yaklaşınca konuşuruz"), stok video, Amazon kitap, duvar kâğıdı. RAFTA: kandil/cuma sitesi, isimli dua. Boingbot web, seçimli hikâye oyunu, RouteNote sırada (arşiv: "YENİ YOLLAR").

## Kanallar (kod → ne)
- **ng** Nur Gecesi TR YouTube. Tutan: hayvan/mucize kıssası Short'ları, dua. Uzunlar 0–38. Plan `nurgecesi/PLAN.md`.
- **IG @nur_gecesi**: uygulanabilir DUA Reel'i tutuyor (1300–2060); kıssa Reel'i ve kaydırmalı kart 0–8. Reels 18:00–21:00 arası dönüşümlü saatte. Yorum turu günde 5–8 (önce hangi hesabın açık olduğuna bak), takip 3–5.
- **en** Noor at Night: Short'ta hayvan kıssası öne.
- **da** Dusk Atlas: izlenmenin çoğu YouTube araması ("hipnoz müzikleri", "delta dalgaları", "uyku hipnozu"). Haftada 1 Türkçe arama + 1 saf frekans + 1 sıcak sahne; yağmurlu iso sahne iyi. Kullanıcının asıl sevdiği SAF frekans sesi. Her videoya yağmur koyma. TR başlık çevirisini aranan kelimeyle yaz (`yt_ceviri.py`).
- **ase** @aseckostudio: `asecko/PLAN.md` ÖNCE OKU. Soru → nesil nesil GERÇEK öğrenme → net sonuç ("X. nesilde yaptı"). Bağlanmayan şaşırtmaca yok; her video ayrı biçim, ton, tasarım. IG karşılığı hesap kodu `ati`.
- **dv** One Screw Left / Dört Vida: `dortvida/PLAN.md` ÖNCE OKU. Şimdi ana iş haftada 2 uzun İngilizce simülasyon. Her videoda bir kırmızı vida; düz hikâye anlatan Short istenmiyor. Gerçekçi minyatür biçimi `maket/` (bulutta Blender).
- **bk** Bakakaldın @bakakaldin (eski Kozmonope Bilim, 7 abone, 28 Ara'da baştan kuruldu): `bakakaldin/PLAN.md` ÖNCE OKU. Burası Claude'un OYUN ALANI (kullanıcı): farklı format, farklı içerik, yepyeni fikir dene, çekinme. Ana fikir: deney izleyenin üstünde yapılır. Haftada 3 Short; Asecko/OSL simülasyonu buraya konmaz. Eski 28 video açık KALIR, gizlenmez (kullanıcı). Yükleme `nurgecesi/bk.py`. İlk Short `bk_top` 29 Ara 18:00.
- **Yeni çocuk çizgi filmi** (kanal hazırlıkta, $1000 hedefinin parçası): her şeyi GİZLİ depoda, `ozel/` klasöründe; önce `ozel/*/PLAN.md` ve `HAFIZA.md` oku. Adı, senaryosu, görüntüsü bu açık repoya YAZILMAZ. `ozel/` yoksa `araclar/github.ps1 al` çalıştır.

## İçerik kuralları
- **VİRAL ÖNCELİĞİ (kullanıcı 28 Ara, MUTLAKA):** Short/Reel üretmeden önce [VIRAL_ARGE.md](VIRAL_ARGE.md) oku ve uygula. Özü: olay ilk karede başlar, 5–8. sn yeni terslik, son kare başa bağlanır, "bunu kime gönderir?" cevabı olur, 6–15 sn sürüm de denenir. Ölçüm `araclar/tutma_egrisi.py nurgecesi`.
- Her video farklı biçim, stil, ses; ortak şablon görüntüsü yok. "AI slop" yok, stok/slayt yok.
- Dini: âyet/hadis sadece kaynaklı (numara hadis-api ile kontrol), hüküm sadece Diyanet. Peygamber, ehl-i beyt, sahabe ÇİZİLMEZ. Tilavet yapay zekâya okutulmaz; anlatım videosuna tilavet koyma (telif). Alev/ateş kullanma. Vekâleten ibadet satışı yok.
- Sağlık iddiası yok. Başlık en fazla 100 karakter. Uykuda ani/parlak olay yok.
- Short: ilk kare siyah değil, ≤58 sn; kadrajı 0/8/22. sn karelerinden kontrol et (kalite kapısı kadrajı GÖRMEZ). Yazı güvenli alanı x 60–930, y 190–1420.
- TTS: üslup talimatını sesli okuyabilir, tek kelimelik çağrı bozuk ses verir → Whisper ile (`device="cpu"`) kelime kontrolü şart. Yalnız listedeki 3 ücretsiz anahtar. Yetmezse GoJump anahtarı: hesap ÖN ÖDEMELİ, otomatik yükleme kapalı, para bitince durur (1 Oca sayfada görüldü; kullanıcı 250 TL ekledi, bakiye 275 TL, "kullanabiliriz"). Kullanmadan önce aistudio.google.com/billing sayfasında bunun hâlâ böyle olduğuna bak; bakiye YÜKLEME, borçlandırma yok. Aylık sınır ihtiyaç kadar açılabilir (kullanıcı 31 Ara; şimdi 275 TL).
- Dusk Short'larında `title_tr` ve `description_tr` mutlaka.

## Komutlar
- Kontrol: `python nurgecesi/kanal_rapor.py 28` (5 YT kanalı + yorumlar), `python nurgecesi/ig_rapor.py ng|ati 20`, `yt.py liste`, `ig.py liste|log`, `dv.py liste`. (`yt_liste.py` yalnız NG gösterir.)
- YT kuyruğu: `python nurgecesi/yt.py ekle --ad <uzantısız> --yayin "YYYY-MM-DD HH:MM" --kanal ng|en|da --dil tr|en`; günde ~6 yükleme. Yerelden: `yt.py yerel`, `ase.py`, `dv.py yukle <ad> <mp4>`.
- IG: `python nurgecesi/ig.py ekle --kanal .. --tur reels|gorsel|kaydirmali|hikaye --dosya .. --zaman .. --metin-dosya ..`
- Uzun render: `iso/videolar/<ad>.json` push (her push'ta SADECE 1 yeni video) → "hazir" release. Short: `iso/nur_shorts/partiNN.json` push → "shorts". Yeniden render: sil+push, geri ekle+push. KALDI raporu `hata` release'inde.
- Minyatür: `maket/is/<ad>.json` push → "maket" release; bitirme `maket/teslim.sh`.
- Short değiştirirken eskisinin YouTube'daki planını da kaldır (yt:sira'dan silmek yetmez).
- Araçlar: `araclar/kare_tablosu.py`, `araclar/konu_ara.py`. FFMPEG = imageio_ffmpeg yolu. Arka plan eğitiminde `halay_egit.tamhiz()`.
- Bulut hatası maili gelirse GitHub Actions'a bak; girişsiz API saatte 60 sorgu.

## Altyapı
- Ofis paneli ofis.ascdijital.com: veri `ofis/durum.json` (push yeter); js/css değişirse `?v` artır + `cd ofis; npx wrangler@4 pages deploy public --project-name para-ofisi --branch main`. **Her iş sonrası güncelle.** Sınıf adında "ad" kullanma.
- Yayıncı worker `nurgecesi/yayinci/`; kuyruklar KV `para-ofisi-kayit` (id 4af95b043f764e7f8fe8b7e7fb68c81c; `ng:sira`, `yt:sira`, `yt:oauth[:kanal]`, `tamamlar`). KV ücretsiz yazma günde 1000: yeni düzenli yazma ekleme.
- Anahtarlar `../../OYUN/GoJump/imza/` (bu PC) ya da repo yanında `GoJump` (öteki PC). GitHub'a ASLA koyma. ascdijital.com'un diğer alt alanlarına dokunma.
- Shopier: 13 dijital ürün, otomatik PDF teslimi (arşiv: "ÜRÜNLER YAPILDI").
- Senkron: `GitHub-Al.bat`, `GitHub-Gonder.bat` (kullanıcı için). Gizli depo `ozel/` de aynı dosyalarla eşitlenir (kendi git geçmişi var: `git -C ozel ...`).

## Şu an (31 Ara 2026) — YENİ SOHBET BURADAN
- **ANNEYİM, SORUYORUM (eski One Screw Left; anne kanalı, 1 Oca):** `uyudumu/PLAN.md` ÖNCE OKU. En önemli 3 kanal: çizgi film, Nur Gecesi, bu. Kitle hamile kalmaya çalışandan okul öncesi anneye kadar. Kullanıcı bu kanalda bir şey isterse ÖNCE bilimsel/pazarlama araştırması, karar ona göre. Ay sonuna kadar iki yerde günde 3 paylaşım, parti parti: YouTube 13 Oca'ya, Instagram 14 Oca'ya kadar YÜKLÜ. **GERÇEK GÖRÜNTÜ ŞART, çizgi karakter YOK; çizim yalnız destek grafiği (kullanıcı, 1 Oca, kızdı).** Sırada: 2. partinin (10–13 Oca) çizimlilerini gerçek görüntülüyle DEĞİŞTİR, sonra 3. parti. Ağırlık 2–4 yaş çocuğu olan ANNEYE, çizgi filme yönlendirmek için. Ses denemesi: önce Kore, sonra Leda (kullanıcı Sulafat'ı "AI gibi" buldu; yüklenenler değişmez). `uyudumu/kapi.py` geçmeden yükleme yok. Instagram `as`. One Screw Left videoları gizlendi, Türkçeleri Asecko'ya taşınıyor (`asecko/tasi.py`). Aşağıdaki eski One Screw Left satırları geçersiz.
- **ÇOCUK ÇİZGİ FİLMİ (1 Oca 17:15, ANA İŞ, "devam" denince BURADAN):** 1. bölüm TR kanalda HERKESE AÇIK. 2. bölüm BİTTİ (12:05, denetimleri geçti), yayını kullanıcıya soruldu; ayrıntı `ozel/*/PLAN.md` "DEVAM SIRASI". **Çizim hep ÜÇ KOLDAN aynı anda: laptop + Colab + Modal (kullanıcı defalarca söyledi);** Modal'ın aylık hakkı tek bölümde bitirilmez, bölüm başına ~3 $. **Modal'da karttan ASLA para çekilmez** (kullanım sınırı 29 $, karttan çekim 0 $, yükseltme). Ses hakkı dolunca yarına bırakma, ücretli Pro modelinden okut (`pro_oku.py`). Ses denetimi ve çizimden önce bütün film denetimi zorunlu: hep aynı mekân olmaz. **Çizgi filmde yeni ya da değişen müzik, ses, söz, tasarım ve yayın kullanıcıya SORULMADAN yapılmaz: öneri sun, o seçsin (1 Oca, kızdı). Müzik bir kere yapılır.** İngilizce bölüm kullanıcının seçtiği şarkıyla yeniden yayında (1 Oca 14:03). 2. bölümün sesleri ve müziği kullanıcı onaylı, yayını SORULACAK. Haftada en az 1 BÖLÜM + Shorts. Giriş şarkısı her hikâyenin başında, kapak kalıbı sabit. Kullanıcı bölümü çocuğa izletiyor, yorumunu sor.
- **PLAN (29 Ara):** 16 Oca'ya kadar yeni Short YOK (kullanıcı isterse ayrı), emek uzuna. YÜKLENDİ: `osl_kasaba` tahta kasaba (SYGDQ3k4RDs, 2 Oca 19:00; notlar `dortvida/PLAN.md`), `ng_mahalle1` karda kapanan mahalle 45 dk (iPcxrDgxnZc, 6 Oca 21:00; dizi notu `nurgecesi/mahalle/PLAN.md`), kasabanın Türkçesi `as_kasaba` (tTDNZtJYn5o, Asecko 11 Oca 19:00). ETKİLEŞİMLİ DENEME (kullanıcı istedi, 29 Ara YÜKLENDİ): `osl_karar` seçimli kasaba, 3 karar 8 son (SarJL13WYtY, One Screw Left 9 Oca 19:00); `bk_sarma` 12 pencere (nKpx7gzAuaE, Bakakaldın 4 Oca 19:00); `bk_kara` gözünü kapat, Karakoncolos (_obya8C2yGA, 8 Oca 21:00). Araştırma `VIRAL_ARGE.md` sonunda; 360 derece bırakıldı. 12 Oca'da üçünü karşılaştır, tutanı çoğalt. `osl_karar`ın Türkçesi `as_karar` YÜKLENDİ (0BvXuu57nro, Asecko 18 Oca 19:00; eski kusurlu kopya _MAoaIafT48 gizli, plansız). Nur Gecesi "Ağustosta Kar" YÜKLENDİ (y9RKlyKSTDs, 13 Oca 21:00). SIRADA: yeni iş yok, kullanıcı diğer kanallar için yeni sohbet açacak (1 Oca). Mevcut takvimi bozma (kullanıcı).
- **Kuyruklar (29 Ara, YouTube'dan sayıldı):** Bakakaldın 14 Oca, Asecko 14 Oca, Dusk 15 Oca, One Screw Left Short'ları 15 Oca, NG ve Noor 16 Oca.
- `mk_gozluk` yüklendi (6s_8KQt0ni0, 29 Ara 17:30, TR altyazılı). Kullanıcı üretilen videoyu görmek İSTEMİYOR; kontrol Claude'da.
- **Rakam özeti (30 Ara):** Facebook'ta Reel 200–358, resimli gönderi 0–5, 1 takipçi → kuyruktakiler gider, sonrası KAPALI (kullanıcı): `ig.py ekle` artık Facebook'a kopyalamaz, özellikle istenirse `--fb`; verisi ofiste görünmeye devam eder. IG son 7 gün: ng 10.611 izlenme / 21 takipçi, ati 20.898 / 44; sorun takibe dönüş. YouTube 20–27 Ara: Nur Gecesi 6140 Short izlenmesinden net +13 abone (en iyi dönüş), One Screw Left 7465'ten +1, Asecko 7437'den ~0; Dusk 402 uzun izlenmeden 36 saat, yarısı aramadan.
- 31 Ara 11:00 bakıldı: `mk_gozluk` 1, `osl_park` (30 Ara 19:00 çıktı) 3 izlenme; ikisi de zayıf, 3 Oca değerlendirmesine. Studio'daki "Video işlenemedi" Eyfel satırı 25 Ara'nın bozuk kopyası (c3GqgttzUBQ), silmek kullanıcıya kaldı; asıl video nEBr7tm8IQo sağlam.
- `mk_sapka` yüklü (31 Ara 17:00), Türkçe sesi "Yayınlandı" (30 Ara kontrol edildi).
- 29 Ara 21:00 ilk Türkçe arama videosu (017 hipnoz müziği) → 3 Oca'da bak; 16 Oca sonrası Dusk üretimi buna göre.
- Arge bitti (28 Ara), sonuç VIRAL_ARGE.md. İLK UZUN SİMÜLASYON YÜKLENDİ: `osl_park` (oQDPzB0Br60, 30 Ara 19:00, 5:01, İngilizce). Üretim yolu ve sonuçlar `dortvida/PLAN.md` "1000 araba". SIRADA: aynı videonun Türkçesi (Asecko), sonra Asecko Short (iki açılış), sonra Nur Gecesi 7–12 sn tek dua.
- Türkçe 1000 araba (`as_park`, AxoPgaaU_A4) Asecko'ya YÜKLENDİ, 3 Oca 14:00.
- **BAKAKALDIN (kullanıcı 29 Ara'da iş PC'sinden devam edecek, "bu kanalı da büyütürüz"):** Google bağlantısı KV'de, öteki PC'de yeniden giriş gerekmez. `bk_top` (me3OJgYWY-o) yüklü. `bk_renk` (4y29NqI002s) yüklü, 31 Ara 18:00. 29 Ara'da 6 kısa oyun daha yüklendi (`bk_yumurta`, `bk_kasa`, `bk_salyangoz`, `bk_ilan`, `bk_golge`, `bk_dolmus`; 2–14 Oca, 8–20 sn, ses `bakakaldin/bk_kisa_ses.py`). Ek `bk_el` (TLCzC7Y-HIw) 29 Ara 15:00. Yeni üretim 16 Oca sonrası, önce rakamlara bak. SIRADA: ses filmi (boş ekran, olay yalnız sesle, sonda çizimi). Üretim: `iso/kaydet.js <ad> --v sahneler/<ad>.json --ses x.wav --cikti output/<ad>.mp4` (22 sn'lik Short ~2 dk) → metin `bakakaldin/videolar.json` → `bk.py yukle`.
- `as_su` (yorumdan gelen istek: su içmek) yüklü, iIDiWko5V84, 4 Oca 18:30, IG'de de; üretim `asecko/su/`. İngilizcesi `osl_su` 11 Oca; `osl_kosu` 13 Oca, `osl_sarkac` 15 Oca (ses `dortvida/arac/kisa_ses.py`).
- NG 10 sn'lik tek dua denemesi sırada: hastaya şifa duası, Ebû Dâvûd 3106 / Tirmizî 2083 (metin hadis-api'de doğrulandı), 7 kez okunur → 7 pencere tek tek yanar.
- IG'de 28 Ara "Kızı yardımcı istedi" kıssa/tesbih Reel'i 2502 izlenme, 42 kaydetme (en iyisi).
- 30 Ara 19:00 sonrası bak: `osl_park` izlenme ve ortalama süre (5 dk, planlanan 8–12 dk'dan kısa). Asecko IG "DUR deyince geri bastı" 14.574 izlenme (28 Ara): kanalın en iyisi, Short devamı bundan.
- 3 Oca toplu değerlendirme (IG'de 1 ve 7 Oca kıssa Reel'leri gerçek karşılaştırma). 10 Oca One Screw Left'in yalnız Short biçimine bakılır (uzuna geçiş kararı verildi). 16 Oca sonrası Dusk ve NG yeni üretim partisi.
- Asecko IG'de şubata planlı 3 Reel bilerek ertelendi, hata değil.
