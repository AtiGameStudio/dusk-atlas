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

## Karar kuralı
Her biçime ilk video; 7 gün sonra izlenme + izlenen yüzde. En iyi 2 biçim haftalık olur, haftada en az 1 yeni deneme sürer.

## Takvim (25 Ara 2026 – 15 Oca 2027) — 26 Ara'dan sonrası ÜRETİLMEDİ, sadece fikir
25 Ara as_kahve (yayında), as_klasor 18:30, as_katman 21:00 · 26 Ara 28 karelik film (4x7 renkli kare + ses) · 28 Ara sandalye evrimi (`asecko/fizik/sandalye.js`; şimdiki test çok kolay, iki çubukla dengede kalıp hile yapıyor: tekme/sarsıntı ekle) · 30 Ara müdür kapıdan çıkar · 1 Oca kendini bozan video (her cümlede gerçek JPEG yeniden kayıt) · 3 Oca tersten izle · 5 Oca desteksiz baskı (yerçekimi hesabı) · 7 Oca her 5 sn'de bir harf ölür · 9 Oca yanlış dilimleyici ayarını bul · 11 Oca ağır kelimeler köprüsü · 13 Oca yorumdan gelen senaryo · 15 Oca değerlendirme.
Elenen: Bluetooth adı (ezbere biliniyor), duvar mı dolgu mu (çok yapılmış), Excel 1900 (yapılmış).
Her fikir üretimden önce yenilik kapısından yeniden geçer.
