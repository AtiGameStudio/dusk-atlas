# YouTube Uzun Süreli Odaklanma & Arka Plan Ekranları: 100 Fikir & Sıfır Token İle Üretim Rehberi

Bu doküman, VS Code üzerinde **Claude Code** kullanarak uzun süreli (4–12 saat) odaklanma, uyku, çalışma ve ambiyans videolarını **minimum token maliyetiyle** otomatik üreten yerel bir üretim hattı (factory) kurmanız için hazırlanmıştır.

---

## BÖLÜM 1: Minimum Token Harcayarak Video Üretme Mimarisi

Claude Code'un her videoda sıfırdan binlerce satır kod yazmasını engellemek ve token tüketimini neredeyse **sıfıra indirmek** için **"Parametrik Şablon (Template Engine)"** mimarisi kullanmalısınız.

### 1. Altın Kural: Kodu Bir Kez Yazdır, Konfigürasyonla 100 Video Üret
Claude'a her video için ayrı kod yazdırmayın. Bunun yerine tek bir `engine.py` (veya `index.html` + `render.js`) dosyası oluşturun ve tüm görsel/işitsel değişkenleri dışarıdan bir `config.json` dosyasından okumasını sağlayın.

* **Yanlış Yöntem (Yüksek Token):** *"Bana şimdi mor renkli, 40Hz sesli, yağmur efektli 4 saatlik yeni bir Python kodu yaz."*
* **Doğru Yöntem (Minimum Token):** *"Mevcut `engine.py` dosyasını, `presets/` klasöründeki tüm `.json` dosyalarını sırayla okuyup otomatik render alacak şekilde güncelle."*

### 2. Bilgisayarı Kilitlemeden 8 Saatlik Video Renderlama Tekniği (`FFmpeg Stream Loop` vs `Procedural`)
8 saatlik (28.800 saniye) 60fps bir videoyu kare kare (1.728.000 kare) render almak günler sürer ve diski doldurur. Bunun yerine iki hibrit yöntem kullanın:

