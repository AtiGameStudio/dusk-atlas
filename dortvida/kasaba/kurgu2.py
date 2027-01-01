"""Kasaba sana emanet (osl_karar): seçimli video. python dortvida/kasaba/kurgu2.py metin | kur <ses klasörü>. Sayılar: pisir2.mjs, olay2.mjs, sayilar2.mjs (veri/).
Blok adı -> satırlar; satır: (cümle, kış, [gün0, gün1], [kamera0, kamera1], {sonra, ad, guven, etiket, kart, sec, yab}). {X} = X bloğunun başlangıç zamanı."""
import json, os, sys
K = os.path.dirname(os.path.abspath(__file__)); SES = "Algieba"
P = lambda i, n=9, a=.503: ["kisi", i, n, a]; k = lambda a: [a]; E = lambda e, n=13: ["ev", e, n]
MA, GE, KA, K2, AM, A2, GO, G2, OR, ME, M2, TE, Y1, Y2, Y3 = map(k, "masa genis kasaba kasaba2 ambar ambar2 gol gol2 orman mezar mezar2 tepe yab yab2 yab3".split())
FLORA, INGA, MAGDA, ERNST, ENID, HEDDA, ANTON, HENRIK, TOVE = 20, 31, 40, 18, 17, 25, 2, 26, 54
KAPI = lambda y: [("Day fifty, in the middle of a storm that won't stop. The barn needs an answer.", y, [50.3, 50.5], [K2, AM], dict(guven=1, sonra=.3)),
  ("A, twice as many guards. B, no guards at all. They go out and work, and the door stays open.", y, [50.5, 50.7], [AM, A2], dict(sonra=5, sec=[("Twice as many|guards", y[:2] + "A", .3), ("No guards,|open door", y[:2] + "B", 2.6)]))]
