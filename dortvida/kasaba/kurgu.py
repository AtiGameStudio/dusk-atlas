"""Tahta kasaba 1: metin + çekim listesi. python dortvida/kasaba/kurgu.py metin | kur <ses klasörü>. Sayıların kaynağı: sayilar.mjs, saglam.mjs, kilit2.mjs (veri/).
Satır: (cümle, kış A/B/C, [gün0, gün1], [kamera0, kamera1], {sonra, ad, guven, etiket, kart, dur, sade})"""
import json, os, sys
K = os.path.dirname(os.path.abspath(__file__)); SES = "Algieba"
E = lambda e, n=13: ["ev", e, n]; P = lambda i, n=9, a=.503: ["kisi", i, n, a]; k = lambda a: [a]
MA, GE, KA, K2, AM, A2, GO, G2, OR, ME, M2 = map(k, "masa genis kasaba kasaba2 ambar ambar2 gol gol2 orman mezar mezar2".split())
BA = 0; INGA, BASIL, ERNST, EDDA, NELL, ALBIN, ARLO, JOSEF, ELI, ELSA, AGNES, OTTO = 49, 9, 29, 21, 73, 3, 6, 54, 25, 26, 2, 81
B = [
 [("It's the last day of winter. There are three and a half thousand meals left in this barn.", "B", [120.3, 120.6], [A2, AM], dict(sonra=.5)),
  ("And two people left to eat them.", "B", [120.74, 120.86], [K2, KA], dict(sonra=1.4, ad=[ELI, ELSA])),
  ("Nobody stole anything here. Nobody cheated. Everybody got exactly the same share, every single day.", "B", [44.25, 45.4], [A2, AM], dict(sonra=.6)),
  ("Then I ran the same winter again, with the same people, and I let them steal. Fifty-six of them made it to spring.", "A", [119.2, 120.6], [GE, KA], dict(sonra=.8)),
  ("A hundred people. Food for sixty. One winter. Here's what happened in there, because it's not what I expected.", "A", [3.2, 4.6], [MA, GE], dict(sonra=1.2))],
 [("Every one of these people is a small program. They have a name, a house, a job, and a temper.", "A", [4.22, 5.0], [KA, K2], dict()),
  ("Thirty-four of them fish, through holes in the ice.", "A", [5.3, 5.58], [GO, G2], dict()),
  ("Thirty-two cut firewood. Two are healers.", "A", [5.36, 5.62], [OR, OR], dict()),
  ("Four of them guard the barn. The rest keep the houses going.", "A", [5.9, 6.0], [A2, AM], dict(sonra=.5)),
  ("They all start winter with some reserves on them. When those run low, a person loses colour. When they hit zero, that person is gone.", "A", [36.7, 36.85], [E(1, 11), E(1, 9)], dict(sonra=.8)),
  ("Some of them are generous. Some are honest. Some really aren't. I rolled dice for that before day one, and I haven't touched it since.", "A", [6.7, 6.88], [K2, KA], dict(sonra=.4)),
  ("The barn holds seven thousand two hundred rations. That's enough to get sixty people through to spring.", "A", [6.3, 6.6], [AM, A2], dict(sonra=.4)),
  ("And the town has one rule. Take what's in the barn, divide it by the days that are left, and everybody gets the same.", "A", [7.72, 7.84], [k("tepe"), KA], dict(kart="The rule:|same share for everyone", sonra=.5)),
  ("Right now that's a bit more than half a ration a day. Not enough to live on. So they need that lake.", "A", [7.25, 7.6], [G2, GO], dict(sonra=1))],
 [("Winter opens with a two-day snowstorm. Nobody can fish.", "A", [1.3, 2.5], [GE, K2], dict(sonra=1)),
  ("After that, it honestly looks fine. Eighteen days in, nobody has died, and the town trusts each other more than it did at the start.", "A", [3, 18.5], [KA, GE], dict(guven=1, sonra=.6)),
  ("Well. Almost nobody is cheating.", "A", [18.4, 18.55], [GO, G2], dict(ad=[ERNST])),
  ("This is Ernst. On day three he started keeping most of his catch for himself. Nobody noticed.", "A", [18.4, 18.58], [P(ERNST, 11), P(ERNST, 7)], dict(ad=[ERNST], sonra=.8)),
  ("But look at the colours. The whole town is fading, and it's fading at the same speed.", "A", [22.7, 22.86], [K2, KA], dict(sonra=.8)),
  ("Day twenty-four, middle of the night. This is Inga. She's one of the four guards. Her job is to stop people stealing from the barn.", "A", [24.9, 24.94], [AM, A2], dict(ad=[INGA], sonra=.4)),
  ("She is the first person in town to get caught stealing from the barn.", "A", [24.94, 24.985], [P(INGA, 12), P(INGA, 7)], dict(ad=[INGA], sonra=1.6))],
 [("The next night it's Edda, and Nell. They get away with it.", "A", [25.9, 25.99], [KA, AM], dict(ad=[EDDA, NELL], guven=1, sonra=.5)),
  ("Then Agnes gets caught. Then Albin. Then three people in one night.", "A", [28.9, 28.985], [K2, AM], dict(ad=[ARLO, 30, 72], guven=1, sonra=.6)),
  ("Every time somebody's caught, the people who hear about it trust the town a little less. And people who don't trust the town start stealing sooner.", "A", [28.99, 41.5], [KA, KA], dict(guven=1, sonra=.6)),
  ("Get caught, and you lose half your share for ten days. Albin was caught on day twenty-seven.", "A", [35.7, 35.88], [E(1, 14), E(1, 10)], dict(ad=[ALBIN, ARLO], sonra=.3)),
  ("On day thirty-six he's the first to go. Arlo, from the same house, goes on the same day.", "A", [36.3, 36.7], [E(1, 10), E(1, 13)], dict(ad=[ALBIN, ARLO], sonra=2)),
  ("Up here, everyone gets a peg in their own colour.", "A", [37.3, 37.5], [ME, M2], dict(sonra=1.4)),
  ("Day forty-seven is the worst night. Ten people rob the barn for the first time, and four more get caught. One of the four is Inga. Again.", "A", [47.9, 47.99], [KA, AM], dict(ad=[INGA], guven=1, sonra=1)),
  ("On day twenty-four, trust was at eighty-one percent. By day fifty-four it's two.", "A", [48, 54.6], [GE, K2], dict(guven=1, sonra=.7)),
  ("Twenty-five people have died by then. I was pretty sure this town was finished.", "A", [54.3, 54.6], [M2, ME], dict(guven=1, sonra=1.6))],
 [("And then it gets better. I didn't expect that.", "A", [60, 66], [KA, GE], dict(sonra=.6)),
  ("On day forty-two, only seven people still had the strength to fish.", "A", [42.4, 42.56], [GO, GO], dict()),
  ("On day seventy-eight, there are twenty-three.", "A", [78.4, 78.56], [GO, GO], dict(sonra=1)),
  ("The people who stole are still standing. And because they're standing, they can work.", "A", [78.25, 78.45], [K2, GO], dict(sonra=.8)),
  ("It's still a hard winter. A five-day storm. More pegs on the hill.", "A", [88.2, 92.6], [KA, MA], dict(sonra=.8)),
  ("And this is Josef, one of the best fishermen in town. He makes it to day one hundred and twelve. Then the ice breaks under him.", "A", [111.4, 111.58], [P(JOSEF, 12, -.5), P(JOSEF, 8, -.5)], dict(ad=[JOSEF], sonra=.8)),
  ("Spring was eight days away.", "A", [113.3, 113.5], [G2, GO], dict(sonra=1.8)),
  ("Day one hundred and twenty. Fifty-six people are alive.", "A", [120.72, 120.86], [k("tepe"), KA], dict(sonra=.8)),
  ("Fifty-five of them stole from the barn at least once. The other one is Ernst.", "A", [120.4, 120.56], [P(ERNST, 13), P(ERNST, 7)], dict(ad=[ERNST], sonra=1.6))],
 [("So stealing was the problem, right? I went back to day one, and I made everybody honest.", "B", [1.3, 1.6], [MA, GE], dict(kart="Second winter:|nobody steals, nobody hides food", sonra=.5)),
  ("Same people, same houses, same storms. The only thing I changed is that nobody steals, and nobody hides food. Not even Ernst.", "B", [3, 20.5], [GE, KA], dict(guven=1, sonra=.6)),
  ("For six weeks it works. On day forty-two, ninety-five people are alive. In the town full of thieves, it was ninety-one.", "B", [21, 42.5], [KA, K2], dict(guven=1, sonra=.8)),
  ("But everyone has eaten exactly the same amount. So everyone runs out at exactly the same time.", "B", [42.72, 42.87], [K2, A2], dict(guven=1, sonra=.8)),
  ("Watch the lake. Day twenty-four, thirty-four people fishing.", "B", [24.4, 24.55], [GO, GO], dict()),
  ("Day thirty-six, eighteen.", "B", [36.42, 36.5], [GO, GO], dict()),
  ("Day forty-two. One.", "B", [42.42, 42.5], [GO, GO], dict(sonra=.8)),
  ("Day forty-eight.", "B", [48.4, 48.55], [GO, GO], dict(sonra=2.2)),
  ("Nobody has the strength to walk to the ice any more. In twelve days, forty-six people die.", "B", [42.6, 54.5], [KA, M2], dict(sonra=1.2)),
  ("And the barn is still more than half full. Because the rule says that food is for later.", "B", [54.3, 54.6], [A2, AM], dict(sonra=1.2)),
  ("The survivors finally get a full share each. But a full share only keeps you standing still. Nobody gets strong enough to fish, or to cut wood.", "B", [60, 84], [K2, GE], dict(sonra=.6)),
  ("On day eighty-eight the big storm comes back, and there's nothing left to burn.", "B", [88.2, 92.9], [GE, KA], dict(sonra=1.4)),
  ("Two people see the spring. Eli and Elsa. They live in the same house.", "B", [120.77, 120.815], [P(ELI, 12), P(ELI, 7)], dict(ad=[ELI, ELSA], sonra=.8)),
  ("Trust, one hundred percent. Three thousand, five hundred and thirty-six rations, still in the barn.", "B", [120.4, 120.6], [AM, A2], dict(guven=1, sonra=2))],
 [("I thought I'd broken something. So I built a hundred and fifty new towns, with new people and new weather, and ran them both ways.", "B", [1.2, 24], [MA, GE], dict(sade=1, sonra=.5)),
  ("With thieves, a typical town ends with fifty people alive. An honest one ends with three.", "A", [118.3, 118.6], [GE, GE], dict(sade=1, kart="150 towns, typical result|with thieves: 50     honest: 3", sonra=1.2)),
  ("Then I changed the settings. Fatter people. Fewer fish. A milder winter. No sickness at all. Thirteen versions, and the honest town did worse in every one.", "B", [70, 90], [KA, K2], dict(sade=1, sonra=.8)),
  ("I don't think honesty is what killed them. I think it was the rule.", "B", [97.72, 97.85], [K2, AM], dict(sonra=.8)),
  ("An equal share was too small to live on. The thieves broke that rule. Some people got too much, some got nothing, and the ones who got too much could still walk out to the lake.", "A", [70.3, 70.55], [K2, GO], dict(sonra=1))],
 [("So can you save the honest town without a single thief? I tried the nice ideas first.", "C", [1.3, 1.6], [GE, KA], dict(sonra=.5)),
  ("Give everyone a full share from day one. The barn runs empty before spring, and a typical town ends with six.", "B", [118.4, 118.6], [ME, M2], dict(sade=1, kart="Full share for everyone:|6 alive", sonra=.6)),
  ("Give the weakest people the most. Better. Twenty-six.", "B", [60.74, 60.86], [A2, K2], dict(sade=1, kart="The weakest eat most:|26 alive", sonra=.8)),
  ("Then I tried one line that didn't feel very kind. If you go out on the ice, you eat one and a half shares.", "C", [6.74, 6.86], [AM, A2], dict(kart="New rule:|if you fish, you eat 1.5 shares", sonra=.8)),
  ("Same winter. Same honest people. No thieves.", "C", [7, 42.5], [GE, GO], dict(sonra=.5)),
  ("On day forty-eight, when the lake was empty last time, thirty-three people are out there fishing.", "C", [48.4, 48.56], [GO, G2], dict(sonra=1.4)),
  ("It isn't a miracle. Plenty of people still die.", "C", [52, 66], [KA, MA], dict(sonra=.6)),
  ("But in spring there are fifty-two of them. Last time it was two.", "C", [120.72, 120.86], [k("tepe"), KA], dict(sonra=1.8))],
 [("One more thing, and it's the part I keep thinking about.", "A", [10.72, 10.85], [KA, K2], dict(sonra=.4)),
  ("I went back to the first town, the one with the thieves. I took one person out, and ran the winter again and again without them. Then the next person. Then the next. All one hundred.", "A", [12, 24], [MA, KA], dict(sade=1, sonra=.6)),
  ("For most people, it hardly makes a difference. Two people stand out.", "A", [24.72, 24.86], [KA, A2], dict(sade=1, sonra=.5)),
  ("Basil, one of the healers. Take him away, and about five more people die.", "A", [24.77, 24.815], [P(BASIL, 8, BA), P(BASIL, 6, BA)], dict(ad=[BASIL], sonra=.8)),
  ("And the other one is Inga.", "A", [24.94, 24.985], [P(INGA, 12), P(INGA, 7)], dict(ad=[INGA], sonra=1.4)),
  ("The guard who went for the barn on thirteen different nights. Without her, over four hundred winters, the town loses four or five more people on average.", "A", [47.935, 47.99], [A2, P(INGA, 9)], dict(ad=[INGA], sonra=.6)),
  ("I've got a guess about why. I'd rather hear yours first.", "A", [120.77, 120.815], [P(INGA, 11), P(INGA, 7)], dict(ad=[INGA], sonra=1.2)),
  ("These fifty-six are staying. They'll fix the roofs, and next time something else is coming for them. So write me one rule for the barn. I'll run the best one.", "A", [120.3, 120.62], [KA, GE], dict(sonra=.8)),
  ("And there's one red screw somewhere on this table.", "A", [120.72, 120.9], [GE, MA], dict(sonra=4.5))],
]
def main():
    if sys.argv[1] == "metin":
        json.dump({"ses": SES, **{f"osl_kasaba{i + 1}": [s[0] for s in b] for i, b in enumerate(B)}}, open(f"{K}/metin.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); print(sum(len(s[0].split()) for b in B for s in b), "kelime", [len(b) for b in B]); return
    C = sys.argv[2]; tr = len(sys.argv) > 3 and sys.argv[3] == "tr"; ek = "_tr" if tr else ""; T = .3; PL = []; A = []
    for i, b in enumerate(B):
        D = json.load(open(f"{C}/osl_kasaba{i + 1}.json")); assert len(D) == len(b)
        for j, (s, d) in enumerate(zip(b, D)):
            q = s[4]; bas = T if PL else 0; son = round(T + d + q.get("sonra", .3), 3); p = {"t": [round(bas, 3), son], "kis": s[1], "g": s[2], "kam": s[3], **{a: q[a] for a in ("ad", "guven", "sade", "etiket") if a in q}}
            if "kart" in q: p["kart"] = {"s": __import__("tr").KART[q["kart"]] if tr else q["kart"], "t": .4}
            PL.append(p); A.append([round(T, 3), f"osl_kasaba{i + 1}_{j}.wav"]); T = son
        T = round(T + .5, 3); PL[-1]["t"][1] = T
    json.dump({"sahne": "osl_kasaba", "sure": T, "fps": 30, "buyut": "yumusak", **({"dil": "tr"} if tr else {}), "anlat": A, "plan": PL}, open(f"{K}/../../iso/sahneler/osl_kasaba{ek}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0); print("süre", T, "çekim", len(PL))
main()
