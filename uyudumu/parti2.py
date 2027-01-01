"""2. parti Short metinleri (1 Oca): python uyudumu/parti2.py → is/*.json. Kaynaklar aynı gün sayfasından okundu."""
import json, os
K = os.path.dirname(os.path.abspath(__file__)); N = 'https://www.nhs.uk/'; A = 'https://www.healthychildren.org/English/ages-stages/'
T = lambda no, k, x, y=None, **o: {'tip': 'tablo', 'klip': str(no), 'kbas': k, 'a': [x, .5, 1.0], 'b': [x, .5, 1.05], **({'yazi': y} if y else {}), **o}
B = lambda y, alt, d='bakar', renk='#f26b4e', **o: {'tip': 'buyuk', 'yazi': y, 'altyazi': alt, 'bebek': d, 'renk': renk, **o}
Li = lambda bas, *m, **o: {'tip': 'liste', 'bas': bas, 'madde': list(m), **o}
P = lambda soz, *g, ara=.3, **o: {'soz': soz, 'ara': ara, 'goruntu': list(g), **o}
k = lambda p, url, kanit: {'p': p, 'url': url, 'kanit': kanit}
MOR, YES, SAR, MUR, MAV = '#6b4a8c', '#3f8a68', '#e9a21f', '#4a1f2e', '#2f6f9f'
V = {
's_dis': dict(tohum=31, paragraf=[
 P('Bebeğimin ateşi çıktı. Diş çıkarıyor diye mi?', T(49955, 0, .52, 'Ateşi dişten mi çıktı?', altsiz=True)),
 P('Diş çıkarırken ateşi biraz yükselebilir, {1} ama otuz sekiz dereceyi bulmaz. Bunu İngiltere’nin sağlık kurumu NHS yazıyor.', T(49974, 0, .52, 'Biraz yükselebilir'), B('38°C', 'dişten olan ateş bunun altında kalır', 'bakar', SAR)),
 P('Otuz sekiz ve üstüyse dişe yorma, doktorunu ara.', B('38°C +', 'dişe yorma, doktorunu ara', 'aglar', '#c8402f')),
 P('Dişten olabilecekler şunlar: kızarık diş eti, tek yanağın kızarması, bol salya, kulağını ovuşturma.', Li('Dişten olabilir', 'Kızarık diş eti', 'Tek yanak kızarık', 'Bol salya', 'Kulağını ovuşturma', an=[.28, .45, .66, .8])),
 P('Seninki ilk dişini kaçıncı ayda çıkardı? Yoruma yaz.', T(49957, 3, .36, 'Kaçıncı ayda çıktı?'), ara=.15)],
 kaynak=[k([1, 2, 3], N + 'baby/babys-development/teething/baby-teething-symptoms/', 'their temperature is slightly raised but less than 38C; 1 flushed cheek; dribbling more than usual; rubbing their ear; contact a GP')], kaynaksiz={'0': 'annenin sorusu', '4': 'kapanış, davet'}),
's_hareket': dict(tohum=32, paragraf=[
 P('Karnımdaki bebek bugün az oynadı. Sabahı beklesem mi?', T(101132, 0, .5, 'Bugün az oynadı.\nBeklesem mi?', altsiz=True)),
 P('Bekleme. {1} Her zamankinden az oynuyorsa, hiç hissetmiyorsan ya da düzeni değiştiyse hastaneni hemen ara. Gecenin üçü olsa bile.', B('Bekleme', 'gece de olsa ara', 'bakar', '#c8402f'), Li('Hastaneni hemen ara', 'Her zamankinden azsa', 'Hiç hissetmiyorsan', 'Düzeni değiştiyse', an=[.0, .3, .5])),
 P('Günde şu kadar tekme olmalı diye bir sayı yok. Her bebeğin düzeni kendine göre.', T(101136, 3, .48, 'Belli bir sayı yok')),
 P('İlk hareketler on altı ile yirmi dördüncü hafta arasında hissedilir. {1} Yirmi dördüncü haftada hâlâ hissetmediysen doktoruna söyle.', T(101143, 0, .5, '16–24. hafta'), T(101130, 1, .7, '24 oldu, hâlâ yoksa söyle')),
 P('Bunu hamile bir arkadaşına gönder. Bir gece lazım olabilir.', T(101133, 9, .55, 'Hamile arkadaşına gönder'), ara=.15)],
 kaynak=[k([1, 2, 3], N + 'pregnancy/keeping-well/your-babys-movements/', "Call your midwife or maternity unit immediately if your baby is moving less than usual; Do not wait until the next day, even if it's the middle of the night; There's no set number of movements; between 16 to 24 weeks")], kaynaksiz={'0': 'annenin sorusu', '4': 'kapanış, davet'}),
's_konus': dict(tohum=33, paragraf=[
 P('Bugün bana anne dedi! Gerçekten beni mi çağırdı?', T(49957, 1, .36, 'Bana “anne” dedi!', altsiz=True)),
 P('Belki henüz değil. {1} Bebekler bu heceyi önce sırf alıştırma olsun diye söyler. {2} Sonra senin sevindiğini görür, söylediğinin bir anlamı olduğunu fark eder.', B('ma ma ma', 'önce alıştırma', 'bakar', MAV), T(49974, 2, .52, 'Önce alıştırma yapıyor'), T(49958, 1, .42, 'Sonra yüzüne bakıyor')),
 P('Çok geçmeden seni çağırmak için söylemeye başlar. {1} Bir yaşına geldiğinde çoğu bebek en az bir kelime söyler.', T(49944, 5, .56, 'Sonra gerçekten çağırıyor', ustte=True), B('1 yaş', 'çoğu bebeğin en az bir kelimesi var', 'guler', YES)),
 P('Konuşması içine dert olduysa bekleme, doktoruna sor.', T(49971, 5, .62, 'İçine dert olduysa sor')),
 P('İlk kelimesi neydi? Yoruma yaz.', T(49949, 0, .5, 'İlk kelimesi neydi?'), ara=.15)],
 kaynak=[k([1, 2], A + 'baby/Pages/Language-Development-8-to-12-Months.aspx', 'they may also say "mama" just to practice saying the word; when you get excited they’ll realize they’ve said something meaningful; Before long they’ll use "mama" to summon you'), k([2, 3], A + 'toddler/Pages/Language-Delay.aspx', "By 1 year most babies will say at least 1 word; It's important to have your child evaluated if you are concerned")], kaynaksiz={'0': 'annenin sorusu', '4': 'kapanış, davet'}),
's_beyin': dict(tohum=34, paragraf=[
 P('Anne olduğumdan beri başka biri gibiyim. Beynim mi değişti?', T(49970, 1, .58, 'Beynim mi değişti?', altsiz=True)),
 P('Evet, gerçekten değişti. {1} Araştırmacılar ilk kez anne olan kadınların beynini hamilelikten önce ve sonra taradı. Bazı bölgelerde gri madde azalmıştı.', B('Evet.', 'taramalarda görüldü', 'bakar', MOR), T(101130, 3, .7, 'Hamilelikten önce ve sonra')),
 P('Kulağa kötü geliyor ama {1} değişen yerler başkalarını anlamaya yarayan bölgelerdi. Değişim en az iki yıl sürdü, babalarda görülmedi.', T(101134, 0, .47, 'Kötü mü? Hayır.', ustte=True, hiz=.5), {'tip': 'kiyas', 'bas': 'Beyin değişti mi?', 'sol': 'Anneler', 'sl': 'evet, en az 2 yıl sürdü', 'sag': 'Babalar', 'sr': 'bu çalışmada görülmedi'}),
 P('Araştırmacılar bunu anneliğe hazırlık olarak yorumluyor. {1} Değişimi büyük olanların bebeğine bağı da daha güçlü çıktı.', T(49971, 9, .64, 'Anneliğe hazırlık'), T(49958, 3, .42, 'Bağı daha güçlü')),
 P('Anne olunca sende ne değişti? Yoruma yaz.', T(49957, 2, .7, 'Sende ne değişti?'), ara=.15)],
 kaynak=[k([1, 2, 3], 'https://pubmed.ncbi.nlm.nih.gov/27991897/', 'reductions in gray matter (GM) volume in regions subserving social cognition; selective for the mothers; GM volume changes predicted measures of postpartum maternal attachment, suggestive of an adaptive process; endured for at least 2 years')], kaynaksiz={'0': 'annenin sorusu', '4': 'kapanış, davet'}, uyarisiz='beyin araştırması bilgisi, tavsiye ya da belirti yok'),
's_sut': dict(tohum=35, paragraf=[
 P('Sütüm bebeğime yetiyor mu? Nereden anlayacağım?', T(49971, 1, .52, 'Sütüm yetiyor mu?', altsiz=True)),
 P('Bezine bak. {1} Beşinci günden sonra, yirmi dört saatte en az altı ağır ıslak bez.', B('Bez say', 'cevap orada', 'guler', '#f26b4e'), B('6 bez', '5. günden sonra, 24 saatte en az', 'guler', MAV)),
 P('Dördüncü günden sonra, ilk haftalarda günde en az iki yumuşak sarı kaka.', B('2 kaka', '4. günden sonra, günde en az', 'guler', SAR)),
 P('İlk iki günde iki üç ıslak bez beklenen bir şey, korkma.', T(49970, 2, .58, 'İlk 2 gün: 2–3 bez')),
 P('Bezler azsa ya da uyanıkken canlı görünmüyorsa bekleme, doktoruna sor. {1} Doğumu yaklaşan arkadaşına gönder.', Li('Doktoruna sor', 'Islak bez azsa', 'Uyanıkken canlı değilse', an=[.02, .3]), T(101136, 6, .48, 'Doğumu yaklaşana gönder'), ara=.15)],
 kaynak=[k([1, 2, 3, 4], N + 'baby/breastfeeding-and-bottle-feeding/breastfeeding-problems/enough-milk/', 'From day 5 onwards at least 6 heavy, wet nappies every 24 hours; From the fourth day at least 2 soft, yellow poos every day for the first few weeks; In the first 48 hours only 2 or 3 wet nappies; healthy and alert when awake')], kaynaksiz={'0': 'annenin sorusu'}),
's_ekgida': dict(tohum=36, paragraf=[
 P('Altı aylık oluyor. Bebeğim ek gıdaya hazır mı?', T(49974, 4, .52, 'Ek gıdaya hazır mı?', altsiz=True)),
 P('Üç işareti birlikte görmen lazım. {1} Bir, oturuyor ve başını dik tutuyor. İki, yiyeceğe bakıp alıyor, ağzına götürüyor. Üç, yutuyor, diliyle geri itmiyor.', B('3 işaret', 'üçü birlikte', 'bakar', YES), Li('Hazır mı?', 'Oturuyor, başı dik', 'Alıp ağzına götürüyor', 'Yutuyor, geri itmiyor', an=[.02, .3, .7])),
 P('Bu da genellikle altı ay civarında olur.', T(49957, 0, .36, '6 ay civarı')),
 P('Başlarken iki şey yok. Tuz eklenmez. {1} Bir yaşını doldurmadan bal verilmez, ağır bir zehirlenme yapabilir.', B('Tuz yok', 'yemeğine ekleme', 'bakar', MUR), B('Bal yok', '1 yaşını doldurana kadar', 'bakar', SAR)),
 P('Erken doğduysa zamanını doktoruna sor. {1} İlk ne tattırdın, yoruma yaz.', T(49970, 0, .58, 'Erken doğduysa sor'), T(49944, 8, .56, 'İlk ne tattırdın?', ustte=True), ara=.15)],
 kaynak=[k([1, 2, 4], N + 'baby/weaning-and-feeding/babys-first-solid-foods/', 'There are 3 clear signs which, when they appear together from around 6 months of age: stay in a sitting position and hold their head steady; pick it up and put it in their mouth; swallow food rather than spit it back out. If prematurely, ask your health visitor or GP'), k([3], N + 'baby/weaning-and-feeding/foods-to-avoid-giving-babies-and-young-children/', "Do not add salt to your baby's food; Do not give your child honey until they're over 1 year old; infant botulism, which is a very serious illness")], kaynaksiz={'0': 'annenin sorusu'}),
's_yuru': dict(tohum=37, paragraf=[
 P('Yaşıtları yürüdü, benimki hâlâ yürümüyor. Geç mi kaldı?', T(49949, 0, .5, 'Yaşıtları yürüdü.\nGeç mi kaldı?', ustte=True, altsiz=True)),
 P('Dünya Sağlık Örgütü sekiz yüz on altı çocuğu izledi. {1} İlk adımlar sekizinci ay ile on yedinci ay arasına yayıldı.', T(49944, 8, .56, '816 çocuk izlendi', ustte=True), B('8–17 ay', 'ilk adımlar bu aralıkta', 'guler', YES)),
 P('Yüz çocuktan yaklaşık dördü hiç emeklemedi.', B('100’de 4', 'hiç emeklemeden geçti', 'guler', MAV)),
 P('Yürüteç öğretmiyor. {1} Amerikan Pediatri Akademisi kullanmayın diyor, çünkü devriliyor ve merdivenden düşürüyor.', B('Yürüteç', 'yürümeyi öğretmiyor', 'bakar', '#c8402f'), T(49949, 6, .5, 'Devriliyor, düşürüyor', ustte=True)),
 P('On sekiz ay olduysa ve yürümüyorsa doktoruna söyle. {1} Seninki kaçıncı ayda yürüdü?', B('18 ay', 'hâlâ yürümüyorsa doktoruna söyle', 'bakar', MUR), T(49944, 11, .56, 'Kaçıncı ayda yürüdü?', ustte=True), ara=.15)],
 kaynak=[k([1, 2], 'https://pubmed.ncbi.nlm.nih.gov/16817682/', '816 children; 4.3% did not exhibit hands-and-knees crawling; 8.2, 17.6 (walking alone)'), k([3], A + 'baby/Pages/Movement-8-to-12-Months.aspx', 'these devices do not help children learn to walk; strongly urges parents not to use baby walkers; tipping hazard; fall down stairs'), k([4], A + 'toddler/Pages/Developmental-Milestones-2-Year-Olds.aspx', 'Cannot walk by eighteen months')], kaynaksiz={'0': 'annenin sorusu'}),
's_ofke': dict(tohum=38, paragraf=[
 P('Markette kendini yere attı, herkes bize baktı. Ben nerede hata yaptım?', B('Markette kendini yere attı', '', 'aglar', '#f26b4e', altsiz=True)),
 P('Hata değil, yaşı bu. {1} Öfke nöbetleri on sekizinci ay civarında başlar, dört yaşında çok azalır. Markette olması da çok yaygın.', B('Hata değil', 'yaşı bu', 'aglar', MOR), B('18 ay – 4 yaş', 'başlar, sonra azalır', 'bakar', MAV)),
 P('Çünkü anlatmak istediği çok şey var ama anlatamıyor. Konuştukça nöbetler de azalır.', T(52242, 1, .45, 'Konuştukça azalıyor', ustte=True)),
 P('O an üç şey işe yarar. Aç mı, yorgun mu, ona bak. Dikkatini başka bir şeye çek. Hayır dediysen hayırda kal.', Li('O an ne yapmalı?', 'Aç mı, yorgun mu?', 'Dikkatini dağıt', 'Hayır dediysen hayırda kal', an=[.2, .48, .7])),
 P('Bağırmak nöbeti bitirmiyor. {1} Bunu dün markette kızaran anneye gönder.', B('Bağırma', 'nöbeti bitirmiyor', 'aglar', MUR), T(52242, 7, .45, 'O anneye gönder', ustte=True), ara=.15)],
 kaynak=[k([1, 2, 3, 4], N + 'baby/babys-development/behaviour/temper-tantrums/', "start at around 18 months; By the age of 4, tantrums are far less common; Once a child can talk more, they're less likely to have tantrums; Tantrums often happen in shops; tired or hungry; find something to distract them; do not change your mind; shouting back will not end the tantrum")], kaynaksiz={'0': 'annenin sorusu'}, uyarisiz='davranış önerisi, hastalık belirtisi yok')}
for a, d in V.items(): json.dump({'dikey': True, 'fps': 30, 'son': .5, 'bas': .05, 'tema': {}, **d}, open(f'{K}/is/{a}.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
print(*V)
