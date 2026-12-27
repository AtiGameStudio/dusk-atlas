import json, os
Q = lambda iz, kam, o=1, **k: (o, dict(iz=iz, kam=kam, **k))
def NOT(t, x, y, m, r='m', b=74, don=0): return (t, x, y, b, r, m, don)
SAG = [[5.0, .4, 1.25, 0, -.8, .92, 34], [4.6, -.4, 1.15, 0, -.8, .9, 34]]      # damat sağda, not solda
SOL = [[5.0, -.5, 1.3, 0, .5, .92, 34], [4.6, .3, 1.2, 0, .5, .9, 34]]       # damat solda
ORT = [[4.8, 1.0, 1.4, 0, 0, .92, 34], [4.2, -.6, 1.2, 0, 0, .9, 34]]
AYAK = [[2.7, .4, .34, 0, .25, .30, 36], [2.4, -.2, .32, 0, .2, .30, 36]]
BES = [[6.6, -2.6, 1.7, 0, .5, .85, 38], [6.0, -3.2, 1.5, 0, .4, .8, 38]]; BES2 = [[6.6, 2.4, 1.6, 0, .2, .85, 38], [7.0, -.6, 1.7, 0, 0, .85, 38]]
G = dict(mx=350, my=16, xy=[[1, '1'], [100, '100'], [200, '200'], [300, '300']], yy=[[8, '8 sn'], [16, '16 sn']], ad='ortalama kaç saniye ayakta?', x=230)
EGRI = [[1, .7], [20, 1.6], [50, 2.6], [75, 5.5], [100, 7.9], [150, 12.5], [200, 6.1], [250, 16], [300, 16], [350, 16]]
def gr(a, b, **k): return dict(G, nokta=EGRI, bas=a/9, son=b/9, **k)
def KOS(c):
    for g, s, sec in ((1, 3, .7), (20, 4, 1.6), (50, 5, 2.6), (100, 14, 7.9), (150, 18, 12.5), (200, 12, 6.1)): c.kos(f'g{g}', 'tek', g, s, B=16, sec=sec, seed=6)
    c.kos('g1b', 'tek', 1, 3, gurultu=1, sec=3, seed=9); c.kos('g250', 'tek', 250, 24); c.cok('cok', 'tek', 5, 5); c.cok('cok2', 'tek', 100, 6)
    c.kos('sol', 't2', 100, 12); c.kos('iki', 't3', 'son', 26); c.kos('dur', 'dur', 100, 16); c.kos('dur0', 'dur', 1, 6, gurultu=1, seed=3)
    c.kos('yikil', 't3', 'son', 7, n=5, seed=3, sec=4)
    for g, x in ((5, 5.2), (10, 'orta'), (20, 'orta')): c.kos(f'z{g}', 'zincir', g, 12, B=16, seed=11, sec=x)
    c.kos('zson', 'zincir', 'son', 20, seed=5); c.kos('final', 'zincir', 'son', 28, B=16, sec=0)
    for ad, x in (('h2', 2.), ('h3', 3.), ('h6', 6.)): c.kos(ad, 'zincir', 'son', 13, B=8, sec=0, tempo=x, seed=5)
    c.kos('omuz', 'zincir', 'son', 9, B=8, sec='orta', seed=5, itme=[(3., 2, (1., 0, 0))])
