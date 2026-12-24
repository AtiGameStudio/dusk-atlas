"""Noor at Night en004-en007: iso/tilavet/enNNN.json + sahne ayarı + yt -> iso/videolar/<ad>.json
python iso/dua/en_video_yaz.py en004   (bölüm zamanları altyazı etiketlerinden)"""
import json, sys

ORTAK = "\n\nEnglish meanings of the Quran and hadith in our own simple words, each with its source. Narration is voiced with an AI voice. No recitation, no music beats, no sudden sounds.\nThe prophets are never depicted.\n\nGood night, and peace be upon you."
V = {
 'en004': dict(ad='en004_sleep_protection', sahne='hat', ortam='kalem', altyazi=False,
   thumb={"hazir": True, "t": 300, "yazi": [{"m": "The Prophet's ﷺ", "b": 40, "y": 175, "k": 1, "renk": "#7a4214"}, {"m": "NIGHT ROUTINE", "b": 66, "y": 262}, {"m": "FOR PROTECTION", "b": 58, "y": 335}, {"m": "Ayat al-Kursi · 3 Quls · Before Sleep Duas", "b": 26, "y": 405, "k": 1, "renk": "#7a4214"}]},
   title="Duas Before Sleeping for Protection | The Prophet's ﷺ Night Routine · Ayat al-Kursi Meaning",
   giris="What did the Prophet, peace be upon him, do every night before he slept? Wudu, the right side, Ayat al-Kursi, the last two verses of al-Baqarah, the three Quls, and a few short words of protection. All with authentic sources, slowly, in English.",
   tags=["dua before sleeping", "dua before sleeping for protection", "night routine sunnah", "ayatul kursi before sleep", "3 quls before sleep", "islamic sleep", "duas before sleep", "sunnah before sleeping", "bedtime duas", "protection dua", "noor at night"],
   hash="#dua #sunnah #islamicsleep"),
 'en005': dict(ad='en005_anxiety_duas', sahne='ebru', ortam='sessiz', altyazi=True,
   altyaziStil={"boy": 46, "renk": "&H00F4F0EA", "kenar": "&H00402018", "cizgi": 3.5, "italik": True, "etiket": False, "marj": 70, "yan": 200},
   thumb={"hazir": True, "t": 200, "yazi": [{"m": "DUAS FOR ANXIETY", "b": 84, "y": 290}, {"m": "7 prayers the Prophet ﷺ made in worry", "b": 40, "y": 370, "k": 1}]},
   title="Duas for Anxiety Before Sleep | 7 Prophetic Duas for Worry & Sadness · Calm English",
   giris="Some nights the mind does not stop. These are seven prayers the Prophet, peace be upon him, made in worry, grief and distress, each with its source and meaning, read slowly over flowing ebru marbling.",
   tags=["dua for anxiety", "dua for anxiety and sleep", "dua for worry", "dua for sadness", "dua for stress", "dua of distress", "hasbunallah", "dua of yunus", "islamic duas", "calm before sleep", "noor at night"],
   hash="#dua #anxiety #islam"),
 'en006': dict(ad='en006_kids_ant_hoopoe', sahne='gecelambasi', ortam='gece', altyazi=False,
   thumb={"hazir": True, "t": 140, "yazi": [{"m": "Bedtime Story", "b": 40, "y": 120, "k": 1, "renk": "#f2e6cc", "x": 560}, {"m": "THE LITTLE ANT", "b": 66, "y": 200, "x": 560}, {"m": "& the Hoopoe · Prophet Sulayman", "b": 28, "y": 250, "k": 1, "renk": "#f2e6cc", "x": 560}]},
   title="Islamic Bedtime Story for Kids | The Little Ant & the Hoopoe · Prophet Sulayman · Bedtime Duas",
   giris="A gentle bedtime story from the Quran: Prophet Sulayman, the little ant who cared for her friends, and the hoopoe who brought true news. Then we say the Prophet's bedtime words together, until little eyes feel sleepy.",
   tags=["islamic bedtime stories for kids", "islamic stories for kids", "prophet stories for kids", "prophet sulayman", "story of the ant", "hoopoe story", "bedtime duas for kids", "muslim kids", "quran stories for kids", "noor at night"],
   hash="#islamicstories #kids #bedtimestory"),
 'en007': dict(ad='en007_sleepers_cave', sahne='kapadokya', ortam='col', altyazi=True,
   altyaziStil={"boy": 44, "renk": "&H00F4F0F0", "kenar": "&H00301810", "cizgi": 3.5, "italik": True, "etiket": False, "marj": 50, "yan": 240},
   thumb={"hazir": True, "t": 0, "yazi": [{"m": "309 YEARS ASLEEP", "b": 80, "y": 150, "x": 60}, {"m": "The Sleepers of the Cave", "b": 40, "y": 208, "x": 64, "w": 640, "serif": 1, "renk": "#ffd9a8"}, {"m": "Surah Al-Kahf · a story for sleep", "b": 26, "y": 252, "x": 66, "w": 500, "renk": "#e8e0ff"}]},
   title="Islamic Bedtime Story for Adults | The Sleepers of the Cave · Surah Al-Kahf · Calm Sleep",
   giris="A few young believers, a cave, a dog, and a sleep of three hundred and nine years. The story of the People of the Cave from Surah al-Kahf, told slowly for the night, with the verses' meanings and sources, over a quiet valley of caves.",
   tags=["islamic bedtime stories for adults", "people of the cave", "ashab al kahf", "surah kahf story", "sleepers of the cave", "quran stories", "islamic sleep story", "prophet stories for adults", "calm islamic story", "noor at night"],
   hash="#quranstories #surahkahf #sleepstory"),
}


def zt(s): s = int(s); return f"{s // 60:02d}:{s % 60:02d}"


k = sys.argv[1]; C = V[k]; T = json.load(open(f'iso/tilavet/{k}.json', encoding='utf-8'))
bol, gor = [], set()
for t0, t1, et, _ in T['altyazi']:
    if et not in gor: gor.add(et); bol.append((t0, et))
bol[0] = (0, bol[0][1])
desc = C['giris'] + "\n\n" + "\n".join(f"{zt(t)} {e}" for t, e in bol) + ORTAK + "\n" + C['hash']
assert len(C['title']) <= 100, len(C['title'])
v = {"sahne": C['sahne'], "buyut": "yumusak", "fps": 24, "altyazi": C['altyazi'], "ortam": C['ortam'], "sure": T['sure'], "thumb": C['thumb'], "dil": "en"}
if 'altyaziStil' in C: v['altyaziStil'] = C['altyaziStil']
v['tilavet'] = T
v['yt'] = {"dil": "en", "title": C['title'], "description": desc, "tags": C['tags']}
json.dump(v, open(f"iso/videolar/{C['ad']}.json", 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(C['ad'], round(T['sure'] / 60, 1), 'dk,', len(bol), 'bölüm,', len(C['title']), 'karakter başlık')
