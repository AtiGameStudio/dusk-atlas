"""Metin + çekim listesi (One Screw Left uzun 1). python dortvida/park1000/kurgu.py metin → metin.json (osl_anlat okur) ; kurgu.py kur <ses klasörü> → iso/sahneler/osl_park.json
Satır: (metin, veri, kamera, {hiz, bas, sonra: cümleden sonra bekleme, kart, no, surdur: önceki çekimin saati sürsün}). Sayıların kaynağı veri/sayilar.json ve pisir.mjs çıktısı."""
import json, os, sys
K = os.path.dirname(os.path.abspath(__file__)); SES = "Orus"
t, y, u, o, g, h = (lambda ad: (lambda no=410: [ad, no]))("tek"), None, None, None, None, ["hepsi", 410]
y = lambda no=410: ["yan", no]; u = lambda no=410: ["ust", no]; o = lambda no=410: ["orta", no]; g = lambda no=410: ["genis", no]
KIR = "#b3261e"
B = [
 [("This car is four point two metres long. The space is three.", "t600", [t(), y()], dict(bas=1, hiz=1.1)),
  ("Nobody showed it how to do that. It got there because I changed one rule, and then I couldn't change it back.", "t600", [y(), g()], dict(surdur=1, hiz=1.1, sonra=.8)),
  ("Here's the whole setup. One thousand cars, and each car gets its own street.", "g1", [o(), h], dict(sonra=.6)),
  ("Every car has a tiny brain. Eight numbers go in: where the space is, which way the car is pointing, how fast it's going, and how close the bumpers are.", "g1", [t(), t()], dict(bas=0, hiz=.35)),
  ("Two numbers come out. Steering and pedal.", "g1", [t(), u()], dict(surdur=1, hiz=.35)),
  ("In between there are a hundred and thirty-four settings, and at the start all of them are random.", "g1", [o(), g()], dict(bas=0, hiz=1, sonra=.7))],
 [("Parking scores points, and quick parking scores a bit more. Touch a parked car and you're out.", "g2", [o(), o()], dict(kart="Old rule:|touch a parked car and you're out")),
  ("The best drivers get copied, with small random changes. That's one generation. Then we go again.", "g2", [o(), g()], dict(surdur=1, sonra=.5)),
  ("Generation one. A thousand cars, no driving lessons.", "g1", [g(), h], dict(bas=0, hiz=1.3, sonra=3)),
  ("Eight hundred and fifty-two crashed. Nobody parked.", "g1", [h, h], dict(surdur=1, hiz=3, sonra=1)),
  ("By generation ten, forty-one of them get in. The rest have at least worked out where the space is.", "g10", [o(467), g(467)], dict(hiz=1.6, sonra=1.5)),
  ("Generation fifty. Two hundred and seventy-six.", "g50", [h, h], dict(hiz=2.4, sonra=3)),
  ("From here on, whenever enough of them manage it, I shrink the space by five centimetres.", "g150", [t(212), o(212)], dict(hiz=1, sonra=.8)),
  ("Generation one hundred and fifty. Almost half of them park now.", "g150", [h, h], dict(hiz=2, bas=2, sonra=2.6))],
 [("And then it stops getting better.", "g300", [o(650), g(650)], dict(hiz=1.2, sonra=1)),
  ("At generation three hundred the space is five metres sixty-five, and it barely moves any more.", "g300", [u(655), u(655)], dict(bas=0, hiz=.8, sonra=.6)),
  ("Maybe they only needed more time. So I took a copy of the whole crowd and gave it three hundred more generations of the same thing.", "k600", [g(), h], dict(hiz=.9)),
  ("They won five centimetres.", "k600", [h, h], dict(surdur=1, hiz=2, sonra=1.4)),
  ("The other copy got one new rule. Touching a parked car is no longer a crash. If you push it, it slides.", "t301", [t(353), t(353)], dict(bas=1.6, hiz=.6, kart="New rule:|touching is not a crash", renk=KIR, sonra=1)),
  ("The points stay exactly the same. There's no reward for pushing, and I never mention it.", "t301", [o(), o()], dict(bas=0, hiz=1.2, sonra=.5)),
  ("The very first generation under the new rule jumps to seven hundred and thirty-five. They were already nearly good enough. They just kept dying from small bumps.", "t301", [g(), h], dict(surdur=1, hiz=1.3, sonra=1.5))],
 [("So the space starts shrinking again, and this time it doesn't get stuck.", "t350", [o(312), g(312)], dict(hiz=1.3, sonra=1.2)),
  ("Fifty generations later we're at four eighty-five.", "t350", [y(312), y(312)], dict(bas=1, hiz=1.2, sonra=1)),
  ("At generation three hundred and ninety-one, the space becomes shorter than the car.", "t391", [u(570), u(570)], dict(hiz=.7, sonra=2.5)),
  ("There's no gap that fits any more. You have to make one.", "t391", [y(570), t(570)], dict(bas=2, hiz=1, sonra=2)),
  ("At four hundred and sixty the space hits three metres. That's my own limit, I set it as a joke.", "t460", [g(), h], dict(hiz=1.6, sonra=2.5)),
  ("Watch one of them closely. It reverses in, and its tail meets the car behind.", "t600", [u(), u()], dict(bas=0, hiz=.75)),
  ("And it just keeps going. It pushes that car back almost two metres, straightens up, and it's done. One move.", "t600", [y(), y()], dict(surdur=1, hiz=.75, sonra=2.5)),
  ("Generation six hundred. Nine hundred and forty-one out of a thousand.", "t600", [h, h], dict(bas=2, hiz=2.2, sonra=3)),
  ("I ran the whole thing three times from scratch, with different random brains. Every time, the old rule got stuck above five metres, and the new one went all the way down to three.", "t600", [g(228), g(770)], dict(bas=3, hiz=1, sonra=.8))],
 [("Then I gave these experts an easy one. Six and a half metres. You could park that half asleep.", "unut", [t(568), o(568)], dict(hiz=1, sonra=1.5)),
  ("Seven. Seven cars out of a thousand.", "unut", [g(), h], dict(surdur=1, hiz=3, sonra=2.5)),
  ("They had practised tiny spaces for so long that a normal one made no sense to them.", "unut", [y(568), y(568)], dict(bas=0, hiz=1, sonra=.5)),
  ("And it would be easy to blame the new rule for that. But the copy that kept the old rule had forgotten its wide spaces too. You lose whatever you stop practising.", "k600", [o(), g()], dict(bas=0, hiz=1, sonra=1)),
  ("Now for the part I was looking forward to. I put the old rule back. Seven metres, plenty of room, but no touching.", "d601", [t(250), t(250)], dict(bas=0, hiz=.42, kart="Old rule is back:|no touching", renk=KIR, sonra=.5)),
  ("Same drivers. Go.", "d601", [h, h], dict(bas=0, hiz=1, sonra=5)),
  ("One car. Nine hundred and ninety-nine wrecks, and one car that got lucky.", "d601", [h, o(467)], dict(surdur=1, hiz=1, sonra=1.5))],
 [("But they come back fast. Five generations in, three hundred and forty-four of them can park politely again.", "d605", [g(), h], dict(hiz=1.6, sonra=1.5)),
  ("At twenty it's eight hundred. The first time around, they never got that far in three hundred.", "d620", [h, h], dict(hiz=2, sonra=2.5)),
  ("So the skill was still in there somewhere, under all the pushing.", "d620", [o(228), o(228)], dict(bas=1, hiz=1, sonra=.8)),
  ("One last test. I took the pushers and gave every car a random space, anything from three to seven metres, a new one each time.", "m800", [t(566), g(566)], dict(hiz=.8, sonra=.5)),
  ("Two hundred generations later, eight hundred and seventy-two of them park, whatever they get.", "m800", [g(), h], dict(surdur=1, hiz=1.6, sonra=2.5)),
  ("This is the best one. Same brain in every street. In the big spaces it parks without touching anybody.", "sampiyon", [t(410), t(430)], dict(hiz=.8, sonra=1)),
  ("In the small ones, it pushes. Nobody told it when to be polite.", "sampiyon", [t(490), t(530)], dict(bas=1.5, hiz=.8, sonra=2)),
  ("I tested it a thousand times at each size. It never failed between three metres and six and a half. At two eighty it failed every single time.", "sampiyon", [o(470), o(470)], dict(bas=0, hiz=.8, sonra=1)),
  ("In fairness, my parked cars slide more easily than real ones. Please don't try this on your street.", "m800", [y(586), o(586)], dict(bas=1, hiz=1, sonra=.8)),
  ("There's one red screw somewhere on this board. And if you could change one rule for these cars, which one would it be? I'll run it.", "m800", [g(467), h], dict(bas=0, hiz=1, sonra=4))],
]
def main():
    tr = sys.argv[-1] == "tr"; ek = "_tr" if tr else ""
    if tr:
        from tr import TR, KART
        assert [len(b) for b in B] == [len(b) for b in TR]
        for b, q in zip(B, TR):
            for i, m in enumerate(q): b[i] = (m, *b[i][1:3], {**b[i][3], **({"kart": KART[b[i][3]["kart"]]} if "kart" in b[i][3] else {})})
    if sys.argv[1] == "metin": json.dump({"ses": SES, **{f"osl_park{i + 1}": [s[0] for s in b] for i, b in enumerate(B)}}, open(f"{K}/metin{ek}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); print(sum(len(s[0].split()) for b in B for s in b), "kelime", [len(b) for b in B]); return
    C = sys.argv[2]; T = .3; P = []; A = []; saat = 0
    for i, b in enumerate(B):
        D = json.load(open(f"{C}/osl_park{i + 1}.json"))
        assert len(D) == len(b)
        for j, (s, d) in enumerate(zip(b, D)):
            q = s[3]; bas = T if P else 0; son = round(T + d + q.get("sonra", .35), 3); hz = q.get("hiz", 1)
            kb = saat if q.get("surdur") else q.get("bas", 0); saat = kb + (son - bas) * hz
            p = {"t": [round(bas, 3), son], "veri": s[1], "kam": s[2], "hiz": hz, "bas": round(kb, 3)}
            if "kart" in q: p["kart"] = {"s": q["kart"], "t": .2, **({"r": q["renk"]} if "renk" in q else {})}
            P.append(p); A.append([round(T, 3), f"osl_park{i + 1}_{j}.wav"]); T = son
        T = round(T + .4, 3); P[-1]["t"][1] = T
    json.dump({"sahne": "osl_park", **({"dil": "tr"} if tr else {}), "sure": T, "fps": 30, "buyut": "yumusak", "anlat": A, "plan": P}, open(f"{K}/../../iso/sahneler/osl_park{ek}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0); print("süre", T, "çekim", len(P))
main()
