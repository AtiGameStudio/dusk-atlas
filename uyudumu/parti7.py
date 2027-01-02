"""3. parti (14 Oca 2027 sonrası), gövdesi GERÇEK GÖRÜNTÜ: python uyudumu/parti7.py → is/*.json. Planlanmış 1. ve 2. partiye dokunmaz."""
import json
from parti3 import K, PM, Mz, MAJ, SICAK, k, P, T, O, MERCK, DIY, OST
from parti4 import V as V4
from parti5 import V as V5
from parti3 import V as V3
D = lambda s: s.replace('*', '')
S = lambda sn, no, kb, x, dev, z=1.0, **o: P(D(dev), sn, T(no, kb, x, dev, z, **o))
KAY = lambda ad: next(v[ad] for v in (V3, V4, V5) if ad in v)['kaynak']
PHON, PARK, PARK2, SALIN = 'cRFaXIGvJE9', 'crAf3ZzeSve', 'cMJILCcpu0X', 'c7tOICTtWY9'
def kur(tohum, muzik, par, kay, kz, uy): return dict(tohum=tohum, muzik=muzik, paragraf=par, kaynak=kay, kaynaksiz={str(i): a for i, a in kz.items()}, uyarisiz=uy)
V = {
's_kitap': kur(97, Mz(84, 'piyano', .5, SICAK), [
  S(2.9, 4542, .2, .38, 'Kitabı okuyup *geçiyor musun?*', bant=1),
  S(3.4, 10388, .5, .42, '19 deneyde *2594 çocuğa* bakıldı.', bant=1),
  S(3.6, 4542, 4, .38, 'Birlikte bakmak dilini *biraz* geliştirdi.', bant=1),
  S(3.0, 10388, 4, .42, 'Sayfada dur: *“Bu ne yapıyor?”*', bant=1),
  S(3.0, 4874, 2, .33, 'Cevabını bekle. Sonra *bir kelime ekle.*', bant=1),
  S(3.0, 4874, 9, .33, 'Ezberlediği kitap *hangisi?* Yoruma yaz.', efekt='parla', bant=1)], [k([1, 2], PM + '30737957/', '19 RCTs (Ntotal = 2,594; Mchildage = 1-6 years). Overall, book-sharing interventions had a small sized effect on both expressive language (d = 0.41) and receptive language (d = 0.26)')], {0: 'soru', 3: 'öneri', 4: 'öneri', 5: 'davet'}, 'dil gelişimi kaygısında çocuk doktoruna danış notu açıklamada'),
's_mutfak': kur(107, Mz(100, 'kalimba', .9, MAJ), [
  S(2.9, 101164, 0, .36, 'Mutfakta yardım edince *ne değişiyor?*'),
  S(3.4, 101155, 1, .45, '47 çocuk. Yarısı yemeği *anne babasıyla* yaptı.', devB=84),
  S(3.4, 101155, 13, .5, 'Yapanlar *%76 daha çok salata* yedi.'),
  S(3.2, 101169, 2, .45, 'Kendilerini de *daha iyi* hissettiler.'),
  S(3.2, 101173, 1, .4, 'Küçüğe iş ver: *yıka, karıştır, diz.*'),
  S(3.0, 101172, 7, .3, 'Seninki mutfakta *ne yapıyor?* Yoruma yaz.', efekt='parla')], [k([1, 2, 3], PM + '24709485/', '47 children aged 6 to 10 years. Children in the child cooks condition ate significantly more salad 41.7 g (76.1%). reported significantly increased feelings of valence (feeling positive)')], {0: 'soru', 4: 'öneri', 5: 'davet'}, 'mutfak güvenliği ve iştah kaygısında doktor notu açıklamada'),
's_yapboz': kur(113, Mz(98, 'kalimba', .9, MAJ), [
  S(3.0, 40417, 0, .36, 'Yapbozla oynayanlar *neyde iyi çıktı?*'),
  S(3.4, 4553, 5, .4, '53 çocuk *2 ile 4 yaş* arasında evde izlendi.'),
  S(3.8, 42182, 1, .42, 'Yapbozla oynayanlar şekilleri *zihninde çevirmede* daha iyiydi.', devB=78),
  S(3.2, 42165, 3, .5, 'Sebebi yalnız yapboz mu, *belli değil.*'),
  S(3.4, 40417, 2.6, .4, 'Yaparken söyle: *“çevir, köşesi, yanına.”*'),
  S(3.0, 42167, 2, .6, 'Seninki *kaç parçalık* yapıyor? Yoruma yaz.', efekt='parla')], [k([1, 2, 3], PM + '22040312/', 'Children and parents (n = 53) were observed at home between 2 and 4 years of age (26 to 46 months). Children who were observed playing with puzzles performed better on this task than those who did not, controlling for parent education, income')], {0: 'soru', 4: 'öneri', 5: 'davet'}, 'oyun; küçük parça uyarısı açıklamada'),
's_kostum': kur(137, Mz(112, 'kalimba', 1.1, MAJ), [
  S(2.9, 43358, 0, .5, 'Kostümünü *çıkarmıyor mu?*', bant=1),
  S(3.4, 43359, 0, .5, '180 çocuğa *sıkıcı bir iş* verildi.', bant=1),
  S(3.4, 43361, 1, .5, 'Kahraman olanlar *en uzun* çalıştı.', bant=1),
  S(3.2, 43325, 1, .55, 'Yaşları *4 ve 6*. Yanda oyun vardı.', bant=1),
  S(3.4, 42169, 3, .45, 'Sor: *“Astronot olsa nasıl toplar?”*', bant=1),
  S(3.0, 43358, 7, .5, 'Seninki bugün *kim?* Yoruma yaz.', efekt='parla', bant=1)], [k([1, 2, 3], PM + '27982409/', 'Four- and 6-year-old children (N = 180) were asked to complete a repetitive task for 10 min while having the option to take breaks by playing an extremely attractive video game. children who impersonated an exemplar other-in this case a character, such as Batman-spent the most time working')], {0: 'soru', 4: 'öneri', 5: 'davet'}, 'sağlık konusu değil'),
's_pelus': kur(151, Mz(90, 'kalimba', .8, MAJ), [
  S(3.0, 10470, 0, .42, 'Oyuncaklar bir gece *kitapçıda kaldı.*', bant=1),
  S(3.4, 10470, 4, .42, '42 çocuk sabah *fotoğrafları gördü.*', bant=1),
  S(3.4, 10388, 1, .42, 'Oyuncağına *kitap okuyan* çocuk arttı.', bant=1),
  S(3.2, 4569, 9, .52, 'Hevesleri *3 günde* azaldı.', bant=1),
  S(3.2, 4569, 1, .45, 'Bir ay sonra hatırlatıldı, *yine arttı.*', bant=1),
  S(3.4, 10470, 6, .42, 'Akşam sor: *“Bugün ona ne okuyorsun?”*', bant=1),
  S(3.0, 10388, 5, .42, 'Seninkinin pelüşünün *adı ne?* Yoruma yaz.', efekt='parla', bant=1)], [k([1, 2, 3, 4], PM + '28280787/', "Forty-two children who attended preschool participated in the study. The results indicated that the number of children who read picture books to stuffed animals increased following the program, but the program's effect decreased within three days. One month later, the children were reminded of the stuffed animal sleepover program. The number of children who read picture books to stuffed animals increased again after the reminder."), k([0], 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5333530/', 'in the current study, the program was conducted in a bookstore; The children then put their stuffed animals to sleep')], {5: 'öneri', 6: 'davet'}, 'sağlık konusu değil'),
's_resim': kur(163, Mz(82, 'piyano', .5, SICAK), [
  S(3.0, 4543, 0, .52, 'Üzgünken ona *ne çizdirmeli?*', bant=1),
  S(3.4, 4543, 2, .52, 'Çocuklara onları *üzen bir an* hatırlatıldı.', bant=1),
  S(3.4, 43352, 2, .4, 'Kimi o anı çizdi, *kimi başka şey.*', bant=1),
  S(3.4, 43352, 8, .5, '*Başka şey* çizenler daha çok rahatladı.', bant=1),
  S(3.4, 52237, 0, .45, 'Kopya çizmek *o kadar* rahatlatmadı.', bant=1),
  S(3.4, 43352, 5, .5, 'Boş kâğıt ver: *“Canın ne isterse çiz.”*', bant=1),
  S(3.0, 43352, 12, .6, 'Seninki en çok *ne çiziyor?* Yoruma yaz.', efekt='parla', bant=1)], [k([1, 2, 3, 4], PM + '22963448/', "To induce a negative mood, we asked children to think of a disappointing event. In both studies, mood improved significantly more in the distract than in the vent or copy condition.")], {0: 'soru', 5: 'öneri', 6: 'davet'}, 'günlük üzüntü; uzun süren üzüntüde doktor notu açıklamada'),
's_kopek': kur(179, Mz(104, 'kalimba', 1.0, MAJ), [
  S(3.0, 101233, 0, .5, 'Köpekle büyüyen çocuk *farklı mı?*', bant=1),
  S(3.2, 101239, 0, .68, 'Küçük çocuklu *1646 aileye* soruldu.', bant=1),
  S(3.4, 101221, 1, .61, 'Köpekli evde arkadaş sorunu *daha azdı.*', bant=1),
  S(3.4, 101230, 3, .55, 'Köpekle sık oynayan *daha yardımseverdi.*', bant=1),
  S(3.0, 101239, 9, .69, 'Sebep köpek mi, *belli değil.*', bant=1),
  S(3.2, 101233, 5, .5, 'Küçük çocuğu köpekle *yalnız bırakma.*', bant=1),
  S(3.0, 101221, 4, .58, 'Seninki *hangi hayvanı* istiyor? Yoruma yaz.', efekt='parla', bant=1)], [k([1, 2, 3, 4], PM + '32624570/', 'We surveyed 1646 parents. Children from dog-owning households had reduced likelihood of peer problems (OR = 0.60). active play with the family dog three or more times/week (OR = 1.74) increased the likelihood of prosocial behaviors.')], {0: 'soru', 5: 'güvenlik önerisi', 6: 'davet'}, 'güvenlik uyarısı videonun içinde: küçük çocuk köpekle yalnız bırakılmaz'),
's_odul': kur(191, Mz(96, 'kalimba', .8, MAJ), [
  S(3.0, 8727, 0, .26, 'Yardım edince *ödül verme.*', bant=1),
  S(3.2, 8727, 5, .30, '20 aylık çocuklara *küçük işler* verildi.', bant=1),
  S(3.2, 101172, 1, .45, 'Kimi ödül aldı, *kimi övgü.*', bant=1),
  S(3.4, 8727, 11, .30, 'Ödül alanlar sonra *daha az* yardım etti.', bant=1),
  S(3.2, 4565, 12, .55, 'Şunu söyle: *“Bana yardım ettin.”*', bant=1),
  S(3.0, 8727, 16, .28, 'Seninki *neye* yardım ediyor? Yoruma yaz.', efekt='parla', bant=1)], [k([0, 1, 2, 3], PM + '18999339/', 'After 20-month-old infants received a material reward during a treatment phase, they subsequently were less likely to engage in further helping during a test phase as compared with infants who had previously received social praise or no reward at all.')], {4: 'öneri', 5: 'davet'}, 'sağlık konusu değil'),
's_dans': kur(211, Mz(122, 'kalimba', 1.2, MAJ), [
  S(2.8, 4565, 0, .40, 'Temizliğe *dans molası* ver.', bant=1),
  S(3.0, 4565, 5, .74, '48 bebek müzikle *zıplatıldı.*', bant=1),
  S(3.4, 4565, 13, .55, 'Ritmi tutturana *daha çok* yardım ettiler.', bant=1),
  S(2.8, 4565, 19, .50, 'Sizin *dans şarkınız* ne? Yoruma yaz.', efekt='parla', bant=1)], [k([1, 2], PM + '25513669/', 'each of 48 14-month-old infants was held by an assistant and gently bounced to music while facing the experimenter, who bounced either in-synchrony or out-of-synchrony. 14-month-old infants were more likely to help the experimenter after having been bounced to music in synchrony with her')], {0: 'öneri', 3: 'davet'}, 'sağlık konusu değil'),
}
if __name__ == '__main__':
    for a, v in V.items(): json.dump({'sessiz': True, 'dikey': True, 'fps': 30, **v}, open(f'{K}/is/{a}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(*V)