BOLUM = [
 ("Bu damadın yarın düğünü var. Halay bilmiyor. Ayakta durmayı da bilmiyor.", .5, [Q('g1b', ORT, 1, davul=1), Q('g1', SOL, .8, davul=1)], [NOT(1.2, 170, 860, 'düğün: yarın', 'k', 92)]),
 ("Adımı bir kez gösterdim. Hangi kası ne zaman sıkacağını, nasıl düşmeyeceğini söylemedim. Onu ödülle cezayla kendisi bulacak.", .7, [Q('g20', SAG, 1, davul=1), Q('g50', ORT, 1, davul=1)], [NOT(1.0, 170, 420, 'adım: gösterildi', 's'), NOT(3.2, 170, 520, 'denge: kendi bulacak', 'k')]),
 ("Altmış sekiz kilo. Yirmi eklem, her eklemde bir kas. Fizik motorunun içinde yaşıyor, yani dengesi bozulunca gerçekten devriliyor.", .5, [Q('iki', SAG, 1, s0=.0, hiz=.25, bolum='1. Gövde')], [NOT(.2, 170, 330, '68 kg', 'm', 96), NOT(1.4, 170, 440, '20 eklem, 20 kas', 'm', 84), NOT(4.0, 170, 550, 'yerçekimi: var', 'k', 84)]),
 ("Beyni saniyede otuz üç kez karar veriyor. Eğildim mi, dizim nerede, elimi kim çekiyor, davul kaçıncı vuruşta? Altmış altı sayıya bakıp yirmi kasa emir veriyor.", .5, [Q('iki', [[2.7, .3, 1.7, 0, -.45, 1.4, 34], [2.5, -.1, 1.6, 0, -.45, 1.4, 34]], 1, s0=1.2, hiz=.4, bolum='1. Gövde')], [NOT(.3, 170, 300, 'saniyede 33 karar', 'k', 84), NOT(2.6, 170, 430, 'eğildim mi?'), NOT(3.5, 170, 520, 'dizim nerede?'), NOT(4.5, 170, 610, 'elimi kim çekiyor?'), NOT(5.8, 170, 700, 'davul kaçta?')]),
 ("Adımı tutturdukça puan alıyor. Yere düşerse ya da yerinden koparsa tur bitiyor, ceza yiyor.", .5, [Q('g250', SAG, 1, s0=0, davul=1, bolum='1. Gövde')], [NOT(.5, 170, 400, 'adım tuttu   +1', 'm', 96), NOT(2.4, 170, 530, 'yere düştü   −1', 'k', 96)]),
 ("Aynı anda bin yirmi dört damat deniyor. Hepsinin yaşadığı tek bir beyinde toplanıyor. Buna bir nesil diyorum.", .6, [Q('cok', izgara=8, kam=[[9.5, 3.5, 4.6, -3.2, 0, .4, 40], [8.4, 1.0, 4.0, -3.0, 0, .4, 40]], bolum='1. Gövde')], [NOT(.3, 170, 880, '1024 damat, 1 beyin', 'k', 96)]),
 ("Birinci nesil. Bir saniye bile duramadı.", .9, [Q('g1', SOL, 1, davul=1, sayac={}, nesil='1. nesil', bolum='2. Nesiller')], []),
 ("Yirminci nesil. Bir buçuk saniye. Düşüşü biraz uzattı.", .6, [Q('g20', ORT, 1, davul=1, sayac={}, nesil='20. nesil', bolum='2. Nesiller')], []),
 ("Ellinci nesil, iki buçuk saniye. Şu an halaydan çok deprem tatbikatı.", .6, [Q('g50', SOL, 1, davul=1, sayac={}, nesil='50. nesil', bolum='2. Nesiller')], [NOT(2.6, 170, 880, 'deprem tatbikatı', 'k', 88)]),
 ("Yüzüncü nesil. Ortalama sekiz saniye. Artık halayın bir turunu baştan sona çıkarıyor.", 1.6, [Q('g100', ORT, 1, davul=1, sayac={}, nesil='100. nesil', bolum='2. Nesiller')], []),
 ("Yüz ellincide on iki saniyeye geldi. Tamam dedim, bitti bu iş.", .5, [Q('g150', SAG, 1, davul=1, s0=2, nesil='150. nesil', bolum='2. Nesiller', grafik=gr(0, 5, w=760, y=330, h=480))], []),
 ("İki yüzüncü nesil. Yüz altmış kere denedim, yüz altmışında da düştü. Altı saniyeye geri döndü.", .8, [Q('g200', SAG, 1, davul=1, nesil='200. nesil', bolum='2. Nesiller', sayac={}, grafik=gr(5, 6, w=760, y=330, h=480))], [NOT(2.2, 560, 975, '160 / 160 düştü', 'k', 84)]),
 ("Beyin tek parça. Bir hareketi düzeltirken başka birini bozabiliyor. Bekledim.", .5, [Q('cok2', izgara=8, kam=[[8.6, -2.5, 3.6, -3.0, 0, .5, 40], [8.6, 1.5, 3.4, -3.0, 0, .5, 40]], bolum='2. Nesiller')], []),
 ("İki yüz ellinci nesil. Aynı sınav, yüz altmış deneme. Hiç düşmedi!", 1.6, [Q('g250', SAG, 1, s0=1, davul=1, nesil='250. nesil', bolum='2. Nesiller', sayac={}, grafik=gr(6, 9, w=760, y=330, h=480))], [NOT(3.0, 560, 975, '0 / 160 düştü', 'm', 84)]),
 ("Sonra ayağına baktım.", .9, [Q('g250', AYAK, 1, s0=8.9, davul=1, olcu='iki', bolum='3. Kurnazlık')], []),
 ("Bu halayda tekme var. Ayağın yirmi dört santim kalkması lazım. Damadınki en fazla yedi santim kalkıyor.", .6, [Q('g250', AYAK, 1, s0=9.4, davul=1, olcu='iki', bolum='3. Kurnazlık')], [NOT(1.6, 170, 260, 'olması gereken: 24 cm', 'm', 84), NOT(4.0, 170, 360, 'damadınki: en fazla 7', 'k', 84)]),
 ("Hesabı doğru aslında. Tek ayak üstünde durmak riskli, düşmenin cezası büyük. Tekmeden kaybettiği puansa küçük. O da sürünerek halay çekmeye karar vermiş.", .7, [Q('g250', SAG, 1, s0=13, davul=1, bolum='3. Kurnazlık')], [NOT(1.0, 170, 400, 'tek ayak = risk', 'k'), NOT(4.8, 170, 500, 'eksik tekme = az kayıp', 'm'), NOT(6.6, 170, 620, 'karar: sürün', 'k', 92)]),
 ("Tekmeyi büyüttüm, bir de ayrı ödül koydum. Yüz nesil sonra sol ayak kalktı. Sağ ayak hâlâ yerde.", .9, [Q('sol', AYAK, 1, s0=1.2, davul=1, olcu='iki', bolum='3. Kurnazlık')], [NOT(.4, 170, 260, 'tekme   +1', 'm', 96), NOT(4.0, 170, 370, 'yarım anlaşma', 'k', 84)]),
 ("Ödülü biraz daha açtım. Sekiz yüzüncü nesil. İki ayak da otuz beş santim!", 2.6, [Q('iki', AYAK, 1, s0=1.2, davul=1, olcu='iki', bolum='3. Kurnazlık'), Q('iki', ORT, .8, s0=5.6, davul=1, nesil='800. nesil', bolum='3. Kurnazlık')], []),
 ("Bir şeyi merak ettim. Halay ödülünü hiç vermeseydim? Aynı damat, sıfırdan. Tek kural düşmemek.", .5, [Q('dur0', ORT, 1, bolum='4. Halaysız damat')], [NOT(1.5, 170, 860, 'halay ödülü: yok', 'k', 92)]),
 ("Yüzüncü nesilde çözdü. Bacaklarını açtı, kapı gibi dikildi. Ne oynuyor ne düşüyor.", .9, [Q('dur', SAG, 1, s0=0, sayac={}, nesil='100. nesil', bolum='4. Halaysız damat')], []),
 ("Her düğünde bir tane var bundan.", 1.6, [Q('dur', [[2.7, -.5, 1.5, 0, 0, 1.25, 34], [2.3, .2, 1.45, 0, 0, 1.3, 34]], 1, s0=6, bolum='4. Halaysız damat')], []),
 ("Düğünde kimse tek başına halay çekmez. Aynı beyni beş kişiye kopyaladım, el ele tutuşturdum.", .4, [Q('yikil', BES, 1, hiz=.01, bolum='5. El ele')], [NOT(.6, 170, 860, '1 beyin, 5 gövde', 'm', 88)]),
 ("İki saniye.", 2.4, [Q('yikil', BES, 1, s0=.1, davul=1, sayac={}, nesil='el ele', bolum='5. El ele')], []),
 ("Dayı doksan bir kilo. Yalpalayınca kolundakini çekiyor, o da bir sonrakini. Tek başına düşmeyen beş kişi, birbirini düşürüyor.", .5, [Q('yikil', BES2, 1, s0=.05, hiz=.22, bolum='5. El ele')], [NOT(.2, 170, 300, 'dayı: 91 kg', 'k', 92)]),
 ("Beşi birden yeniden çalıştı. Beşinci nesilde beş saniye.", 1.4, [Q('z5', BES, 1, davul=1, sayac={}, nesil='+5 nesil', bolum='5. El ele')], []),
 ("Onuncu nesilde ortalama on bir. Yirminci nesilde yüz altmış denemenin yüz elli yedisi hiç yıkılmadı. Ayakta durmayı bilen beyin, el ele durmayı çabuk kaptı.", .8, [Q('z10', BES2, 1, s0=2, davul=1, nesil='+10 nesil', bolum='5. El ele'), Q('z20', BES, 1.6, s0=3, davul=1, nesil='+20 nesil', bolum='5. El ele')], [NOT(4.2, 170, 880, '157 / 160 ayakta', 'm', 92)]),
 ("Tekmeler otursun diye dört yüz nesil daha verdim.", 2.2, [Q('zson', BES2, 1, s0=1.4, davul=1, nesil='+425 nesil', bolum='5. El ele')], []),
 ("Şimdi davulcuyu delirtelim. İki kat hız.", 2.6, [Q('h2', BES, 1, s0=2, davul=1, tempo=2, nesil='2 kat', bolum='6. Davulcu delirdi')], []),
 ("Yetiştiler. Üç kat.", 3.2, [Q('h3', BES2, 1, s0=2, davul=1, tempo=3, nesil='3 kat', bolum='6. Davulcu delirdi')], [NOT(1.6, 170, 880, 'tekme 37 cm → 16 cm', 'k', 88)]),
 ("Tekme yarıya indi ama düşen yok. Altı kat!", 3.8, [Q('h6', [[7.6, -3.4, 2.1, 0, .2, .8, 40], [7.0, -2.0, 1.7, 0, 0, .8, 40]], 1, s0=2, davul=1, tempo=6, nesil='6 kat', bolum='6. Davulcu delirdi')], [NOT(2.6, 170, 880, 'bu halay değil, kaçış', 'k', 92)]),
 ("Altı kat hızda bile kimse düşmedi. Bozulmaz bunlar diye düşündüm.", .5, [Q('h6', BES2, 1, s0=8, davul=1, tempo=6, nesil='6 kat', bolum='6. Davulcu delirdi')], []),
 ("Sonra dayıya hafifçe omuz attım.", 2.8, [Q('omuz', BES, 1, s0=1.3, davul=1, bolum='7. Omuz')], [('ok', 1.0, 880, 170, 930, 370, 'k')]),
 ("Yüz altmış denemenin yüz altmışında yıkıldılar.", .7, [Q('omuz', BES2, 1, s0=2.9, hiz=.8, bolum='7. Omuz')], [NOT(.6, 170, 880, '160 / 160 yıkıldı', 'k', 96)]),
 ("Çünkü eğitimde onları kimse itmemişti. Davulun hızını dinlemeyi öğrendiler, omuz diye bir şeyin varlığından haberleri yok. Yapay zeka yalnızca başına gelen şeye hazırlanıyor.", .7, [Q('zson', BES, 1, s0=8, davul=1, bolum='7. Omuz')], [NOT(1.0, 170, 900, 'omuz: hiç görmedi', 'k', 84)]),
 ("Damat toplam yüz altmış saat halay çekti. Neredeyse bir hafta, hiç oturmadan.", .5, [Q('iki', SAG, 1, s0=10, davul=1, bolum='8. Sonuç')], [NOT(1.0, 170, 420, '800 nesil', 'm', 96), NOT(2.0, 170, 540, '160 saat halay', 'k', 96)]),
 ("Ve düğün gecesi.", .3, [Q('final', [[7.0, -1.8, 1.7, 0, 0, .95, 38]], 1, hiz=.05, bolum='8. Sonuç')], []),
]