SEC2 = lambda y: ("A, let them in. B, send them away.", y, [25.36, 25.5], [Y1, Y1], dict(yab="dur", sonra=5.5, sec=[("Let them in", y[0] + "A", .2), ("Send them away", y[0] + "B", 1.8)]))
B = {
"giris": [
  ("Twenty-four strangers just walked out of the forest, and there's a storm right behind them. Do you let them in?", "AAA", [25.3, 25.42], [Y3, Y1], dict(yab="dur", sade=1, sonra=.8)),
  ("That's going to be your call. This town is a simulation, and I ran every answer you could give it.", "AAA", [2.2, 3.4], [MA, GE], dict(sonra=.5)),
  ("Fifty-six people live here. They're the ones who made it through last winter. The pegs on the hill are the ones who didn't.", "AAA", [3.4, 3.7], [ME, M2], dict(sonra=.5)),
  ("This barn holds enough to get thirty-three people to spring.", "AAA", [3.3, 3.55], [AM, A2], dict(sonra=.7)),
  ("You get three decisions. When one comes up, pick a side and jump to the time on the board. The times are in the description too.", "AAA", [4.25, 4.6], [KA, GE], dict(sonra=.4)),
  ("Or don't touch anything, and you'll see every winter, one after another.", "AAA", [4.6, 4.8], [GE, KA], dict(sonra=.8))],
"D1": [
  ("It's the first day of winter. How do you share the food?", "AAA", [1.3, 1.5], [K2, AM], dict(sonra=.3)),
  ("A, everybody gets the same. B, if you go out on the ice to fish, you eat one and a half.", "AAA", [1.5, 1.7], [AM, A2], dict(sonra=5.5, sec=[("Same share|for everyone", "A", .3), ("If you fish,|you eat 1.5", "B", 2.4)]))],
"A": [
  ("Same share for everyone. Right now that's a bit more than half a meal a day.", "AAA", [3, 9.5], [KA, GE], dict(sonra=.4)),
  ("It's a quiet start. Flora goes through the ice on day nineteen, and she's the only one you lose in the first twenty-four days.", "AAA", [19.4, 19.52], [P(FLORA, 13, -.5), P(FLORA, 8, -.5)], dict(ad=[FLORA], sonra=.9)),
  ("But fishing is hard work. The people who fish were the strongest in town on day one. Now they're the weakest.", "AAA", [24.4, 24.56], [GO, G2], dict(sonra=.5)),
  ("And this is Magda. She guards the barn. She's also the first one who stole from it.", "AAA", [24.72, 24.86], [KA, A2], dict(ad=[MAGDA], guven=1, sonra=.8)),
  ("Then, on day twenty-five, you see them. Twenty-four people, hungry, and some of them know how to fish. You can't even feed the ones you've got.", "AAA", [25.25, 25.36], [Y2, Y2], dict(yab="dur", sonra=.4)), SEC2("AAA")],
"B": [
  ("If you fish, you eat one and a half. Everybody else gets a bit more than half a meal.", "BAA", [3, 9.5], [KA, GO], dict(sonra=.4)),
  ("It works, for the ones who fish. Twenty-four days in, they're stronger than when winter started.", "BAA", [24.4, 24.56], [GO, G2], dict(sonra=.4)),
  ("Everyone else has burned through more than half of what they had.", "BAA", [24.74, 24.86], [K2, KA], dict(sonra=.7)),
  ("Magda guards the barn. On day seventeen she gets caught inside it.", "BAA", [17.93, 17.985], [P(MAGDA, 12), P(MAGDA, 7)], dict(ad=[MAGDA], sonra=1.2)),
  ("And on day twenty-five, there are people standing at the edge of the forest. Twenty-four of them, hungry, with a storm coming in.", "BAA", [25.25, 25.36], [Y2, Y2], dict(yab="dur", sonra=.4)), SEC2("BAA")],
"AA": [
  ("You let them in. Most of them move into the houses that last winter emptied.", "AAA", [25.42, 25.6], [Y2, Y2], dict(yab="gel", etiket="Same share, strangers in", sonra=.5)),
  ("That's seventy-nine people now, and each of them gets less than half a meal.", "AAA", [26.72, 26.86], [TE, KA], dict(etiket="Same share, strangers in", sonra=.5)),
  ("By day forty, only seven of them can still walk to the lake.", "AAA", [40.4, 40.56], [GO, GO], dict(etiket="Same share, strangers in", guven=1, sonra=.9)),
  ("Trust goes from eighty-two percent to three. Sixty-one people have been in that barn at night by now, your guards included.", "AAA", [49.9, 49.99], [KA, AM], dict(etiket="Same share, strangers in", guven=1, sonra=.6)),
  ("The storm comes back on day forty-nine. Thirty-eight people are left.", "AAA", [44, 49.8], [GE, KA], dict(etiket="Same share, strangers in", guven=1, sonra=.9)), *KAPI("AAA")],
"AB": [
  ("You send them away. They go back into the trees. I can't tell you what happens to them, because the simulation stops at the edge of the table.", "ABA", [25.42, 25.55], [Y3, Y3], dict(yab="git", etiket="Same share, strangers out", sonra=1.4)),
  ("So it's fifty-five of you, on seven tenths of a meal. It should be enough for a while.", "ABA", [26.5, 31.5], [KA, GE], dict(etiket="Same share, strangers out", sonra=.5)),
  ("Day forty. Two people are fishing.", "ABA", [40.4, 40.56], [GO, GO], dict(etiket="Same share, strangers out", sonra=1.3)),
  ("By the time the storm comes back, forty people are left. And the barn is still two thirds full.", "ABA", [44, 49.7], [K2, A2], dict(etiket="Same share, strangers out", guven=1, sonra=.9)), *KAPI("ABA")],
"BA": [
  ("You let them in. Ten of them can fish, and in this town that means they eat.", "BAA", [25.42, 25.6], [Y2, Y2], dict(yab="gel", etiket="Fishers eat more, strangers in", sonra=.5)),
  ("Look at the lake on day forty. Twenty-nine people out there.", "BAA", [40.4, 40.56], [GO, G2], dict(etiket="Fishers eat more, strangers in", sonra=.8)),
  ("Now look at everyone who isn't on it.", "BAA", [40.73, 40.85], [K2, KA], dict(etiket="Fishers eat more, strangers in", guven=1, sonra=1.3)),
  ("Trust hits one percent. On day forty-nine alone, eight people die, and you're down to fifty-two.", "BAA", [43.5, 49.8], [KA, M2], dict(etiket="Fishers eat more, strangers in", guven=1, sonra=1.1)), *KAPI("BAA")],
"BB": [
  ("You send them away. They turn around without a word, and the snow fills in their footprints.", "BBA", [25.42, 25.55], [Y1, Y1], dict(yab="git", etiket="Fishers eat more, strangers out", sonra=1.3)),
  ("And it goes well. On day forty, nineteen people are fishing, and since the strangers left you've lost two.", "BBA", [40.4, 40.56], [GO, G2], dict(etiket="Fishers eat more, strangers out", sonra=.6)),
  ("Fifty people alive when the storm comes back. But the ones who don't fish have almost nothing left in them.", "BBA", [45, 49.8], [GE, KA], dict(etiket="Fishers eat more, strangers out", guven=1, sonra=.9)), *KAPI("BBA")],
"AAA": [
  ("Twice as many guards. Enid robs the barn anyway, and she gets caught four times before spring. She dies on day one hundred and seventeen.", "AAA", [61.93, 61.985], [P(ENID, 12), P(ENID, 7)], dict(ad=[ENID], guven=1, sonra=.8)),
  ("But the food lasts. On the final night there are twenty-one meals left in the barn.", "AAA", [96, 119.6], [KA, AM], dict(sonra=.6)),
  ("Twenty-nine people alive. Thirteen of them are strangers.", "AAA", [120.72, 120.86], [TE, KA], dict(sonra=3.5, kart="Your town: 29 alive|Try again: {D1}"))],
"AAB": [
  ("No guards. For weeks, this looks like the best idea you've had. Trust is climbing, and on day eighty-eight thirty-eight people are still alive.", "AAB", [56, 88.6], [GE, KA], dict(guven=1, sonra=.6)),
  ("Nobody stopped taking, though. On day one hundred and fifteen, the barn is empty.", "AAB", [115.3, 115.6], [AM, A2], dict(sonra=1.2)),
  ("Eight days before spring you had thirty-five people. Thirteen of them don't get there.", "AAB", [112, 120.6], [KA, M2], dict(sonra=1)),
  ("Twenty-two people alive.", "AAB", [120.72, 120.86], [TE, KA], dict(sonra=4, kart="Your town: 22 alive|Try again: {D1}"))],
"ABA": [
  ("Twice as many guards. In six days they catch twelve people, and everyone they catch loses half their food.", "ABA", [50.9, 50.99], [KA, AM], dict(guven=1, sonra=.7)),
  ("Most of those twelve are gone within two weeks.", "ABA", [51, 63], [K2, M2], dict(guven=1, sonra=.8)),
  ("After that everyone gets a full meal, every day. There's hardly anybody left to share with.", "ABA", [70, 119], [GE, A2], dict(sonra=.7)),
  ("Twenty people alive. Six hundred and ninety meals nobody ate.", "ABA", [120.72, 120.86], [TE, KA], dict(sonra=3.8, kart="Your town: 20 alive|Try again: {D1}"))],
"ABB": [
  ("You leave the door open, and people calm down. Nobody gets punished any more, and from day fifty-three to day eighty, nobody dies.", "ABB", [53, 80.6], [KA, GE], dict(guven=1, sonra=.6)),
  ("Then another five-day storm hits. On its last day, twenty-one houses have no firewood.", "ABB", [88.3, 92.7], [GE, KA], dict(sonra=.8)),
  ("You lose seven people in ten days.", "ABB", [92.8, 102], [KA, M2], dict(sonra=.9)),
  ("Twenty-eight make it. All of them are from the town.", "ABB", [120.72, 120.86], [TE, KA], dict(sonra=3.8, kart="Your town: 28 alive|Try again: {D1}"))],
"BAA": [
  ("Twice as many guards. The fishing holds up. Firewood is the problem. On day seventy-two, three people are cutting it for the whole town.", "BAA", [72.4, 72.58], [OR, GO], dict(sonra=.7)),
  ("When the barn runs dry on day ninety-seven, they live on whatever came out of the lake that day.", "BAA", [90, 104], [A2, GO], dict(sonra=.6)),
  ("Twenty-seven alive, and every one of them fishes. The healers are gone, and so are the woodcutters.", "BAA", [120.4, 120.56], [GO, G2], dict(sonra=.4)),
  ("There's nobody else left.", "BAA", [120.72, 120.86], [TE, KA], dict(sonra=3.8, kart="Your town: 27 alive|Try again: {D1}"))],
"BAB": [
  ("No guards. On day eighty you've got forty-six people alive. No other choice gets that many that far.", "BAB", [54, 80.6], [K2, GE], dict(guven=1, sonra=.6)),
  ("And they eat like forty-six people. The barn is empty on day eighty-seven.", "BAB", [87.3, 87.6], [AM, A2], dict(sonra=.8)),
  ("The next morning, the big storm starts.", "BAB", [88.3, 92.8], [GE, KA], dict(sonra=1.6)),
  ("Twenty-seven people alive.", "BAB", [120.72, 120.86], [TE, KA], dict(sonra=4, kart="Your town: 27 alive|Try again: {D1}"))],
"BBA": [
  ("Twice as many guards. It's too late for the hungry ones. Eleven people die in three days.", "BBA", [50.8, 54.4], [KA, M2], dict(guven=1, sonra=.9)),
  ("The lake keeps the rest going. This is Hedda. Nobody in town catches more fish than she does.", "BBA", [100.42, 100.56], [P(HEDDA, 12, -.5), P(HEDDA, 7, -.5)], dict(ad=[HEDDA], sonra=.6)),
  ("Her house runs out of firewood, and she freezes on the last day of winter.", "BBA", [120.3, 120.6], [E(13, 14), E(13, 10)], dict(ad=[HEDDA], sonra=1.4)),
  ("Twenty-five people alive.", "BBA", [120.74, 120.86], [TE, KA], dict(sonra=3.8, kart="Your town: 25 alive|Try again: {D1}"))],
"BBB": [
  ("No guards. The hungriest still die that week, but trust goes up, and it keeps going up until spring.", "BBB", [51, 70], [KA, GE], dict(guven=1, sonra=.6)),
  ("Inga goes for the barn eleven times this winter. These days nobody says a word.", "BBB", [120.77, 120.815], [P(INGA, 12), P(INGA, 7)], dict(ad=[INGA], sonra=.8)),
  ("Thirty-three people alive. That's exactly how many this barn was supposed to feed.", "BBB", [120.4, 120.6], [AM, KA], dict(guven=1, sonra=.8)),
  ("And twenty-four you didn't let in.", "BBB", [120.7, 120.82], [Y1, Y1], dict(sonra=4, kart="Your town: 33 alive|Try again: {D1}"))],
"son": [
  ("I ran all of this in a hundred and fifty other towns as well, to see if there's a right answer.", "AAA", [2, 20], [MA, GE], dict(sade=1, sonra=.4)),
  ("If you took the strangers in, the guards usually save more people. If you sent them away, it's the open door. So there isn't one rule that's always right.", "AAA", [25.72, 25.86], [K2, A2], dict(sade=1, sonra=.8, kart="Strangers in: guards|Strangers out: open door")),
  ("Three people from the town are alive in all eight winters. Anton, Henrik and Ernst. All three fish.", "BBB", [120.42, 120.56], [GO, G2], dict(sade=1, ad=[ANTON, HENRIK, ERNST], sonra=.8)),
  ("So, how many people are in your town, and did you let the strangers in? Write both down there.", "BBB", [120.3, 120.6], [KA, GE], dict(sade=1, sonra=.8)),
  ("There's one red screw on this table, too.", "BBB", [120.72, 120.9], [GE, MA], dict(sade=1, sonra=4.5))],
}
SIRA = list(B); ORT = {"AAA": "Same share, strangers in, guards", "AAB": "Same share, strangers in, open door", "ABA": "Same share, strangers out, guards", "ABB": "Same share, strangers out, open door", "BAA": "Fishers eat more, strangers in, guards", "BAB": "Fishers eat more, strangers in, open door", "BBA": "Fishers eat more, strangers out, guards", "BBB": "Fishers eat more, strangers out, open door"}
sn = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"
def main():
    if sys.argv[1] == "metin":
        json.dump({"ses": SES, **{f"osl_karar{i + 1}": [s[0] for s in B[b]] for i, b in enumerate(SIRA)}}, open(f"{K}/metin2.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1); print(sum(len(s[0].split()) for b in B.values() for s in b), "kelime", {b: len(B[b]) for b in SIRA}); return
    C = sys.argv[2]; tr = sys.argv[3:4] == ["tr"]; ek = "_tr" if tr else ""; cv = __import__("tr2").cevir if tr else (lambda q: q); T = .3; PL = []; A = []; Z = {}
    for i, b in enumerate(SIRA):
        D = json.load(open(f"{C}/osl_karar{i + 1}.json")); assert len(D) == len(B[b]), (b, len(D))
        if PL: T = round(int(T) + 1.02, 3); PL[-1]["t"][1] = T  # blok tam saniyede başlar ki atlanan dakika cümlenin başına denk gelsin
        Z[b] = T if PL else 0
        for j, (s, d) in enumerate(zip(B[b], D)):
            q = s[4]; o = .35 if j == 0 and PL else 0; bas = T if PL else 0; son = round(T + o + d + q.get("sonra", .3), 3); p = {"t": [round(bas, 3), son], "kis": s[1], "g": s[2], "kam": s[3], **{a: q[a] for a in ("ad", "guven", "sade", "etiket", "yab", "kart", "sec") if a in q}}
            if b in ORT: p["etiket"] = ORT[b]
            if "etiket" in p: p["etiket"] = cv(p["etiket"])
            PL.append(p); A.append([round(T + o, 3), f"osl_karar{i + 1}_{j}.wav"]); T = son
    T = round(T + .5, 3); PL[-1]["t"][1] = T
    for p in PL:
        if "kart" in p: p["kart"] = {"s": cv(p["kart"]).replace("{D1}", sn(Z["D1"])), "t": .9}
        if "sec" in p: p["sec"] = {"o": [{"s": cv(s), "z": sn(Z[h]), "t": t} for s, h, t in p["sec"]]}
    json.dump({"sahne": "osl_kasaba", "veri": "sahneler/osl_karar_veri.json", "sure": T, "fps": 30, "buyut": "yumusak", **({"dil": "tr"} if tr else {}), "anlat": A, "bolum": Z, "plan": PL}, open(f"{K}/../../iso/sahneler/osl_karar{ek}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0); print("süre", sn(T), "çekim", len(PL)); print({b: sn(z) for b, z in Z.items()})
main()