1. **Kusursuz Matematiksel Döngü (Seamless Loop):**
   * Claude Code'a periyodik fonksiyonlar (`sin`, `cos`, `Perlin Noise 4D` çember haritalaması) kullanarak **tam olarak 60 veya 120 saniyede başlangıç karesine kusursuz dönen** bir animasyon ve ses döngüsü ürettirin.
   * Ardından `FFmpeg` ile bu 2 dakikalık dosyayı **hiç yeniden kodlamadan (re-encode yapmadan, CPU kullanmadan)** saniyeler içinde 8 saate uzatın:
   ```bash
   ffmpeg -stream_loop 239 -i loop_2min.mp4 -c copy output_8hours.mp4
   ```
   *(Not: YouTube'un "tekrarlayan içerik" filtresine takılmamak için her videoda farklı renk paleti, farklı frekans, farklı geometri ve en az 2-3 dakikalık zengin bir döngü süresi kullanın.)*

2. **Gerçek Zamanlı GPU Render (`ModernGL` / `Headless Chrome`):**
   * Ağır CPU kütüphaneleri (`MoviePy`, `Matplotlib`) yerine ekran kartını (GPU) kullanan **HTML5 Canvas / WebGL (Three.js)** veya **Python ModernGL** kullanın. 1 dakikalık 4K sahne 15–20 saniyede render olur.

### 3. Claude Code İçin Klasör Yapısı
VS Code'da projenizi şu yapıda kurun ve kök dizine aşağıdaki `CLAUDE.md` talimat dosyasını ekleyin:

```text
focus-factory/
├── CLAUDE.md             # Claude Code'un token yakmasını engelleyen kurallar
├── generator.py          # Ana görsel ve ses sentezleyici motor
├── batch_render.py       # Presets klasörünü tarayıp toplu video basan betik
├── presets/              # Sadece 10-15 satırlık JSON ayar dosyaları
│   ├── 001_gamma_gold.json
│   ├── 002_deep_space.json
│   └── ...
└── output/               # Hazır 4K MP4 dosyaları ve otomatik YouTube başlıkları
```

### 4. `CLAUDE.md` Dosyası (Kopyala & Yapıştır)
Proje ana dizinine `CLAUDE.md` adıyla bu metni kaydedin. Claude Code her açıldığında bunu okur ve gereksiz açıklama/kod yazmaz:

```markdown
# Proje Kuralları (Token Optimizasyonu)
1. Açıklama yapma, sadece istenen kodu yaz veya düzenle.
2. Her zaman GPU hızlandırmalı veya FFmpeg `-c copy` tabanlı hafif çözümler üret.
3. Görsel ve ses parametrelerini asla kodun içine gömme (hardcode yapma); her şeyi `presets/*.json` dosyasından oku.
4. Ses üretiminde harici MP3/WAV indirme; `numpy` ve `scipy` ile matematiksel olarak (binaural beats, brown/pink noise, ambient synth) sentezle.
5. Her render sonrasında `output/` klasörüne video ile aynı isimde SEO uyumlu İngilizce başlık, açıklama ve etiketleri içeren bir `.txt` dosyası oluştur.
```

### 5. İlk Başlangıç Promptu (VS Code Claude Code Terminaline)
> *"CLAUDE.md kurallarına uyarak; `presets/` içindeki JSON ayarlarına göre 120 saniyelik kusursuz döngüye (seamless loop) sahip 1080p/4K koyu temalı geometrik parçacık animasyonu ve arkasına senkronize binaural/brown noise ses sentezleyip, FFmpeg ile bunu 4 saatlik MP4'e dönüştüren `generator.py` ve örnek 3 adet JSON preset dosyasını oluştur."*

---

## BÖLÜM 2: 100 Niş Odaklanma & Arka Plan Ekranı Fikri

Aşağıdaki fikirlerin tamamı **stok görüntü gerektirmeyen**, tamamen kod (Canvas, WebGL, Python, GLSL Shader, Matematiksel Ses Sentezi) ile üretilebilen ve İngilizce pazarda (ABD/Avrupa yüksek RPM) yüksek izlenme süresi (watch time) getiren konseptlerdir.

### Kategori A: Beyin Dalgaları & Matematiksel Geometri (1–20)
1. **40Hz Gamma Focus:** Simsiyah OLED ekranda altın rengi nefes alan torus halkaları + 40Hz binaural vurumlar.
2. **Alpha Wave Study (10Hz):** Koyu zümrüt yeşili Lissajous eğrilerinin yavaşça şekil değiştirmesi + yumuşak pink noise.
3. **Theta Deep Meditation (6Hz):** Derin lacivert arka planda birbirine dolanan sinüs dalgaları + düşük frekanslı sub-bass uğultusu.
4. **Delta Sleep Geometry (2Hz):** Neredeyse görünmez koyu gri fraktal desenler + çok kısık brown noise.
5. **Sacred Geometry - Flower of Life:** Altın oranla büyüyüp küçülen minimalist çizgisel Yaşam Çiçeği + 432Hz ambient ton.
6. **Fourier Epicycles:** Karmaşık geometrik şekilleri çizen dönen çember mekanizmaları + yumuşak analog synth.
7. **Lorenz Attractor (Kaos Teorisi):** Karanlıkta iz bırakan sonsuz kelebek yörüngesi simülasyonu + derin uzay rüzgarı.
8. **Pendulum Wave (Sarkaç Dalgası):** Farklı frekanslarda salınan 24 ışıklı sarkacın faz uyumu ve bozulması + hafif kristal çan tınıları.
9. **Chladni Sound Plates:** Ses frekanslarına göre kum taneciklerinin geometrik desenler oluşturduğu simülasyon.
10. **Hypnotic Spirograph:** İnce neon turuncu çizgilerle sonsuz desen ören sanal çizim makinesi + kalem/kağıt sürtünme sesi.
11. **Voronoi Cell Breathing:** Hücresel dokuların çok yavaş genişleyip daralması + su altı akıntı sesi.
12. **Fibonacci Spiral Flow:** Merkezden dışa doğru altın açıyla akan ışık noktaları + 528Hz solfeggio frekansı.
13. **Mandelbrot Deep Zoom (Minimal):** Göz yormayan monokrom tonlarda sonsuz fraktal yakınlaşma.
14. **Möbius Strip Light Trace:** Sonsuzluk şeridi üzerinde hareket eden tek bir ışık huzmesi + gece cırcır böceği ambiyansı.
15. **Quantum Wave Function:** Olasılık dalgalarının girişim desenleri (çift yarık deneyi estetiği) + beyaz gürültü.
16. **Harmonic Mandala:** Nefes egzersizi (4 saniye al, 7 tut, 8 ver) ritmine senkronize açılıp kapanan minimalist mandala.
17. **Metronome Minimalism (60 BPM):** Çalışma temposunu sabit tutmak isteyenler için görsel ışık darbesi + tok ahşap tıkırtısı.
18. **Boids Flocking Simulation:** Karanlıkta bir kuş sürüsü gibi birlikte hareket eden binlerce minik ışık parçacığı + rüzgar sesi.
19. **Magnetic Field Lines:** İki görünmez kutup arasında sürekli kıvrılan manyetik alan çizgileri + düşük elektrik uğultusu.
20. **String Art Generator:** Çiviler arasına gerilen ipliklerle yavaşça ortaya çıkan geometrik portreler/şekiller.

### Kategori B: Prosedürel Gece Seyahati & Araç İçi (21–40)
21. **Midnight Highway Drive (Vector):** Yağmurlu gecede ıslak asfaltta yansıyan kırmızı stop lambaları ve silecek ritmi (low-poly/vektör).
22. **Trans-Siberian Night Train:** Koyu mavi kar manzarası eşliğinde pencereden akan telgraf direkleri + ray tıkırtısı.
23. **Cockpit Night Flight (35,000 ft):** Uçak kokpitindeki yeşil/kehribar göstergelerin hafif parıltısı + kabin motor uğultusu.
24. **Submarine Deep Dive:** Sonar ekranı taraması ve pencereden geçen biyolüminesans deniz canlıları + derin su basıncı sesi.
25. **Cyberpunk Rainy Alley Window:** Yağmur damlalarının süzüldüğü buğulu pencere arkasında bulanık neon tabelalar + uzak gök gürültüsü.
26. **Orbital Space Station Cupola:** Dünya'nın gece ışıkları üzerinde süzülen uzay istasyonu penceresi + düşük fan sesi.
27. **Foggy Harbor Lighthouse:** Sisli bir gecede uzakta dönen deniz feneri ışığı + iskeleye vuran hafif dalgalar.
28. **Desert Night Stargazing:** Çöl silüeti üzerinde Samanyolu'nun 8 saatlik gerçek zamanlı dönüşü + çöl rüzgarı.
29. **Tokyo Monorail Night Loop:** Fütüristik raylı sistem penceresinden akan minimalist şehir ışıkları + hafif ray sesi.
30. **Snowplow Night Shift:** Gece tipi altında farlarıyla yolu aydınlatan kar küreme aracı perspektifi + sıcak kabin uğultusu.
31. **Canal Boat Amsterdam Night:** Sakin kanalda süzülen teknenin önünden geçen köprü ışıkları + su şıpırtısı.
32. **Mars Rover Night Telemetry:** Kızıl gezegenin gecesinde yıldızları izleyen keşif aracı kamerası + düşük radyo statik sesi.
33. **Vintage Diner Window Rain:** 1950'ler tarzı gece lokantası camından dışarıdaki ıslak sokağa bakış + hafif kahve makinesi/yağmur sesi.
34. **Alpine Cable Car Night:** Karlı dağ zirvesine gece çıkan teleferik kabini + rüzgar uğultusu.
35. **Cargo Ship Bridge Night:** Okyanus ortasındaki yük gemisi kaptan köşkü radarları + dalga ve motor ritmi.
36. **Subway Tunnel Minimalist:** Metro penceresinden karanlık tünelde ritmik geçen ışık çizgileri + hipnotik ray sesi.
37. **Blimp Over Night City:** Bulutların hemen altında şehir üzerinde sessizce süzülen zeplin manzarası.
38. **Arctic Icebreaker Ship:** Kutup gecesinde buzları kırarak ilerleyen gemi silüeti + kuzey ışıkları (Aurora).
39. **Monsoon Train India (Minimal):** Tropikal gece yağmuru altında orman içinden geçen tren + yoğun yağmur sesi.
40. **Lunar Rover Horizon:** Ay yüzeyinde karanlık kraterler ve ufukta asılı duran Dünya + mutlak sessizlik/hafif nefes ritmi.

### Kategori C: Siber, Kodlama & Analist İkinci Ekranları (41–60)
41. **Deep Space Radio Telescope:** Uzaydan gelen radyo sinyallerini tarayan yeşil/siyah spektrum analizörü + uzay statik sesi.
42. **Minimalist Server Rack LEDs:** Karanlık veri merkezinde ritmik yanıp sönen sunucu ışıkları + klima/fan beyaz gürültüsü.
43. **Global Cyber Threat Map (Dark):** Dünya haritası üzerinde kıtalar arası akan ince veri paketleri + düşük synth atmosferi.
44. **Retro CRT Green Terminal:** 1980'ler fosfor yeşil ekranda yavaşça akan sistem logları + mekanik klavye ambiyansı.
45. **Algorithmic Sorting Visualizer (Slow):** Çok yavaş ve sessiz çalışan görsel sıralama algoritmaları + yumuşak piyano notaları.
46. **Air Traffic Control Radar:** Gece uçuşlarını takip eden minimalist hava trafik kontrol radarı + çok kısık telsiz statik efekti.
47. **Seismograph Live Drum:** Kağıt rulo üzerine deprem dalgalarını çizen sismograf iğnesi + mekanik kağıt sesi.
48. **Neural Network Node Firing:** Yapay sinir ağındaki nöronların ışık sinyalleriyle haberleşmesi + 40Hz odak tonu.
49. **Stock Market Depth Chart (Zen):** Gürültüsüz, sadece siyah arka planda akan likidite dalgaları + yağmur sesi.
50. **Satellite Orbit Tracker:** Dünya etrafındaki uyduların yörünge çizgileri + uzay istasyonu telemetri sesi.
51. **Submarine Cable Map Flow:** Okyanus tabanındaki fiber optik kablolardan geçen ışık darbeleri.
52. **Oscilloscope Audio Wave:** Sadece ekrandaki ses dalgasını çizen klasik yeşil osiloskop çizgisi.
53. **Blockchain Hash Visualizer:** Kriptografik blokların yavaşça birbirine bağlandığı geometrik ağ.
54. **Weather Radar Storm Loop:** Gece yaklaşan bir fırtınanın Doppler radar görüntüsü + uzak gök gürültüsü.
55. **DNA Sequence Stream:** Karanlıkta dönen çift sarmal ve baz çifti kodları + biyolojik laboratuvar ambiyansı.
56. **Quantum Computer Cooling Core:** Altın renkli kriyostat katmanları arasında dolaşan soğutma ışıkları + derin uğultu.
57. **Morse Code Beacon:** Uzak bir deniz feneri veya uydudan gelen yavaş mors alfabesi ışık sinyalleri.
58. **Particle Collider Simulation:** Dedektör içinde çarpışan ve iz bırakan atom altı parçacıklar.
59. **Hexadecimal Memory Dump:** Göz yormayan koyu gri tonlarda akan onaltılık veri matrisi.
60. **Autonomous Drone Lidar View:** Karanlık bir ormanı lazer noktalarıyla haritalayan otonom sensör görüntüsü.

### Kategori D: Doğa, Hava Durumu & Mikro-Atmosfer (61–80)
61. **OLED Pure Black Rain:** Ekranın %95'i tamamen kapalı (siyah), sadece kenarlardan süzülen ince yağmur damlaları.
62. **Bioluminescent Plankton Waves:** Zifiri karanlık sahile vuran mavi parıltılı dalgalar + okyanus sesi.
63. **Fireflies in Dark Forest:** Gece ormanında yavaşça yanıp sönen ateşböcekleri + gece orman sesleri.
64. **Underwater Sunbeams (Abyss):** Derin okyanusta yukarıdan süzülen zayıf ışık huzmeleri + derin su baloncukları.
65. **Volcanic Lava Glow (Night):** Karanlıkta yavaşça akan koyu kırmızı lav çatlakları + düşük yeraltı uğultusu.
66. **Snowfall Under Single Streetlamp:** Gece tek bir sokak lambasının ışığında süzülen kar taneleri + sessiz kış rüzgarı.
67. **Cave Water Droplets:** Karanlık bir mağarada sarkıtlardan suya düşen damlaların yankısı ve su halkaları.
68. **Northern Lights (Aurora Borealis):** Karlı dağ silüeti üzerinde yavaşça dans eden yeşil/mor kutup ışıkları.
69. **Bamboo Forest Wind (Night):** Ay ışığında sallanan bambu gölgeleri + yaprak hışırtısı.
70. **Campfire Embers Only:** Ateşin kendisi değil, sadece karanlık gökyüzüne yükselen turuncu köz kıvılcımları + odun çıtırtısı.
71. **Monsoon on Tin Roof (Dark):** Sadece pencere pervazı ve yoğun yağmur çizgileri + teneke çatı yağmur sesi (uyku favorisi).
72. **Tide Pool Time-Lapse:** Gece ay ışığında gelgit havuzundaki suyun yükselip alçalması.
73. **Sand Dunes Wind Ripples:** Gece çöl kumlarının rüzgarla yavaşça yer değiştirmesi.
74. **Dandelion Seeds in Night Breeze:** Karanlıkta süzülen karahindiba tohumları + hafif esinti.
75. **Glacier Melting Drip:** Buzul mağarasında eriyen buz damlalarının ritmik sesi.
76. **Thunderstorm on the Horizon:** Çok uzaktaki bulutların içinde çakan sessiz şimşek parıltıları + derin gök gürültüsü.
77. **Koi Pond at Night:** Karanlık suda yüzen turuncu Koi balıklarının silüetleri + hafif su şırıltısı.
78. **Misty Pine Forest Silhouette:** Sis bulutlarının yavaşça geçtiği çam ormanı katmanları.
79. **Eclipse Corona:** Tam güneş tutulması sırasında ayın etrafındaki beyaz ışık halesinin titremesi.
80. **Rain on Car Sunroof (POV):** Arabanın cam tavanından yukarıya, gece gökyüzüne ve cama düşen damlalara bakış.

### Kategori E: Mekanik, Analog & Soyut Estetik (81–100)
81. **Tourbillon Watch Mechanism:** Karanlıkta altın dişlileriyle çalışan mekanik saat kalbi + 28.800 vph tik-tak sesi.
82. **Kinetic Sand Table (Sisyphus):** Metal bir bilyenin kum üzerinde sonsuz geometrik desenler çizmesi + kum hışırtısı.
83. **Lava Lamp (Minimalist Dark):** Simsiyah arka planda yavaşça yükselip birleşen kehribar rengi sıvı küreler.
84. **Vinyl Record Spinning (Dark):** Loş ışıkta dönen plak ve iğne + hafif plak çıtırtısı (vinyl crackle).
85. **Newton's Cradle (Slow Motion):** Aşırı yavaş çekimde çarpışan metal küreler + derin yankılı metalik tını.
86. **Flip Clock Minimalist:** Sadece dakikada bir mekanik olarak düşen retro yaprak saat + sessiz oda ambiyansı.
87. **Zen Ink in Water:** Suyun içine damlatılan siyah ve altın mürekkebin ağır çekimde dağılması.
88. **Stained Glass Light Shift:** Karanlık bir odada güneş/ay açısı değiştikçe yer değiştiren vitray ışık desenleri.
89. **Ferrofluid Magnetic Dance:** Manyetik alanla dikenli geometrik şekillere giren siyah sıvı.
90. **Hourglass Endless Loop:** Karanlıkta incecik akan altın kum taneleri + çok hafif kum sesi.
91. **Analog Tape Reel (Reel-to-Reel):** Gece stüdyosunda yavaşça dönen makaralı teyp bantları + sıcak analog teyp hışırtısı.
92. **Japanese Shishi-Odoshi (Bamboo Fountain):** Dolduğunda eğilip taşa vuran bambu su kaynağı + su sesi.
93. **Candle Flame Breath:** Sadece tek bir mum alevinin karanlıktaki mikro hareketleri.
94. **Galileo Thermometer:** Sıvı dolu cam silindir içinde yavaşça inip çıkan renkli cam küreler.
95. **Minimalist Elevator Floor Display:** Gece gökdeleninde sonsuz katlara çıkan retro asansör göstergesi + hafif mekanik uğultu.
96. **Light Prism Refraction:** Karanlıkta dönen bir cam prizmadan süzülen yumuşak renk spektrumu.
97. **Coffee Percolator Night Brew:** Loş mutfakta yavaşça demlenen kahve kabarcıkları + fokurdama sesi.
98. **Paper Lantern Floating:** Gece gökyüzüne tek başına yükselen dilek feneri perspektifi.
99. **Abstract Silk Ribbon:** Karanlıkta sıfır yerçekiminde süzülen yarı saydam ipek kumaş dalgaları.
100. **Pomodoro Visual Timer (50/10 Cycle):** 50 dakika derin odak (koyu mavi/altın), 10 dakika mola (yumuşak yeşil) geçişli 8 saatlik çalışma ekranı.

---

## BÖLÜM 3: Kanal Büyütme ve Para Kazanma Kontrol Listesi

1. **YouTube "Tekrarlayan İçerik" Koruması:**
   * Aynı görsel şablonu 100 videoda kullanmayın. Her 10 videoda bir shader/çizim matematiğini değiştirin (örneğin 10 video parçacık, 10 video dalga çizgisi, 10 video 3D tünel).
   * Her videonun açıklamasında videonun hangi frekansta sentezlendiğini ve hangi çalışma tekniğine (Pomodoro, Deep Work, Uyku) uygun olduğunu açıklayan özgün metinler kullanın.
2. **Başlık Formülü (Yüksek Tıklanma - CTR):**
   * `[Süre] + [Görsel Konsept] + [Ses Frekansı/Türü] + [Kullanım Amacı]`
   * *Örnek:* `8 Hours Deep Focus Visuals | 40Hz Gamma Waves & OLED Black Geometry for Studying & Coding`
3. **Otomasyon Akışı:**
   * Haftada 1 kez `batch_render.py` çalıştırıp 7 videoyu gece boyunca ürettirin.
   * Sabah YouTube Studio üzerinden 7 videoyu "Zamanlanmış" (Scheduled) olarak her gün aynı saate (örneğin ABD Doğu Saati ile sabah 08:00 / TR saati 16:00) planlayın.