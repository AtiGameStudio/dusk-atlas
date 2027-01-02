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
- Hedef: tüm kanallar toplam ayda en az $1000 (12 ay sabır). YouTube şartı 1 Şub 2027'den sonra: 1000 abone + 8000 saat (Shorts sayılmaz).
- **En önemli üç kanal (kullanıcı, 1 Oca): çocuk çizgi filmi (ANA İŞ), Nur Gecesi, Anneyim Soruyorum.** Sonra Dusk Atlas, Asecko; Noor ve Bakakaldın az emekle. Hiçbir kanal KAPATILMAZ.
- Fikir, konu ve sıradaki iş için kullanıcı BEKLENMEZ: araştır, seç, yap (2 Oca). **Planlanmış videolar değiştirilmez**, yeni kural yeni videoya uygulanır.
- Uzun: Nur Gecesi haftada 1, Dusk 1–2, çizgi film haftada en az 1 bölüm. Tempo kaliteyi düşürürse azalt, şablon seri üretim yapma.
- Tutana öncelik ver ama her kanalda haftada en az 1 yeni biçim dene. Tutmayan format 2 haftada bırakılır. Kuyruk hep 7–10 gün ileri dolu.
- Yeni videonun rakamı gün dolmadan (YouTube'da 2–3 gün) yorumlanmaz.
- DONDU (1 Mart'a kadar): yeni ürün, ürün tanıtımı, Pinterest, dublaj, yeni kanal. BEKLİYOR, kullanıcı açmadan başlama: Ramazan serisi ("yaklaşınca konuşuruz"), stok video, Amazon kitap, duvar kâğıdı. RAFTA: kandil/cuma sitesi, isimli dua. Boingbot web, seçimli hikâye oyunu, RouteNote sırada (arşiv: "YENİ YOLLAR").

## Kanallar (kod → ne)
- **Çocuk çizgi filmi** (`cf` TR, `cfe` EN): her şeyi GİZLİ depoda, `ozel/` klasöründe; ÖNCE `ozel/*/PLAN.md` ve `HAFIZA.md` oku. Adı, senaryosu, görüntüsü bu açık repoya YAZILMAZ. `ozel/` yoksa `araclar/github.ps1 al`.
- **ng** Nur Gecesi TR YouTube. Tutan: hayvan/mucize kıssası Short'ları, dua. Uzunlar 0–38. `nurgecesi/PLAN.md`, mahalle dizisi `nurgecesi/mahalle/PLAN.md`.
- **IG @nur_gecesi**: uygulanabilir DUA Reel'i (1300–2060) ve tesbihli kıssa (2502, 42 kaydetme) tutuyor; düz kıssa ve kaydırmalı kart 0–8. Reels 18:00–21:00 arası dönüşümlü saatte. Yorum turu günde 5–8 (önce hangi hesabın açık olduğuna bak), takip 3–5.
- **as / dv** Anneyim, Soruyorum (YouTube @anneyimsoruyorum, eski One Screw Left; IG `as`): `uyudumu/PLAN.md` ÖNCE OKU. Kitle hamile kalmaya çalışandan okul öncesi anneye, ağırlık 2–4 yaş annesi, amaç çizgi filme yönlendirmek. Yeni videolar GERÇEK GÖRÜNTÜ, çizgi karakter yok; planlılara dokunma. Kullanıcı bu kanalda bir şey isterse ÖNCE araştırma. `uyudumu/kapi.py` geçmeden yükleme yok. Yükleme `nurgecesi/uy.py`.
- **ase** @aseckostudio: `asecko/PLAN.md` ÖNCE OKU. Soru → nesil nesil GERÇEK öğrenme → net sonuç ("X. nesilde yaptı"). Bağlanmayan şaşırtmaca yok; her video ayrı biçim, ton, tasarım. Eski One Screw Left videolarının Türkçesi buraya taşınıyor (`asecko/tasi.py`). IG hesabı `ati`.
- **da** Dusk Atlas: izlenmenin çoğu YouTube araması ("hipnoz müzikleri", "delta dalgaları", "uyku hipnozu"). Haftada 1 Türkçe arama + 1 saf frekans + 1 sıcak sahne. Kullanıcının asıl sevdiği SAF frekans sesi. Her videoya yağmur koyma. TR başlık çevirisini aranan kelimeyle yaz (`yt_ceviri.py`).
- **en** Noor at Night: Short'ta dua ve hayvan kıssası öne.
- **bk** Bakakaldın @bakakaldin: `bakakaldin/PLAN.md` ÖNCE OKU. Claude'un OYUN ALANI: yepyeni biçim dene. Ana fikir: deney izleyenin üstünde yapılır. Haftada 3 Short; Asecko simülasyonu buraya konmaz. Eski 28 video açık KALIR. Yükleme `nurgecesi/bk.py`.
- One Screw Left / Dört Vida KAPANDI (1 Oca, videolar gizli). `dortvida/PLAN.md` yalnız üretim tekniği için.

## İçerik kuralları
- **VİRAL ÖNCELİĞİ (kullanıcı 28 Ara, MUTLAKA):** Short/Reel üretmeden önce [VIRAL_ARGE.md](VIRAL_ARGE.md) oku ve uygula. Özü: olay ilk karede başlar, 5–8. sn yeni terslik, son kare başa bağlanır, "bunu kime gönderir?" cevabı olur, 6–15 sn sürüm de denenir. Ölçüm `araclar/tutma_egrisi.py nurgecesi`.
- Her video farklı biçim, stil, ses; ortak şablon görüntüsü yok. "AI slop" yok, stok/slayt yok.
- Dini: âyet/hadis sadece kaynaklı (numara hadis-api ile kontrol), hüküm sadece Diyanet. Peygamber, ehl-i beyt, sahabe ÇİZİLMEZ. Tilavet yapay zekâya okutulmaz; anlatım videosuna tilavet koyma (telif). Alev/ateş kullanma. Vekâleten ibadet satışı yok.
- Sağlık iddiası yok. Başlık en fazla 100 karakter. Uykuda ani/parlak olay yok.
- Short: ilk kare siyah değil, ≤58 sn; kadrajı 0/8/22. sn karelerinden kontrol et (kalite kapısı kadrajı GÖRMEZ). Yazı güvenli alanı x 60–930, y 190–1420.
- TTS: üslup talimatını sesli okuyabilir, tek kelimelik çağrı bozuk ses verir → Whisper ile (`device="cpu"`) kelime kontrolü şart. Yalnız listedeki 3 ücretsiz anahtar. Yetmezse GoJump anahtarı: hesap ÖN ÖDEMELİ, otomatik yükleme kapalı, para bitince durur (1 Oca sayfada görüldü; kullanıcı 250 TL ekledi, bakiye 275 TL, "kullanabiliriz"). Kullanmadan önce aistudio.google.com/billing sayfasında bunun hâlâ böyle olduğuna bak; bakiye YÜKLEME, borçlandırma yok. Aylık sınır ihtiyaç kadar açılabilir (kullanıcı 31 Ara; şimdi 275 TL; 2 Oca bakiye 217 TL, otomatik yükleme kapalı).
- Dusk Short'larında `title_tr` ve `description_tr` mutlaka.

## Komutlar
- Kontrol: `python nurgecesi/kanal_rapor.py 28` (5 YT kanalı + yorumlar), `python nurgecesi/ig_rapor.py ng|ati 20`, `yt.py liste`, `ig.py liste|log`, `uy.py liste`. (`yt_liste.py` yalnız NG gösterir.)
- YT kuyruğu: `python nurgecesi/yt.py ekle --ad <uzantısız> --yayin "YYYY-MM-DD HH:MM" --kanal ng|en|da --dil tr|en`; günde ~6 yükleme. Yerelden: `yt.py yerel`, `ase.py`, `bk.py`, `uy.py yukle <ad>`.
- IG: `python nurgecesi/ig.py ekle --kanal .. --tur reels|gorsel|kaydirmali|hikaye --dosya .. --zaman .. --metin-dosya ..`
- Uzun render: `iso/videolar/<ad>.json` push (her push'ta SADECE 1 yeni video) → "hazir" release. Short: `iso/nur_shorts/partiNN.json` push → "shorts". Yeniden render: sil+push, geri ekle+push. KALDI raporu `hata` release'inde.
- Minyatür: `maket/is/<ad>.json` push → "maket" release; bitirme `maket/teslim.sh`.
- Short değiştirirken eskisinin YouTube'daki planını da kaldır (yt:sira'dan silmek yetmez).
- Araçlar: `araclar/kare_tablosu.py`, `araclar/konu_ara.py`. FFMPEG = imageio_ffmpeg yolu. Arka plan eğitiminde `halay_egit.tamhiz()`.
- Kullanıcı başında değilken iş çok yavaşsa `araclar/hiz.ps1` (Windows arka plan işini yavaş çekirdeğe atıyor).
- Bulut hatası maili gelirse GitHub Actions'a bak; girişsiz API saatte 60 sorgu.

## Altyapı
- Ofis paneli ofis.ascdijital.com: veri `ofis/durum.json` (push yeter); js/css değişirse `?v` artır + `cd ofis; npx wrangler@4 pages deploy public --project-name para-ofisi --branch main`. **Her iş sonrası güncelle.** Sınıf adında "ad" kullanma.
- Yayıncı worker `nurgecesi/yayinci/`; kuyruklar KV `para-ofisi-kayit` (id 4af95b043f764e7f8fe8b7e7fb68c81c; `ng:sira`, `yt:sira`, `yt:oauth[:kanal]`, `tamamlar`). KV ücretsiz yazma günde 1000: yeni düzenli yazma ekleme.
- Anahtarlar `../../OYUN/GoJump/imza/` (bu PC) ya da repo yanında `GoJump` (öteki PC). GitHub'a ASLA koyma. ascdijital.com'un diğer alt alanlarına dokunma.
- Shopier: 13 dijital ürün, otomatik PDF teslimi (arşiv: "ÜRÜNLER YAPILDI").
- Senkron: `GitHub-Al.bat`, `GitHub-Gonder.bat` (kullanıcı için). Gizli depo `ozel/` de aynı dosyalarla eşitlenir (kendi git geçmişi var: `git -C ozel ...`).

## Şu an (2 Oca 2027) — YENİ SOHBET BURADAN
- **Çizgi film:** 1. bölüm TR+EN, 2. ve 3. bölüm TR yayında (3. bölüm 2 Oca 15:05). SIRADA 2. bölümün İngilizcesi: sözler ve kod hazır, ses okuma hakkı her gün 11:00'de yenilenir, kaldığı yerden sürer. Sonra 3. bölümden ikinci Short, 4. bölümün konusu (3. bölümün rakamına göre). **Modal'da karttan ASLA para çekilmez** (Ocak'ta ~20 $ kredi kullanıldı, sınır 29 $: ay sonuna kadar büyük çizim laptop + Colab). Müzik ve karakter sesleri kilitli.
- **Anneyim, Soruyorum:** günde 3 paylaşım. YouTube 16 Oca 20:00'ye, Instagram 17 Oca 20:30'a dolu, planlılara DOKUNMA. 3. parti (gerçek görüntü) 9 video oldu. Instagram'da ortalama izlenme 3 sn: `s_dans` bilerek 12 sn, 18 Oca'da uzunlarla karşılaştır. SIRADA aynı partiye yeni konular.
- **Asecko:** 15 Türkçe Short çizildi ve kontrol edildi (`output/tasi/`, yalnız bu PC'de). Dördü YouTube + IG'ye planlı (15–18 Oca). Kalan 11'i günde en çok 4: `ase.py yukle as_<ad>`, IG `ati`; tarihleri `asecko/videolar.json`da (19–29 Oca). `dv_derin` IG için küçültülecek (32 MB). Uzunlar (`osl_gol, osl_turk, osl_bira, osl_lig1–3`) sonra.
- **Kuyruklar dolu:** NG ve Noor 16, Dusk 15, Bakakaldın 14, Asecko 18 Oca. Mevcut takvimi bozma. Öbür kanalların yeni partisi 16 Oca sonrası için, rakama bakarak.
- **Bakılacaklar:** 3 Oca toplu değerlendirme (IG 1 ve 7 Oca kıssa Reel'leri, 017 hipnoz müziği, `as_park`). 8 Oca anne kanalı konuları. 12 Oca etkileşimli denemeler `bk_sarma` (4 Oca) ve `bk_kara` (8 Oca); 21 Oca `as_karar` (18 Oca). 13 Oca sonrası NG mahalle dizisi (iPcxrDgxnZc 6 Oca, y9RKlyKSTDs 13 Oca).
- **Rakamlar (2 Oca):** NG 22 abone, IG 22 takipçi, en iyi Reel 3033. Anne IG'de ilk Reel 1106. Asecko YT 55, IG 45 takipçi, en iyi 14.671. Bakakaldın 9 abone, Short'lar 1238–1476 (`bk_el` %115 izlenme). Dusk 254 abone. Noor 8. Sorun: izlenme var, takibe dönüş az.
- Sıradaki fikirler: NG 10 sn'lik tek dua (şifa duası, Ebû Dâvûd 3106 / Tirmizî 2083, 7 kez okunur → 7 pencere yanar). Bakakaldın ses filmi (boş ekran, olay yalnız sesle, sonda çizimi). Asecko IG'de "DUR deyince geri bastı"nın devamı.
- Kullanıcı üretilen videoyu görmek İSTEMİYOR (çizgi film hariç); kontrol Claude'da. Facebook'a kopya KAPALI, istenirse `--fb`.
- Bilinen, hata değil: Asecko IG'de şubata planlı 3 Reel; Studio'da bozuk Eyfel kopyası c3GqgttzUBQ (silmek kullanıcıda).
