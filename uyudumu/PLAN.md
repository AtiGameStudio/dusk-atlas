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

## Şu an
- **Kullanıcı (1 Oca):** "diğer videoları da hep böyle araştırma yaparak düşünerek paylaşalım." Her yeni konu için önce ölçüm (aynı sorudaki videoların izlenmesi) ve kaynak; partinin gerekçesi (ölçülmüş mü, tahmin mi) kullanıcıya kısaca söylenir.
- `yatak` sonunda söz verildi: sıradaki uzun "bebeğin seni gerçekte nasıl görüyor".
- Eski One Screw Left videolarının hepsi gizli (silinmedi; `arge/osl_gizle.py ac` geri açar). Türkçeleri Asecko'ya gidiyor: `asecko/PLAN.md`.

## Kaldığı yer (1 Oca 2027, 16:15)
- **Tempo: günde 2 video** (kullanıcı; bir süre sonra 1'e iner), 12:30 ve 20:00. YÜKLENDİ ve planlandı: 2–7 Oca arası her gün 2 (uzun `yatak` 2 Oca 20:00, gerisi Short). Kimlikler `videolar.json`. SIRADA: 8 Oca'dan ay sonuna yeni parti; her gün 2, içinde en az haftada 2 uzun (gaz çıkarma, kahvaltı, ne zaman konuşur, doğum nasıl başlar).
- **SES DENEMESİ (kullanıcı, 1 Oca):** kucak Reel'indeki Sulafat "AI gibi duruyor". Yüklenenlere DOKUNMA. Sonraki partide önce `Kore` (güçlü, sert), sonra `Leda`. Denenecek: okuma üslubu, duraklar, konuşma dili. Önce üslup talimatının sesli okunmadığını dinleyerek doğrula. `ses.py` içindeki tek anlatıcı kilidi deneme için açılacak, kazanan belli olunca yeniden kilitlenecek.
- **Instagram:** 2–9 Oca planlı: Reel 13:00, kaydırmalı ya da ikinci Reel 20:30. Özel gönderiler `ig/sut.js`, `ig/yuru.js`, `ig/uclu.js` (beşik, bez, ek gıda). Reel dosyası 25 MB altı olmalı, büyükse `cikti/ig/<ad>_ig.mp4`.
- **Ses hakkı:** ücretli anahtar çalışıyor (`UCRETLI=1`), günde model başına ~100 istek, 11:00'de yenilenir. Biten, ücretsiz 3 anahtarın hakkıydı.
- Üretim: `bash uyudumu/toplu.sh <ad...>` seslendirip çizer → `kapi.py video` → kare tablosuna bak → kapak (Short'ta ilk kare) → `kapi.py onay` → `nurgecesi/uy.py yukle`. Küçük whisper sağlam sesin yerine TV jeneriği yazarsa `ses.py` orta modele dinletir.
- Tutma gerekçesi: diş, yürüme, konuşma, ek gıda, süt ölçülmüş aramaya dayanıyor; kucak, tat, beyin, ses, öfke tahmin. 8 Oca'da karşılaştır.
- Klip kuralı: `klip.py al` lisansı okur, `kare` ile çizime hazırlar. Klip başlangıcı `kbas` (`bas` liste başlığı ve sayaç başı). `101140`ın ilk 9 saniyesinde yeşil perde kalıntısı var. Başlık yüze binmez; yüz alttaysa `ustte: true`.
- **YENİ SOHBETTE İLK İŞ:** (1) 20:30 süt gönderisi çıktı mı (`ig.py liste`) ve ilk rakamlar; (2) 8 Oca sonrası partinin konularını ölç, kaynakları doğrula; (3) Kore ile tek Short okut, doğal duruyor mu dinlet, sonra Leda; (4) üret, denetle, planla. Kanaldaki 2018'den kalma boş canlı yayın kaydı kullanıcının isteğiyle silindi.
- Ofis: bulut toplayıcı artık her turda tek hesap çeker (`yayinci/index.js`, `/calis?hepsi` hepsini zorlar); `as` her saat :40'ta.
