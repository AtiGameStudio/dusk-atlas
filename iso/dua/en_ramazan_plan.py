"""Noor at Night Ramazan serisi planları (tilavet YOK). python iso/dua/en_ramazan_plan.py -> iso/dua/en008..*.json
Biçim en_plan_yaz.py ile aynı: '# etiket', '~N' sn boşluk, her satır bir TTS çağrısı. Hadis numaraları 25 Ara 2026'da hadis veri tabanından kontrol edildi."""
import json, re

V = {}
V['en008_ramadan_duas'] = """
# Ramadan Night
Ramadan is a month with its own kind of silence. The hour before dawn. The last minutes before sunset. The long, quiet nights. Tonight we will walk through one day of Ramadan, from the new moon to the night prayer, and gather its small prayers along the way.
~5
There is nothing you need to memorize. Close your eyes, let your breath grow slow, and just listen.
~8
# When the new moon appears
The month begins with a thin line of light in the western sky. When the Prophet, peace be upon him, saw a new moon, he would say: O Allah, bring it over us with blessing and faith, with safety and Islam. My Lord and your Lord is Allah. Jami at-Tirmidhi, three thousand four hundred fifty-one.
~4
Notice how gentle this prayer is. He looked at the moon, and asked for a peaceful month. And then he spoke to the moon itself, and reminded it, and us, that we share the same Lord.
~8
And in the Quran we read: The month of Ramadan is the one in which the Quran was sent down, a guidance for people. Allah wants ease for you, and He does not want hardship for you. Chapter two, verse one hundred eighty-five.
~10
# The blessing of suhoor
Now it is the last part of the night. The streets are still dark. One window lights up, and then another. Somewhere, someone is warming bread, and trying not to wake the children.
~3
The Prophet, peace be upon him, said: Eat the meal before dawn, for there is blessing in it. Sahih al-Bukhari, one thousand nine hundred twenty-three.
~3
And he said: How good are dates, as the believer's meal before dawn. Sunan Abu Dawud, two thousand three hundred forty-five.
~4
This is also the hour when prayers rise. The Prophet, peace be upon him, told us that in the last third of every night, our Lord says: Who is calling upon Me, that I may answer him? Who is asking of Me, that I may give to him? Who is seeking My forgiveness, that I may forgive him? Sahih al-Bukhari, one thousand one hundred forty-five.
~5
So before the first light, ask. In your own words, in your own language. A short prayer is enough.
~10
# The intention
Then the sky turns pale, and the fast begins. The intention lives in the heart. It is simply knowing that tomorrow, you will fast for the sake of Allah.
~3
The Prophet, peace be upon him, said: Whoever fasts the month of Ramadan with faith, and hoping for reward, his past sins will be forgiven. Sahih al-Bukhari, one thousand nine hundred one.
~10
# A fast of the tongue
The day is long, and the body grows quiet. But the fast is more than hunger. The Prophet, peace be upon him, called fasting a shield. And he taught us that if someone insults us, or wants to quarrel, we should answer: I am fasting. Sahih al-Bukhari, one thousand nine hundred four.
~4
Three small words. I am fasting. They close the door on anger, and they leave the heart at rest.
~8
In the same hadith he said: The fasting person has two moments of joy. One when he breaks his fast, and one when he meets his Lord.
~10
# I am near
Among the verses about Ramadan, there is one verse about prayer. It sits right in the middle of them, like a lamp in the middle of a room.
~3
When My servants ask you about Me, I am near. I answer the prayer of the one who calls, when he calls upon Me. Chapter two, verse one hundred eighty-six.
~5
I am near. Let those words stay with you for a moment.
~14
# At sunset
Now the light turns gold, and then rose. The table is ready. A glass of water. A few dates. And everyone is waiting for the same moment.
~3
Anas said: The Prophet, peace be upon him, used to break his fast with a few fresh dates before he prayed. If there were no fresh dates, then with dried dates. And if there were none of those, then with a few sips of water. Sunan Abu Dawud, two thousand three hundred fifty-six.
~4
And when he broke his fast, he would say: The thirst has gone, the veins are moist, and the reward is certain, if Allah wills. Sunan Abu Dawud, two thousand three hundred fifty-seven.
~4
Listen to it once more, slowly. The thirst has gone. The veins are moist. And the reward is certain, if Allah wills.
~10
# For the one who feeds you
If you break your fast in someone's home, there is a prayer for them too. The Prophet, peace be upon him, ate bread and olive oil in the house of a companion, and then he said: May those who fast break their fast with you. May the righteous eat your food. And may the angels pray for you. Sunan Abu Dawud, three thousand eight hundred fifty-four.
~4
And he said: Whoever gives a fasting person food to break his fast, will have a reward like his, and nothing will be taken away from the reward of the one who fasted. Jami at-Tirmidhi, eight hundred seven.
~10
# The night prayer
Then the lanterns are lit, and the night opens. The Prophet, peace be upon him, said: Whoever stands in prayer in the nights of Ramadan with faith, and hoping for reward, his past sins will be forgiven. Sahih al-Bukhari, thirty-seven.
~4
Ibn Abbas said that the Prophet was the most generous of people, and that he was even more generous in Ramadan, when the angel Gabriel met him every night and went through the Quran with him. In those nights, he was more generous than the freely blowing wind. Sahih al-Bukhari, six.
~10
# One prayer for every night
And if you remember only one prayer tonight, let it be the one the Prophet made more than any other. Our Lord, give us good in this world, and good in the hereafter, and protect us from the punishment of the fire. Sahih al-Bukhari, six thousand three hundred eighty-nine.
~6
Our Lord, give us good in this world. And good in the hereafter. And protect us from the punishment of the fire.
~12
The day is complete. The table is cleared, the lanterns are burning low, and there is time to rest before the next suhoor. May Allah accept your fast, your prayers, and your tired, quiet heart. Good night.
~25
"""
V['en009_laylatul_qadr'] = """
# A night in the last ten
There is one night in the year that the Quran calls better than a thousand months. No one can tell you with certainty which night it is. It comes quietly, somewhere in the last ten nights of Ramadan, and it leaves with the dawn.
~5
Tonight, we will sit beside that night for a while. Let your shoulders rest. Let your breath become slow.
~8
# Better than a thousand months
The Quran gives this night a chapter of its own. It is only five verses long. Here is its meaning.
~3
We sent it down on the Night of Decree. And what will make you understand what the Night of Decree is? The Night of Decree is better than a thousand months.
~3
In it, the angels and the Spirit descend, by the permission of their Lord, with every command. Peace it is, until the rising of the dawn. Chapter ninety-seven.
~6
A thousand months is more than eighty-three years. A whole lifetime, folded into a single night.
~5
And look at the last word used to describe it. Peace. Peace it is, until the rising of the dawn.
~12
# The first word
It was in the month of Ramadan that the Quran came down. Before that, the Prophet, peace be upon him, had come to love being alone. He would go up to a cave in Mount Hira, and spend many nights there in worship.
~3
Then, one night, the angel came to him with the first word. Read. Read, in the name of your Lord who created. Sahih al-Bukhari, three.
~3
He came down from the mountain with his heart trembling, and went home to Khadijah, and said: Cover me, cover me. And they covered him, until the fear had left him.
~4
Then Khadijah told him: Allah will never disgrace you. You keep the ties of family. You carry the burdens of the weak. You help the poor, and you honor the guest.
~5
So the greatest message began with a night, a cave, a single word, and a blanket placed with love around someone's shoulders.
~12
# Why we do not know the date
One day the Prophet, peace be upon him, came out to tell the people which night it was. But two men were quarrelling, and the knowledge of it was lifted away. He said: Perhaps that is better for you. Look for it in the last nights. Sahih al-Bukhari, two thousand twenty-three.
~4
Perhaps that is better for you. Because a hidden night teaches us to treat every night as if it could be the one.
~4
And he said: Search for the Night of Decree in the odd nights of the last ten nights of Ramadan. Sahih al-Bukhari, two thousand seventeen.
~10
# The house that stayed awake
Aisha, may Allah be pleased with her, said: When the last ten nights began, the Prophet would tighten his belt, keep the night alive with prayer, and wake his family. Sahih al-Bukhari, two thousand twenty-four.
~4
And he said: Whoever stands in prayer on the Night of Decree, with faith and hoping for reward, his past sins will be forgiven. Sahih al-Bukhari, one thousand nine hundred one.
~10
# The prayer of this night
Aisha once asked him the question that all of us would want to ask. O Messenger of Allah, if I know which night it is, what should I say?
~4
He did not give her a long prayer. He said: Say, O Allah, You are the One who pardons, and You love to pardon, so pardon me. Jami at-Tirmidhi, three thousand five hundred thirteen.
~5
In Arabic, it is: Allahumma innaka afuwwun, tuhibbul afwa, fa'fu anni.
~6
To pardon means to erase. The way the wind smooths the footprints from the sand, until no one can tell that anyone ever walked there.
~6
Let us say it slowly, a few times. You can say it with me, or only in your heart.
~4
O Allah, You are the One who pardons, and You love to pardon, so pardon me.
~12
O Allah, You are the One who pardons, and You love to pardon, so pardon me.
~12
O Allah, You are the One who pardons, and You love to pardon, so pardon me.
~16
# Do not despair
Perhaps you feel that you have come too late, or that you carry too much. There is a verse for you. O My servants who have wronged your own souls, do not lose hope in the mercy of Allah. Allah forgives all sins. He is the Most Forgiving, the Most Merciful. Chapter thirty-nine, verse fifty-three.
~10
# If you cannot do much
Not everyone can stay awake all night. Some are ill. Some are caring for a child. Some must work in the morning.
~3
The Prophet, peace be upon him, said: Two phrases are light on the tongue, heavy on the scale, and beloved to the Most Merciful. Glory be to Allah, and praise. Glory be to Allah, the Most Great. Sahih al-Bukhari, six thousand four hundred six.
~5
You can say them lying down. You can say them with a sleeping child in your arms.
~12
# The master of forgiveness
And there is one more prayer, which he called the best way to ask for forgiveness. O Allah, You are my Lord. There is no god but You. You created me, and I am Your servant. I keep my promise to You as well as I can.
~3
I seek refuge in You from the evil I have done. I admit Your blessings upon me, and I admit my sins. So forgive me, for no one forgives sins except You. Sahih al-Bukhari, six thousand three hundred six.
~12
# Until the dawn
Ubayy ibn Kab, one of the companions, spoke of its sign. On the morning after that night, the sun rises bright, but without rays. Sahih Muslim, seven hundred sixty-two.
~5
By then, the night is already over. And whoever spent it asking, even with a few tired words, has lost nothing.
~8
May Allah let us meet that night, and may He pardon us in it. Peace it is, until the rising of the dawn. Good night.
~28
"""


def coz(m):
    b, et = [], 'Dua'
    for sat in m.strip().split('\n'):
        sat = sat.strip()
        if sat.startswith('#'): et = sat[1:].strip()
        elif sat.startswith('~'): b.append({'bosluk': float(sat[1:])})
        elif sat: b.append({'etiket': et, 'tts': sat})
    return b


for ad, m in V.items():
    P = {'dil': 'en', 'okuyucu': 'Saood_ash-Shuraym_128kbps', 'ses': {'en009_laylatul_qadr': 'Algieba'}.get(ad, 'Charon'), 'uslup': '', 'giris': 5, 'cikis': 14, 'bolum': coz(m)}
    json.dump(P, open(f'iso/dua/{ad}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(ad, sum(len(x['tts'].split()) for x in P['bolum'] if 'tts' in x), 'kelime', sum(x.get('bosluk', 0) for x in P['bolum']), 'sn boşluk')
