# Anneyim, Soruyorum: kanal planı (1 Oca 2027)

YouTube @anneyimsoruyorum (eski One Screw Left, id UCWDT4i6ZNNvKCmjtr52Bqdw, Google kaydı `yt:oauth:dv`, Studio'da üçüncü Google hesabı), Instagram @anneyim.soruyorum (hesap kodu `as`).
**En önemli 3 kanaldan biri** (çizgi film, Nur Gecesi, bu). Kitle: çocuk düşünen, hamile kalmaya çalışan, tüp bebek tedavisi gören, hamile, emziren, yenidoğan ve okul öncesi çocuğu olan anneler. Çocuklara yönelik DEĞİL.

## Çalışma kuralları (kullanıcı)
- **Yalnız bu kanal için:** kullanıcı ne isterse önce internetten bilimsel ve pazarlama araştırması yap, bulguyu ve önerini söyle, karar ona göre verilir. Hemen uygulama.
- **Tek anlatıcı:** Gemini `Sulafat`, model `gemini-3.8-flash-tts`. Açılış sorusunu da o sorar. `ses.py` başkasını reddeder.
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
- 1. parti: `yatak` (uzun, bebek neden yatağa koyunca uyanır), `s_aglama`, `s_gor`, `s_ses`. Metin ve kaynak GEÇTİ; ses 2 Oca 11:00'den sonra hepsi aynı modelle okunacak, görüntüler Mixkit klipleriyle yenilenecek, kapaklar yeniden yapılacak.
- `yatak` sonunda söz verildi: sıradaki uzun "bebeğin seni gerçekte nasıl görüyor".
- Eski One Screw Left videolarının hepsi gizli (silinmedi; `arge/osl_gizle.py ac` geri açar). Türkçeleri Asecko'ya gidiyor: `asecko/PLAN.md`.

## Kaldığı yer (1 Oca 2027, akşamüstü)
- Instagram'ın ilk gönderisi kuyrukta: "Sağdığım süt kaç saat dayanır?" (7 sayfa, 1 Oca 20:30, `uyudumu/ig/sut.js`). Yayından sonra `ig.py log` ile doğrula. İkincisi "Bebeğim ne zaman yürür?" 2 Oca 20:30 (`ig/yuru.js`).
- `yatak`, `s_aglama`, `s_gor`, `s_ses` görüntüsü gerçek kliplerle kuruldu ve gözle denetlendi (`node uyudumu/onizle.js <ad>...`, ses gerekmez). Eski tablolar çıkarıldı. SIRADA: 2 Oca 11:00 sonrası `UCRETLI=1 python uyudumu/ses.py <ad>` → `cek.js` → `kapi.py video` + `onay` → kapak → `uy.py yukle`.
- Klip kuralı: `klip.py al` lisansı okur ve sitenin Full HD düğmesinden indirir, `kare` ile çizime hazırlar. Görüntüde klip başlangıcı `kbas` (`bas` listenin başlığı ve sayacın başıdır). `101140`ın ilk 9 saniyesinde yeşil perde kalıntısı var.
- Başlık yüzün üstüne binmez: kutu altta, yüz alttaysa `ustte: true`.
