"""Tahta Adamlar Ligi metinleri (videolar.json'a ekler; öteki kayıtlara dokunmaz)."""
import json
D='dortvida/videolar.json'; V=json.load(open(D,encoding='utf-8')); SV="\n\nThere is one red screw hidden in the picture. Found it?"; ST="\n\nGörüntüde bir tane kırmızı vida saklı. Buldun mu?"
PE="\n\nEvery wooden man here is a physics simulation. The voice-over was written after the result, and the round ran once. Points per round: 10, 8, 6, 5, 4, 3, 2, 1."
PT="\n\nBuradaki bütün tahta adamlar fizik simülasyonu. Metin sonuç belli olduktan sonra yazıldı. Bölüm puanları: 10, 8, 6, 5, 4, 3, 2, 1."
PE=PE.replace(", and the round ran once","")
E=["marble league","physics simulation","wooden men","elimination","satisfying","simulation race"]
def e(ad,yayin,b,a,bt,at):
    V.setdefault(ad,{}).update(baslik=b+' #shorts',aciklama=a+PE+SV,etiketler=E,baslik_tr=bt+' #shorts',aciklama_tr=at+PT+ST,yayin=yayin,kategori='24'); assert max(len(V[ad]['baslik']),len(V[ad]['baslik_tr']))<=100,ad
e('osl_lig1','2026-12-29 20:00',"24 wooden men, one earthquake. Pick a team before it starts.","Round 1 of 3. Eight teams of three stand on a shaking table, and each quake is stronger than the last. Fall off and you're out.\n\nNext round, 2 January: a wrecking ball. Which team are you taking?","24 tahta adam, bir deprem. Başlamadan takımını seç.","3 bölümün ilki. Üçer kişilik sekiz takım sallanan bir masada duruyor, her sarsıntı bir öncekinden sert. Düşen eleniyor.\n\nSonraki bölüm 2 Ocak'ta: yıkım topu. Sen hangi takımdansın?")
e('osl_lig2','2027-01-02 20:00',"This wrecking ball aims at whoever is still standing","Round 2 of 3. The same eight teams, and Varnish won the earthquake. Now a wrecking ball swings at the men who are left.\n\nThe final is on 8 January, on a rope bridge that comes apart. Who takes the cup?","Bu yıkım topu ayakta kim kaldıysa ona nişan alıyor","3 bölümün ikincisi. Aynı sekiz takım; depremi Varnish kazanmıştı. Şimdi top, kalan adamların üstüne sallanıyor.\n\nFinal 8 Ocak'ta, kopan bir ip köprüde. Kupayı kim alır?")
e('osl_lig3','2027-01-08 20:00',"24 men on a rope bridge that is losing its planks. The final.","Round 3 of 3. Woodworm United lead by one point, and the planks start to go.\n\nWhat should the next season's course be? The comment we like most gets built.","Tahtaları kopan ip köprüde 24 adam. Final.","3 bölümün sonuncusu. Woodworm United bir puan önde, köprünün tahtaları kopmaya başlıyor.\n\nYeni sezonun parkuru ne olsun? En beğendiğimiz yorumu yapacağız.")
json.dump(V,open(D,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
