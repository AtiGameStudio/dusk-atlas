# Anneyim, Soruyorum: kanal planı (1 Oca 2027)

YouTube @anneyimsoruyorum (eski One Screw Left, id UCWDT4i6ZNNvKCmjtr52Bqdw, Google kaydı `yt:oauth:dv`, Studio'da üçüncü Google hesabı), Instagram @anneyim.soruyorum (hesap kodu `as`).
**En önemli 3 kanaldan biri** (çizgi film, Nur Gecesi, bu). Kitle: çocuk düşünen, hamile kalmaya çalışan, tüp bebek tedavisi gören, hamile, emziren, yenidoğan ve okul öncesi çocuğu olan anneler. Çocuklara yönelik DEĞİL.

## Çalışma kuralları (kullanıcı)
- **Yalnız bu kanal için:** kullanıcı ne isterse önce internetten bilimsel ve pazarlama araştırması yap, bulguyu ve önerini söyle, karar ona göre verilir. Hemen uygulama.
- **Anlatıcı:** yüklenenler Gemini `Sulafat`, model `gemini-3.8-flash-tts`. Sonraki partide `Kore`, sonra `Leda` denenir (aşağıda); kazanan seçilince yine tek anlatıcı.
- **Sıkı denetim:** bebek ve çocuk en hassas konu. `kapi.py` geçmeden `uy.py yukle` çalışmaz.
- Ocak sonuna kadar Short ve uzunla doldur, uzun mutlaka olsun. Her videoda yeni bir biçim dene, tutanda karar kıl. Aşırı yapay zekâ gibi görünmesin: gerçek görüntü öne.
- Yönlendirme (çizgi film vb.) hep açık "bizim / reklam" notuyla.

## Üretim sırası
1. `is/<ad>.json` yaz: paragraflar + `kaynak` (url + kaynaktaki cümle aynen) + `kaynaksiz` + gerekirse `uyarisiz`. Kaynak: NHS, AAP/HealthyChildren, CDC, WHO, PubMed (eutils ile özet çek). Kanıtı bulunmayan cümle yazılmaz.
2. `python uyudumu/kapi.py metin <ad>` → `python uyudumu/ses.py <ad>` (`UCRETLI=1` ön ödemeli anahtar; hak her gün 11:00'de yenilenir) → `node uyudumu/cek.js <ad>`.
3. Kapak `kanal/k_<ad>.jpg`: gerçek bebek/anne yüzü, parlak zemin, 3–5 kelimelik dev soru.
4. Yayın metni `videolar.json` (kaynak bağlantıları, "muayene yerine geçmez", yapay ses notu).
5. `kapi.py video <ad>` → BÜTÜN kare tablolarına ve kapağa gözle bak → `kapi.py onay <ad> "ne gördün"` → `nurgecesi/uy.py yukle <ad>`.
- Gerçek görüntü: `klip.py tara|tablo|al|bak|kare`. Mixkit'in "Restricted" klipleri YouTube'da YASAK, araç indirmez. Site hızlı istekte kilitler: yavaş git. Sahnede `{"tip":"tablo","klip":"49971","bas":3,...}`.
- Görüntü kuralı: çıplak çocuk yok; yüzüstü, yastıklı, yorganlı ya da koltukta uyuyan bebek yok; bebeğin yaşı söylenenle uyuşsun.

## Altyazı kararı (1 Oca, araştırıldı)
Short'ta hep gömülü. Uzunda gerçek görüntünün üstünde gömülü, liste/grafikte yok (orada yazı zaten var). YouTube altyazısı hepsinde. Kanıt: Discovery Digital Networks altyazılıda ilk 14 gün %13,48 fazla izlenme; Facebook %12 fazla izleme süresi (3playmedia.com). Uzunda gömülünün açılır kapanırdan iyi olduğuna kanıt yok, izlenme eğrisiyle bakılacak.

## Araştırmadan çıkan konular (`arge/`, ortanca izlenme)
6. ay kahvaltı 432B, gaz çıkarma 367B, ne zaman konuşur 359B, doğum nasıl başlar 202B, tuvalet eğitimi 196B, 1. ay gelişim 193B, geç konuşma 179B, emzirme süresi 176B, diş 152B, 3. ay 136B, yürüme 109B, uyku eğitimi 100B. Zayıf: saç dökülmesi, 2 yaş sendromu. Tutan kalıp: annenin ağzından yaşanan an, dev soru, uygulamalı gösterim, "sorunu yaz, sonraki video olsun". Uzun/Short oranı henüz kanıtlanmadı.
Kaynağı doğrulanmadan YAPILMAZ: tüp bebek, gebe kalma, mide bulantısı, saç boyama, hıçkırık, tuvalet eğitimi (NHS).

## KURAL: GERÇEK GÖRÜNTÜ (kullanıcı, 1 Oca 2027, kızdı)
- Videonun gövdesi gerçek çekim. Çizim yalnız anlatırken kullanılan grafik, sayaç, şema. **Çizgi karakterli sahne YOK** (`uy_aile.js` `iki`/`ezgi` artık kullanılmaz). Yapay zekâ işi olduğu belli olmayacak.
- Sıra: önce lisansı uygun görüntü, sonra konu. Görüntü yoksa konu değişir, çizime kaçılmaz. `kapi.py` en az %70 gerçek görüntü ister.
- Aşağıdaki araştırmada çizimli örnek tutmuş olsa da biçim değil KONU alınır.
- **DEĞİŞECEKLER:** planlı çizimliler şimdilik duruyor (kullanıcı), sonra gerçek görüntülüleriyle değişecek. Sıra: **(1) 2. parti, 10–13 Oca yayınından ÖNCE:** s_secenek, s_duvar, s_yemek, s_kres, s_tuvalet, s_rutin, s_telefon, s_corap, s_benim, s_hizli, s_aksan ; s_baba %84 gerçek, yalnız içindeki çizgi karakterli "dur" sahnesi değişecek. (2) 1. partinin çizimlileri: s_vurma, s_organ, s_tehdit, s_kosma, s_yastik, s_aglama2, s_aferin. Yenisi hazır olunca eskisi `uy.py gizle` ile plandan çıkar (silinmez), Instagram kuyruğundaki eşi de değişir.

## OCAK PLANI (1 Oca 2027 akşamı; kullanıcı: "Ocak sonuna kadar iki yeri de günde neredeyse 3 paylaşımla, parti parti doldur")
- **AĞIRLIK (kullanıcı, 1 Oca):** yalnız hamilelik anlatma. Kanalın asıl amaçlarından biri kendi çocuk çizgi filmimize yönlendirmek; bu yüzden her partinin yaklaşık üçte ikisi 2–3–4 yaş çocuğu olan ANNEYE. Video çocuğa değil anneye konuşur. Çizgi filmin adı bu depoya yazılmaz.
- Partiler: **1. parti 8–14 Oca**, 2. parti 15–21, 3. parti 22–31. Her parti öncekinin rakamıyla düzeltilir. Yeni çıkan videoya gün dolmadan "düşük" denmez (kullanıcı uyardı).
- Kullanıcı isteği: gerçek görüntü + altyazı + grafik + animasyon; "AI slop" yok; sınırları zorla, dene, konudan sapma.
- **Ölçüm (`arge/short_olc.py`, `short_suz.py`; yalnız Shorts araması, 1 Oca):** hafta hafta gebelik animasyonu 74M ve 44M, organların yer değiştirmesi 24,6M, yemek yemeyen çocuk TR 34M/8,8M, boğulma ilk yardım TR 6,4M, "neden tekme atar" 7,8M, karında duyduğu sesler 3,1M, doğarken bildikleri 2M, ateşte doğru/yanlış TR 1,8M, yenidoğan refleksleri TR 1,76M, yalancı sancı 1,7M, mukus tıkacı TR 1,4M, bal TR 1M. En çok izlenme ölçüsüdür, ortanca değil: tutmayanı göstermez.
- **ETİKET ARAŞTIRMASI (1 Oca, kullanıcı istedi; ham veri yalnız iş PC'sinde, `arge/etiket.json` 2079 video / 1180 kanal, `arge/kanal.json`):** abone getiren kalıplar:
  - "Aynı çocuk, iki anne / iki cümle", bölünmüş ekran (Bimo Çizgi: 7 Ara'da açıldı, 2.450 abone, 1,7M ve 1,5M izlenme). (Çizimli dizi yaptık, kullanıcı istemedi; konusu gerçek görüntüyle alınır.)
  - Beyaz zemin, büyük soru, tek çarpıcı görüntü, 9–11 sn (Dr. Lale Seren 5,2M / 3,3M / 2,9M).
  - Masrafsız oyun dizisi "1 yastıkla 8 oyun" (Beni Duyabilirsin: 193 videoda 58.700 abone, 3,5M); babayla oyun 2,6M; tuvalet eğitimi 1. gün 1,4M.
  - "Neden" sorusu (bebek parmağı neden bırakmaz 3,6M); ebeveynlik sahnesi (PDR Yol Haritam, 15M'a kadar); yürüteç 4,7M.
  - Instagram'da en çok GÖNDERİLENLER çizimli: duvarı çizen çocuk "görülmek ister" 146 bin paylaşım, neden vurur 78,5 bin, park tehdidi 68,4 bin, "…ister misin diye sormayı bırak" 57,8 bin, aynı cümle 4 çocuk 31,8 bin.
  - Gerçek çocuğun günlük hayatı da çok tutuyor ama bizde çocuk yok, yapılmaz.
- Zayıf gördüklerim: hep aynı anne ve bebek (Mixkit 499xx serisi), boş bordo liste/grafik ekranları.
- **Yeni görüntü kaynağı Coverr** (`coverr.py`): ticari serbest, kişi izni alınmış; yalnız isAiGenerated=false olanlar. İşaret bazen yanılıyor, yine gözle bak.
- Hazır kaynaklar: ağlama aksanı PubMed 19896378 · bebeğin hücreleri annede 27 yıl 8570620 · hıçkırık ve beyin 31677560 · uykuda hareket ve beyin 30504857 · uykuda gülme 377/383 aktif uykuda 32748500 · anne sesi 7375928 · bebek dili 32015127 · sebze 8–10 deneme 35895850 · diyafram 5 cm PMC4818213 · rahim 20. hafta göbek, 36. hafta kaburga merckmanuals · NHS ateş, doğum belirtileri, yemek seçme, hareketler · AAP refleks tablosu · NHS best-start-in-life hafta hafta boylar.

## Şu an
- **Kullanıcı (1 Oca):** "diğer videoları da hep böyle araştırma yaparak düşünerek paylaşalım." Her yeni konu için önce ölçüm (aynı sorudaki videoların izlenmesi) ve kaynak; partinin gerekçesi (ölçülmüş mü, tahmin mi) kullanıcıya kısaca söylenir.
- `yatak` sonunda söz verildi: sıradaki uzun "bebeğin seni gerçekte nasıl görüyor".
- Eski One Screw Left videolarının hepsi gizli (silinmedi; `arge/osl_gizle.py ac` geri açar). Türkçeleri Asecko'ya gidiyor: `asecko/PLAN.md`.

## Kaldığı yer (1 Oca 2027, 17:10)
- **Tempo: günde 3.** YouTube 12:30, 17:00, 20:00; Instagram 13:00, 17:30, 20:30. **1. ve 2. parti (24 Short) YÜKLÜ: YouTube 13 Oca'ya, Instagram 14 Oca'ya kadar dolu.** Kimlikler `videolar.json`. SIRADA: önce 2. partinin gerçek görüntülü yenilenmesi (yukarıdaki KURAL), sonra 3. parti (`parti6.py`): YouTube 14 Oca, Instagram 15 Oca'dan.
- 2. parti (`parti5.py`, `metin5.py`): iki seçenek, duvarı çizen çocuk, brokoli, kreş vedası, tuvalet 5 işaret, 405 anne uyku sırası, 2 dakika telefon, çorapla 5 oyun, paylaşmama, 9 dk hızlı çizgi film, ağlama ezgisi, babayla oyun.
- **3. parti fikirleri:** kutuyla/çarşafla oyun, kardeş kıskançlığı, bağırma, diş fırçalatma, araba koltuğu inadı, gece korkusu, 2 yaşta kaç kelime, hafta hafta meyve, uykuda gülme (32748500), hıçkırık, yalancı/gerçek sancı, refleksler; IG kaydırmalı ("6 cümle"); uzun: bebeğin seni gerçekte nasıl görüyor. Hepsi gerçek görüntüyle.
- Mixkit'teki yenidoğan kliplerinin hepsi "Restricted", kullanılamaz (1 Oca bakıldı). Kapak yüklemesi takılırsa `uy.py kapak <ad>`. **YAPILACAK (2 Oca 11:00 sonrası):** günlük YouTube hakkı doldu, beş kapak eksik: `s_tuvalet s_telefon s_benim s_hizli s_baba` → `uy.py kapak`. Günde en çok ~8 yükleme yap.
- **Anlatıcısız Short hattı:** `partiN.py` (senaryo) → `is/<ad>.json` → `bash uyudumu/onizle.sh <saniye aralığı> <ad...>` (tabloya bak) → `bash uyudumu/cek_toplu.sh <ad...>` (bitmesini bekle) → `kapi.py video` → tabloya bak → ilk kare kapak `kanal/k_<ad>.jpg` → `metinN.py` → `kapi.py onay <ad> "not"` → `nurgecesi/uy.py yukle <ad>` → `ig.py ekle --hesap as`. Karakter ve eşya sözlüğü `iso/sahneler/uy_aile.js`. Büyük yazı iki satırı geçmez.
- 2–4 yaş videolarında açıklamadaki `{CIZGI}` satırı gizli depodan dolar, adı buraya yazılmaz.
- **SES DENEMESİ (kullanıcı, 1 Oca):** kucak Reel'indeki Sulafat "AI gibi duruyor". Yüklenenlere DOKUNMA. Sonraki partide önce `Kore` (güçlü, sert), sonra `Leda`. Denenecek: okuma üslubu, duraklar, konuşma dili. Önce üslup talimatının sesli okunmadığını dinleyerek doğrula. `ses.py` içindeki tek anlatıcı kilidi deneme için açılacak, kazanan belli olunca yeniden kilitlenecek.
- **Instagram:** 2–9 Oca planlı: Reel 13:00, kaydırmalı ya da ikinci Reel 20:30. Özel gönderiler `ig/sut.js`, `ig/yuru.js`, `ig/uclu.js` (beşik, bez, ek gıda). Reel dosyası 25 MB altı olmalı, büyükse `cikti/ig/<ad>_ig.mp4`.
- **Ses hakkı:** ücretli anahtar çalışıyor (`UCRETLI=1`), günde model başına ~100 istek, 11:00'de yenilenir. Biten, ücretsiz 3 anahtarın hakkıydı.
- Üretim: `bash uyudumu/toplu.sh <ad...>` seslendirip çizer → `kapi.py video` → kare tablosuna bak → kapak (Short'ta ilk kare) → `kapi.py onay` → `nurgecesi/uy.py yukle`. Küçük whisper sağlam sesin yerine TV jeneriği yazarsa `ses.py` orta modele dinletir.
- Tutma gerekçesi: diş, yürüme, konuşma, ek gıda, süt ölçülmüş aramaya dayanıyor; kucak, tat, beyin, ses, öfke tahmin. 8 Oca'da karşılaştır.
- Klip kuralı: `klip.py al` lisansı okur, `kare` ile çizime hazırlar. Klip başlangıcı `kbas` (`bas` liste başlığı ve sayaç başı). `101140`ın ilk 9 saniyesinde yeşil perde kalıntısı var. Başlık yüze binmez; yüz alttaysa `ustte: true`.
- **YENİ SOHBETTE İLK İŞ:** ilk rakamlar (`uy.py liste`, `ig.py liste`), sonra sıradaki parti. Ses denemesi (Kore, sonra Leda) ÜCRETSİZ hakla, 11:00'den sonra.
- Ofis: bulut toplayıcı artık her turda tek hesap çeker (`yayinci/index.js`, `/calis?hepsi` hepsini zorlar); `as` her saat :40'ta.
