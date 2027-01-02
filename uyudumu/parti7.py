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
}
if __name__ == '__main__':
    for a, v in V.items(): json.dump({'sessiz': True, 'dikey': True, 'fps': 30, **v}, open(f'{K}/is/{a}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(*V)
