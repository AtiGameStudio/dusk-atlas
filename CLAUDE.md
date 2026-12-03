# Dusk Atlas — proje hafızası

Bu dosya Claude'un bu projedeki kalıcı hafızasıdır. Her yeni sohbette okunur. Önemli karar verildikçe güncellenir ve `GitHub-Gonder.bat` ile GitHub'a gider; başka PC'de `GitHub-Al.bat` ile çekilir.

## Kullanıcı ve çalışma şekli
- Kullanıcı Türkçe konuşur. Sadece **onaylayıcı** olmak istiyor: tüm karar, planlama ve uygulamayı Claude yapar.
- Claude yapabildiği her şeyi kendisi yapar (dosya, git, script, gerekirse tarayıcı). Kullanıcıya sadece Claude'un yapamadığı işler verilir: hesaba giriş, şifre, YouTube'a yükleme, telefon/kimlik doğrulama.
- İki PC: iş PC'si (zayıf CPU, kasmasın: ağır render ve gereksiz tarayıcı işi yok) ve ev PC'si.
- B2B / SaaS fikirleri İSTENMİYOR. Odak: YouTube kanalından reklam geliri.
- Hedef: ayda ~$1000. Gerçekçi beklenti: para kazanma onayı 6–12 ay; garanti yok.

## Kanal
- Mevcut kanal yeniden markalandı: eski adı "Uyku ve Meditasyon" (@uykuvemeditasyonn). 251 abone, 1 video (45 dk delta dalgaları, 84B izlenme, müzik kullanıcının kendi eseri, telif sorunu yok).
- Yeni ad: **Dusk Atlas · Sleep & Meditation** (TR çeviri: Dusk Atlas · Uyku ve Meditasyon). Handle: @duskatlas (yedek @duskatlassleep). "Slow Hours" elendi: handle'ların hepsi alınmış.
- Dil: başlık ve açıklamalar İngilizce, Türkçe YouTube çeviri özelliğiyle eklenir. İkinci kanal yok.
- Telefon doğrulaması yapıldı: orta seviye özellikler etkin (15 dk+ video, özel küçük resim).
- Marka dosyaları `brand/` klasöründe: logo, banner, `kanal_aciklamasi.txt`, üretim scripti `make_brand.py`.

## İçerik formatı
- **Ana format:** 1 saatlik "evrilen dünya" videoları. Işık ve ses zamanla değişir: uyku için alacakaranlık → gece, odak için gece → şafak. Ses katmanı yavaşça yön değiştirir (3D/stereo), saatte bir sessiz ve karanlık küçük olaylar olur.
- **Büyüme kolu:** fizik simülasyonu ve hücresel büyüme Shorts'ları (abone getirir; Shorts izlenmesi 4000 saate sayılmaz).
- Kurallar:
  - Sağlık iddiası yok ("tedavi eder" yasak).
  - Her video gerçekten farklı olmalı (YouTube "inauthentic/seri üretim içerik" politikası).
  - Başlıklar aranan kelimeleri hedefler ("rain sounds for sleeping" vb.).
  - Uyku videolarında ani/parlak olay yok.

## Teknik plan
- Video motoru Python ile (numpy + ses sentezi), render GitHub Actions'da (public repo = ücretsiz, sınırsız dakika). Uzun videolar parçalara bölünüp paralel render edilir, sonra ffmpeg `-c copy` ile birleştirilir.
- İş PC'sinde ffmpeg kurulu değil; yerelde render yapılmaz.
- GitHub repo: https://github.com/AtiGameStudio/dusk-atlas (public).
- YouTube'a yükleme: şimdilik kullanıcı Studio'dan elle yapar. API ile otomatik yükleme ancak YouTube API denetiminden sonra (onaysız projelerin yüklediği videolar "gizli"de kilitli kalıyor).

## Motor
- `engine/render.py` + `presets/*.json`. Sahne: göl, alacakaranlık → gece (yıldız, ay, ateş böceği, su yansıması). Ses: brown noise, rüzgar (sağ-sol gezinir), kıyı suyu, gece cırcır böcekleri, yumuşak pad.
- Yerel önizleme (hafif): `python engine/render.py presets/demo_lake.json --preview <klasör> --scale 0.5`
- Render: `.github/workflows/render.yml`, engine/presets değişip push edilince otomatik çalışır. Video "demo" release'ine yüklenir: https://github.com/AtiGameStudio/dusk-atlas/releases/tag/demo

## Yol haritası
1. [x] Kanal adı, marka, açıklama, anahtar kelimeler
2. [x] Repo + senkron (`GitHub-Gonder.bat` / `GitHub-Al.bat`)
3. [~] Video motoru + 1 dakikalık "gün batımı → gece" demo, kullanıcı onayı
4. [ ] 30 günlük test: 10 adet 1 saatlik video + 10 Short
5. [ ] 30. gün değerlendirmesi: gösterim, tıklama oranı (>%4 iyi), izlenme süresi → büyüt / değiştir / bırak

## Senkron (GoJump ile aynı yapı)
- `GitHub-Gonder.bat`: iş bitince; değişiklikleri kaydeder ve GitHub'a yollar.
- `GitHub-Al.bat`: işe başlarken; GitHub'daki son hali indirir (gönderilmemiş yerel değişiklik varsa önce kaydeder).
- Asıl iş `araclar/github.ps1` içinde. Video/ses dosyaları gönderilmez (güvenlik kontrolü var).
- Yeni PC: GitHub → Code → Download ZIP → aç → `GitHub-Al.bat`. Klasörü GitHub'a kendisi bağlar.
- Claude da aynı işlemleri kendisi yapar (git push/pull); bat dosyaları kullanıcı için.
