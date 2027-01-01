"""3. parti, anlatıcısız Short'lar (1 Oca 2027): python uyudumu/parti3.py → is/*.json. Çok tutmuş videoların kalıbı (beden içi animasyon, tek çarpıcı sayı, gönderilecek cümle). Kaynak özetleri aynı gün okundu."""
import json, os
K = os.path.dirname(os.path.abspath(__file__)); PM = 'https://pubmed.ncbi.nlm.nih.gov/'
Mz = lambda v, tur='piyano', d=1, a=None: {'vurus': v, 'akor': a or [[45, 52, 57, 60, 64], [41, 48, 57, 60, 65], [48, 55, 60, 64, 67], [43, 50, 59, 62, 67]], 'tur': tur, 'davul': d}
MAJ = [[48, 55, 60, 64, 67], [45, 52, 57, 60, 64], [41, 48, 57, 60, 65], [43, 50, 59, 62, 67]]; SICAK = [[41, 48, 57, 60, 64], [43, 50, 59, 62, 67], [45, 52, 60, 64, 67], [40, 47, 55, 59, 64]]
P = lambda soz, sn, *g: {'soz': soz, 'sn': sn, 'goruntu': list(g)}
T = lambda no, k, x, dev, z=1.0, **o: {'tip': 'tablo', 'klip': str(no), 'kbas': k, 'a': [x, .5, z], 'b': [x, .5, z * 1.06], 'dev': dev, **o}
O = lambda **k: {'tip': 'organ', 'kes': True, **k}; S = lambda tip, **k: {'tip': tip, **k}
k = lambda p, url, kanit: {'p': p, 'url': url, 'kanit': kanit}
MERCK = 'https://www.merckmanuals.com/home/women-s-health-issues/normal-pregnancy/physical-changes-during-pregnancy'; DIY = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4818213/'; OST = 'https://openstax.org/books/anatomy-and-physiology/pages/28-4-maternal-changes-during-pregnancy-labor-and-birth'
FOTO = ['klip/10388/60', 'klip/4542/120', 'klip/49958/60', 'klip/52242/90', 'klip/40421/200', 'klip/49944/90', 'klip/42167/250', 'klip/4042/90', 'klip/101173/300', 'klip/43352/380']
V = {
's_organ': dict(tohum=11, muzik=Mz(92, 'kalimba'), paragraf=[
  P('Ne yoruldun ki? Buyur, içerisi böyle.', 2.6, O(h0=8, h1=36, bit=.8, dev='“Ne yoruldun ki?” Buyur: *içerisi böyle*.')),
  P('Başta rahim küçücük.', 2.2, O(h0=8, h1=9, isik='rahim', ad='rahim', dev='Başta rahim *küçücük*.')),
  P('20. haftada göbek hizasında.', 2.5, O(h0=9, h1=20, isik='rahim bagirsak', dev='20. haftada *göbek hizasında*.')),
  P('36. haftada kaburganın altında.', 2.6, O(h0=20, h1=36, isik='rahim', dev='36. haftada *kaburganın altında*.')),
  P('Mide yukarı itilir. Yanma bundan.', 2.7, O(h0=12, h1=36, bit=.5, isik='mide', ad='mide', dev='Mide yukarı itilir. *Yanma* bundan.')),
  P('Diyafram 5 cm çıkar. Nefes bundan daralır.', 2.9, O(h0=12, h1=36, bit=.5, isik='diyafram akciger', ad='diyafram', dev='Diyafram *5 cm* çıkar. Nefes *bundan* daralır.')),
  P('Mesane ezilir. Sık tuvalet bundan.', 2.7, O(h0=12, h1=36, bit=.5, isik='mesane', ad='mesane', dev='Mesane ezilir. Sık *tuvalet* bundan.')),
  P('Bunu o soruyu sorana gönder.', 2.4, O(h0=36, h1=8, dev='Bunu o soruyu *sorana gönder*.', hafta=0))],
  kaynak=[k([1, 2, 3, 6], MERCK, 'The enlarging uterus extends to the level of the navel by 20 weeks and to the lower edge of the rib cage by 36 weeks. The uterus presses on the bladder, reducing its size'), k([5], DIY, 'the resting position of the diaphragm moves 5 cm upward with the increasing uterus size'), k([4, 5], OST, 'gastric reflux, or heartburn, which results from the upward, constrictive pressure of the growing uterus on the stomach. The growing uterus exerts upward pressure on the diaphragm')],
  kaynaksiz={'0': 'soru', '7': 'kapanış, davet'}, uyarisiz='normal beden değişimi anlatılıyor; ani nefes darlığında doktora başvur notu açıklamada'),
's_hucre': dict(tohum=23, muzik=Mz(72, 'piyano', .6, SICAK), paragraf=[
  P('Doğurdun. Ama o hâlâ damarlarında olabilir.', 3.0, S('damar', dev='Doğurdun. Ama o *hâlâ damarlarında* olabilir.', sabit=1, yuz='bakar', efekt='kalp')),
  P('Hamilelikte hücreleri senin kanına geçer.', 3.2, T('cf6eJhXWeAd', 1, .62, 'Hamilelikte hücreleri *senin kanına* geçer.', kat='hucre', merkez=[640, 1080])),
  P('Doğumdan 27 yıl sonra bile bulundu.', 3.8, S('damar', dev='Doğumdan *yıllar sonra* bile bulundu.', yil=[0, 27], yuz='guler', sabit=1, efekt='tik')),
  P('Oğlan doğurmuş 8 anneden 6’sında.', 3.0, T(49956, 2, .5, 'Oğlan doğurmuş 8 anneden *6’sında*.', kat='hucre')),
  P('Ne işe yaradıkları hâlâ araştırılıyor.', 2.7, T(10388, 2, .4, 'Ne işe yaradıkları *hâlâ* araştırılıyor.')),
  P('Annene gönder. Bir parçan hâlâ onda olabilir.', 3.0, T('cXf9fZDpG2u', 4, .5, 'Annene gönder. *Bir parçan* hâlâ onda olabilir.', kat='hucre', efekt='parla'))],
  kaynak=[k([0, 2, 3], PM + '8570620/', 'In 6 of the 8 nonpregnant women, male DNA was detected in CD34+CD38+ cells, even in a woman who had her last son 27 years prior to blood sampling.'), k([1, 4, 5], PM + '35700729/', 'the bidirectional exchange of cells during pregnancy can lead to the acquisition of genetically unique cells that can persist in both mother and child for decades')],
  kaynaksiz={}, uyarisiz='sağlık tavsiyesi yok'),
's_hatira': dict(tohum=37, muzik=Mz(70, 'piyano', .45, SICAK), paragraf=[
  P('Çocuğun bugünü hatırlayacak mı?', 2.9, S('ani', foto=FOTO, dev='Çocuğun *bugünü* hatırlayacak mı?')),
  P('3 yaşında yaşadıkları 5, 6, 7 yaşında soruldu: çoğu duruyordu.', 3.6, S('ani', kes=True, foto=FOTO, kalan=6, dev='3 yaş anısının çoğu *7 yaşında* duruyor.', efekt='silinme')),
  P('8, 9 yaşında: 10 anıdan 4’ü bile kalmadı.', 3.6, S('ani', kes=True, foto=FOTO, once=6, kalan=3, dev='*8–9 yaşında*: 10 anıdan 4’ü bile yok.', efekt='silinme')),
  P('Konuşurken sözü ona bırakan annelerin çocukları sonra daha çok anlattı.', 4.0, T(52242, 1, .42, 'Annesi *sözü ona bıraktıysa*, sonra daha çok anlattı.')),
  P('Bu akşam sor: bugün en güzel ne oldu?', 3.2, T(10388, 4, .4, 'Bu akşam sor: *“Bugün en güzel ne oldu?”*')),
  P('O unutur. Sen unutmazsın.', 2.9, T(49958, 1.5, .5, 'O unutur. *Sen* unutmazsın.', efekt='parla'))],
  kaynak=[k([1, 2, 3], PM + '24236647/', 'Children aged 5, 6, and 7 remembered 60% or more of the early-life events. In contrast, children aged 8 and 9 years remembered fewer than 40% of the early-life events. Maternal deflections of the conversational turn to the child predicted the amount of information children later reported')],
  kaynaksiz={'0': 'soru', '4': 'öneri, bilgi yok', '5': 'kapanış'}, uyarisiz='sağlık konusu değil'),
's_hayali': dict(tohum=41, muzik=Mz(96, 'kalimba', .8, MAJ), paragraf=[
  P('Çocuğun görünmez biriyle mi konuşuyor?', 2.8, T(42167, 3, .6, 'Çocuğun *görünmez biriyle* mi konuşuyor?', kat='hayal', hx=620, hy=880)),
  P('7 yaşına kadar 100 çocuktan 65’inin hayalî arkadaşı oldu.', 4.6, S('yuz', dolu=65, dev='100 çocuktan *kaçında var?*', sag='7 yaşına kadar hayalî arkadaşı olan', ustY=690, efekt='tik')),
  P('Korkulacak bir şey değil, oyun.', 2.4, T(42167, 6.5, .6, 'Korkma. Bu bir *oyun*.', kat='hayal', hx=560, hy=860)),
  P('Bu çocuklar, başkasının ne düşündüğünü anlama testinde daha iyiydi.', 3.8, T(52242, 7, .42, 'Başkasının *ne düşündüğünü* anlamada daha iyiydiler.')),
  P('Seninkinin arkadaşının adı ne? Yoruma yaz.', 3.0, S('yuz', dolu=65, dev='Seninkinin arkadaşının *adı ne?* Yoruma yaz.', sayi=0, ustY=610, efekt='parla'))],
  kaynak=[k([1, 2, 3], PM + '15535765/', 'Overall, 65% of children up to the age of 7 had imaginary companions at some point during their lives. having an imaginary companion or impersonating an imaginary character was positively correlated with theory of mind performance')],
  kaynaksiz={'0': 'soru', '4': 'davet'}, uyarisiz='sağlık konusu değil; kaygı veren durumda uzmana danış notu açıklamada'),
's_neden': dict(tohum=53, muzik=Mz(100, 'kalimba', 1, MAJ), paragraf=[
  P('“Neden?” deyip seni mi sınıyor?', 3.8, T(4542, 0, .38, '“Neden?” deyip *seni mi* sınıyor?', kat='soru', efekt='soru', sorular=['Neden gece oluyor?', 'Kediler neden konuşmaz?', 'Ay neden geliyor?', 'Neden yatıyorum?', 'Su neden ıslak?', 'Ama neden?'])),
  P('Hayır. Gerçekten sebebini arıyor.', 2.6, T(10388, 1, .4, 'Hayır. *Gerçekten* sebebini arıyor.')),
  P('“Öyle işte” dersen aynı soruyu tekrar sorar.', 3.4, T(4542, 4.4, .38, '“Öyle işte” dersen *aynı soru* geri gelir.', kat='soru', efekt='soru', bas2=1.0, ar=.5, sorular=['Ama neden?', 'Neden?', 'Nedeeen?'])),
  P('Sebebini söylersen yeni bir soruya geçer.', 3.2, T(10388, 4, .4, 'Sebebini söylersen *yeni soruya* geçer.')),
  P('Bilmiyorsan “Sence neden?” de.', 2.8, T(52242, 3, .42, 'Bilmiyor musun? *“Sence neden?”* de.')),
  P('Bugünkü en zor sorusu neydi? Yoruma yaz.', 2.8, T(10388, 7.2, .4, 'Bugünkü *en zor sorusu* neydi? Yoruma yaz.', efekt='parla'))],
  kaynak=[k([1, 2, 3], PM + '19930340/', 'Children more often agreed and asked follow-up questions following adult explanations and, conversely, more often reasked their original question and provided their own explanation following nonexplanations.')],
  kaynaksiz={'0': 'soru', '4': 'öneri, bilgi yok', '5': 'davet'}, uyarisiz='sağlık konusu değil'),
's_tekrar': dict(tohum=67, muzik=Mz(104, 'kalimba', 1, MAJ), paragraf=[
  P('Yine mi aynı çizgi film?', 3.6, S('tv', say=[1, 100], dev='Yine mi *aynı* çizgi film?', efekt='tik')),
  P('Sıkılmıyor. Her seferinde biraz daha çözüyor.', 2.9, S('tv', kes=True, dev='Sıkılmıyor. Her seferinde *biraz daha* çözüyor.')),
  P('Kitapta ölçüldü: aynı hikâyeyi tekrar dinleyenler yeni kelimeleri daha iyi öğrendi.', 4.2, T(10388, 2, .4, 'Kitapta ölçüldü: *aynı hikâye* tekrar edince kelimeler kaldı.')),
  P('Durdur, sor: “Şimdi ne olacak?”', 2.9, T(4542, 1, .38, 'Durdur, sor: *“Şimdi ne olacak?”*')),
  P('2–4 yaşta ekran günde en çok 1 saat.', 2.8, S('tv', dev='2–4 yaşta ekran günde *en çok 1 saat*.')),
  P('Seninki hangisini ezberledi? Yoruma yaz.', 2.8, S('tv', kes=True, dev='Seninki *hangisini* ezberledi? Yoruma yaz.', efekt='parla'))],
  kaynak=[k([1, 2], PM + '24624111/', 'Reading the same storybooks repeatedly helps preschool children learn words.'), k([1], PM + '17299795/', 'repeated exposure enhances encoding of the target actions from a 2D television source'), k([4], 'https://www.who.int/news/item/24-04-2019-to-grow-up-healthy-children-need-to-sit-less-and-play-more', 'For those aged 2 years, sedentary screen time should be no more than 1 hour; less is better. Children 3-4 years: Sedentary screen time should be no more than 1 hour; less is better.')],
  kaynaksiz={'0': 'soru', '3': 'öneri, bilgi yok', '5': 'davet'}, uyarisiz='sağlık tedavisi konusu değil'),
}
if __name__ == '__main__':
    for a, v in V.items(): json.dump({'sessiz': True, 'dikey': True, 'fps': 30, **v}, open(f'{K}/is/{a}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(*V)
