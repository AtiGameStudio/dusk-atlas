"""Noor at Night Ramazan serisi: iso/tilavet/enNNN.json + sahne + yt -> iso/videolar/<ad>.json
python iso/dua/en_ramazan_video.py en008"""
import json, sys

ORTAK = "\n\nEnglish meanings of the Quran and hadith in our own simple words, each with its source. Narration is voiced with an AI voice. No recitation, no sudden sounds.\nThe prophets are never depicted.\n\nGood night, and peace be upon you."
V = {
 'en008': dict(ad='en008_ramadan_duas', sahne='ramazan', ortam='gece',
   faz={"Ramadan Night": "gece", "When the new moon appears": "aksam", "The blessing of suhoor": "sahur", "The intention": "seher", "A fast of the tongue": "gunduz", "I am near": "ikindi", "At sunset": "iftar", "The night prayer": "fener", "One prayer for every night": "son"},
   thumb={"hazir": True, "t": 100, "yazi": [{"m": "RAMADAN DUAS", "b": 92, "y": 296}, {"m": "from suhoor to iftar", "b": 46, "y": 362, "k": 1, "w": 400}, {"m": "NEW MOON  ·  SUHOOR  ·  IFTAR  ·  NIGHT", "b": 34, "y": 658, "w": 600, "renk": "#ffd48a"}]},
   title="Ramadan Duas from Suhoor to Iftar | The Prophet's ﷺ Prayers for Every Part of the Day · Calm English",
   giris="One day of Ramadan, from the new moon to the night prayer: the dua for the crescent, the blessing of suhoor, the hour when prayers rise, the dua for breaking the fast, and the prayer for those who feed you. Read slowly, above the rooftops of an old city, as the light changes from night to dawn to sunset.",
   tags=["ramadan dua", "ramadan duas", "dua for iftar", "dua for breaking fast", "suhoor dua", "iftar dua in english", "ramadan 2027", "dua for fasting", "new moon dua", "ramadan sleep", "islamic sleep", "noor at night"],
   hash="#ramadan #dua #iftar"),
 'en009': dict(ad='en009_laylatul_qadr', sahne='kadir', ortam='sessiz',
   thumb={"hazir": True, "t": 130, "yazi": [{"m": "LAYLATUL", "b": 84, "y": 290}, {"m": "QADR", "b": 150, "y": 420}, {"m": "the dua of the night", "b": 46, "y": 488, "k": 1, "w": 400}]},
   title="Laylatul Qadr Dua & Story | Better Than a Thousand Months · Calm English for the Last Ten Nights",
   giris="Sit beside the Night of Decree for a while: the meaning of Surah al-Qadr, the first word in the cave of Hira, why the date was hidden, and the short prayer Aisha was taught for this night. Told slowly beside a window, until a soft dawn.",
   tags=["laylatul qadr", "laylatul qadr dua", "laylat al qadr", "night of decree", "night of power", "last ten nights of ramadan", "allahumma innaka afuwwun", "ramadan 2027", "ramadan dua", "surah qadr meaning", "islamic sleep story", "noor at night"],
   hash="#laylatulqadr #ramadan #dua"),
}


def zt(s): s = int(s); return f"{s // 60:02d}:{s % 60:02d}"


k = sys.argv[1]; C = V[k]; T = json.load(open(f'iso/tilavet/{k}.json', encoding='utf-8'))
bol, gor = [], {}
for t0, t1, et, _ in T['altyazi']:
    if et not in gor: gor[et] = t0; bol.append((t0, et))
bol[0] = (0, bol[0][1])
desc = C['giris'] + "\n\n" + "\n".join(f"{zt(t)} {e}" for t, e in bol) + ORTAK + "\n" + C['hash']
assert len(C['title']) <= 100, len(C['title'])
v = {"sahne": C['sahne'], "buyut": "yumusak", "fps": 24, "altyazi": False, "ortam": C['ortam'], "sure": T['sure'], "thumb": C['thumb'], "dil": "en"}
if 'faz' in C:
    assert all(e in gor for e in C['faz']), [e for e in C['faz'] if e not in gor]
    v['fazlar'] = sorted([[0 if e == bol[0][1] else round(gor[e], 1), f] for e, f in C['faz'].items()])
if k == 'en009':
    son = gor['Until the dawn']; v['safak'] = [round(son - 6, 1), round(T['sure'] - 28, 1)]
    v['magara'] = [round(gor['The first word'] + 8, 1), round(gor['Why we do not know the date'], 1)]
v['tilavet'] = T
v['yt'] = {"dil": "en", "title": C['title'], "description": desc, "tags": C['tags']}
json.dump(v, open(f"iso/videolar/{C['ad']}.json", 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(C['ad'], round(T['sure'] / 60, 1), 'dk,', len(bol), 'bölüm,', len(C['title']), 'karakter başlık', v.get('fazlar') or v.get('safak'))
