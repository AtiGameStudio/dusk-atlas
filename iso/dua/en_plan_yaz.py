"""Noor at Night en004-en007 planları (tilavet YOK: Content ID). python iso/dua/en_plan_yaz.py -> iso/dua/en00N_*.json
Metin biçimi: '# etiket' satırı bölüm etiketini değiştirir, boş satırla ayrılan her paragraf bir TTS çağrısı, '~N' N sn boşluk."""
import json, os, re

V = {}
V['en004_sleep_protection'] = """
# The Night Routine
Tonight, we will follow the night routine of the Prophet, peace be upon him. Simple things he did every night before sleep. Small words of protection, that take only a few minutes. You can listen with your eyes closed, and let each one settle in your heart.
~6
Let your body grow heavy. Let your breath slow down. There is nothing more to do today.
~8
# Wudu and the right side
The Prophet, peace be upon him, said to one of his companions: When you go to your bed, perform ablution as you do for prayer. Then lie down on your right side. Sahih al-Bukhari, two hundred forty-seven, and Sahih Muslim.
~3
And then he taught him to say: O Allah, I submit myself to You. I turn my face to You. I entrust my affairs to You, and I rely on You completely, out of hope and out of awe of You. There is no refuge and no escape from You, except to You. I believe in Your Book which You revealed, and in Your Prophet whom You sent.
~3
And he said: If you die that night, you die upon the natural faith. So make these the last words you say.
~10
# The Verse of the Throne
Abu Hurayrah was once guarding the charity of Ramadan at night. A visitor came to him and said: When you go to your bed, recite the Verse of the Throne. A guardian from Allah will stay with you, and no devil will come near you until morning. The Prophet, peace be upon him, said: He told you the truth. Sahih al-Bukhari, two thousand three hundred eleven.
~3
Here is its meaning, slowly. Allah. There is no god but Him, the Ever-Living, the Sustainer of all existence. Neither drowsiness overtakes Him, nor sleep.
~2
To Him belongs whatever is in the heavens and whatever is on the earth. Who is it that can intercede with Him, except by His permission? He knows what is before them, and what is behind them.
~2
And they encompass nothing of His knowledge, except what He wills. His Throne extends over the heavens and the earth, and guarding them does not tire Him. And He is the Most High, the Most Great. Quran, chapter two, verse two hundred fifty-five.
~10
Think about that for a moment. Tonight, while you sleep, He does not sleep. Your worries can rest with Him.
~10
# The last two verses of al-Baqarah
The Prophet, peace be upon him, said: Whoever recites the last two verses of Surah al-Baqarah at night, they will be enough for him. Sahih al-Bukhari, five thousand nine, and Sahih Muslim.
~3
Their meaning ends with a prayer. Allah does not burden a soul beyond what it can bear. Our Lord, do not take us to task if we forget or make a mistake. Our Lord, do not place on us a burden like the one You placed on those before us.
~2
Our Lord, do not burden us with what we have no strength to bear. Pardon us, forgive us, and have mercy on us. You are our Protector. Quran, chapter two, verse two hundred eighty-six.
~10
# The three Quls
Aisha, may Allah be pleased with her, said: Every night, when the Prophet went to bed, he would cup his hands together, recite into them the last three chapters of the Quran, and blow gently into them. Then he would wipe his hands over as much of his body as he could, beginning with his head and face. He did this three times. Sahih al-Bukhari, five thousand seventeen.
~3
The first: Say, He is Allah, the One. Allah, the Eternal Refuge. He neither begets, nor is born. And there is none comparable to Him.
~3
The second: Say, I seek refuge with the Lord of daybreak, from the evil of what He has created, from the evil of the darkness when it settles, and from the evil of the envier when he envies.
~3
The third: Say, I seek refuge with the Lord of mankind, the King of mankind, the God of mankind, from the evil of the whisperer who withdraws, who whispers into the hearts of people.
~10
# Glory, praise and greatness
Fatimah, the daughter of the Prophet, once asked her father for a servant, because her hands were tired from work. He came to her at night and said: Shall I not tell you something better than a servant? When you go to your bed, say Subhan Allah thirty-three times, Alhamdulillah thirty-three times, and Allahu Akbar thirty-four times. Sahih al-Bukhari, three thousand seven hundred five.
~3
Subhan Allah means: Glory be to Allah. Alhamdulillah means: All praise belongs to Allah. And Allahu Akbar means: Allah is the Greatest. You can count them now on your fingers, slowly, with the rhythm of your breath.
~40
# The last words
When the Prophet, peace be upon him, lay down to sleep, he would place his right hand under his cheek and say: O Allah, protect me from Your punishment on the day You resurrect Your servants. Sunan Abu Dawud, five thousand forty-five.
~3
And he would say: In Your name, O Allah, I die and I live. And when he woke up, he would say: All praise belongs to Allah, who gave us life after He caused us to die, and to Him is the return. Sahih al-Bukhari, six thousand three hundred twenty-four.
~10
Sleep is a small rest for the soul. Every morning is a new beginning. May Allah protect you tonight, and wake you to a gentle morning. Good night.
~20
"""

V['en005_anxiety_duas'] = """
# When the heart is heavy
Some nights, the mind does not stop. Thoughts come one after another, and the heart feels heavy. The Prophet, peace be upon him, also knew sadness. He lost people he loved. He was hurt, and he was tired. And in those moments, he turned to Allah with simple words.
~4
Tonight, we will listen to seven of those prayers, each one with its source. You do not need to do anything. Just listen, and breathe out slowly.
~10
# Worry and grief
Anas ibn Malik served the Prophet for years. He said that he often heard him pray: O Allah, I seek refuge in You from worry and from grief. From weakness and from laziness. From miserliness and from cowardice. From the burden of debt, and from being overpowered by people. Sahih al-Bukhari, six thousand three hundred sixty-nine.
~4
Notice that worry looks to the future, and grief looks to the past. In one sentence, he handed both of them to Allah.
~12
# The prayer of distress
Ibn Abbas said that in times of distress, the Prophet would say: There is no god but Allah, the Mighty, the Forbearing. There is no god but Allah, Lord of the magnificent Throne. There is no god but Allah, Lord of the heavens, Lord of the earth, and Lord of the noble Throne. Sahih al-Bukhari, six thousand three hundred forty-six, and Sahih Muslim.
~12
# O Ever-Living
Anas also said: When something worried the Prophet greatly, he would say: O Ever-Living, O Sustainer of all, in Your mercy I seek relief. Jami at-Tirmidhi, three thousand five hundred twenty-four.
~4
The One who never sleeps, and never tires, is the One holding your night.
~12
# Jonah in the darkness
Jonah, peace be upon him, was in the belly of the whale, in the depth of the sea, in the darkness of the night. Three darknesses, one inside the other. From there he said: There is no god but You. Glory be to You. Truly, I was among the wrongdoers. Quran, chapter twenty-one, verse eighty-seven.
~3
And the Prophet, peace be upon him, said: No Muslim ever calls upon his Lord with this prayer, about anything, except that Allah answers him. Jami at-Tirmidhi, three thousand five hundred five.
~12
# Allah is my Lord
Asma bint Umays said: The Prophet taught me words to say when I am in distress. Allah, Allah is my Lord. I do not associate anything with Him. Sunan Abu Dawud, one thousand five hundred twenty-five.
~4
Only a few words. Easy to remember, even on the hardest night.
~12
# The spring of my heart
Abdullah ibn Masud narrated that the Prophet said: No one is struck by worry or grief and says this prayer, except that Allah removes his sorrow, and replaces it with joy. Musnad Ahmad, three thousand seven hundred twelve.
~3
O Allah, I am Your servant, the son of Your servant, the son of Your maidservant. My forelock is in Your hand. Your command over me is done, and Your decree for me is just.
~2
I ask You by every name that is Yours, by which You named Yourself, or revealed in Your Book, or taught to anyone of Your creation, or kept with Yourself in the knowledge of the unseen.
~2
Make the Quran the spring of my heart, the light of my chest, the remover of my sadness, and the reliever of my worry.
~14
# Allah is enough for us
When Abraham, peace be upon him, was thrown into the fire, his last words were: Allah is sufficient for us, and He is the best Disposer of affairs. And the companions said the same words when they were told that a great army had gathered against them. Sahih al-Bukhari, four thousand five hundred sixty-three, and Quran, chapter three, verse one hundred seventy-three.
~4
Hasbunallahu wa nimal wakil. Allah is enough for me. Say it once more in your heart, and let your shoulders drop.
~14
# Two promises
Before we end, two short promises from the Quran. The first: Verily, in the remembrance of Allah, hearts find rest. Chapter thirteen, verse twenty-eight.
~4
And the second, repeated twice so that we never forget it: So surely, with hardship comes ease. Surely, with hardship comes ease. Chapter ninety-four, verses five and six.
~10
Whatever is heavy tonight, you do not have to carry it until morning. Put it down, and rest. Good night.
~20
"""

V['en006_kids_ant_hoopoe'] = """
# The kingdom of Sulayman
Are you lying in your bed? Is your blanket warm? Good. Tonight's story is about a wise king, a very small ant, and a bird with a crown of feathers. It is a story from the Quran.
~4
A long time ago, there was a prophet named Sulayman, peace be upon him. Allah gave him a great kingdom, and a wonderful gift. He could understand the language of birds, and the words of the smallest animals.
~4
One day, Sulayman set out with his great army. There were people, there were birds flying in rows, and they all marched together, in order, across the land.
~8
# The little ant
They came to a valley full of ants. Tiny ants, carrying seeds, walking in long lines. One little ant saw the army coming, and she called out to all the others.
~3
O ants! Go into your homes, so that Sulayman and his army do not step on you without noticing. Quran, chapter twenty-seven, verse eighteen.
~4
Sulayman heard her small voice, and he smiled. He was not angry that an ant had spoken about him. He was happy. Because the little ant cared for her friends, and she even thought kindly of the army. She said: without noticing. She knew they would never hurt anyone on purpose.
~4
And Sulayman made a prayer. My Lord, help me to be thankful for the blessings You gave me and my parents, and to do good things that please You. Quran, chapter twenty-seven, verse nineteen.
~10
Think about it. A great king, and he said thank you to Allah because of a tiny ant. Being thankful makes the heart big.
~10
# The missing bird
Another day, Sulayman looked at his birds and asked: Where is the hoopoe? I do not see him. The hoopoe was a beautiful bird with a crown of feathers on his head. But he was not there.
~4
After a while, the hoopoe came back, flapping his wings. He said: I have seen something you do not know! I come from a faraway land called Saba, with true news. There is a queen there, with a great throne. But her people bow down to the sun, instead of Allah.
~4
Sulayman listened carefully. He did not believe him at once, and he did not shout at him either. He said: We will see if you are telling the truth. And he sent a kind letter to the queen, inviting her to believe in Allah. Quran, chapter twenty-seven, verses twenty to twenty-eight.
~4
And in the end, the queen came, she saw the truth, and she said: I submit, with Sulayman, to Allah, the Lord of all the worlds. Quran, chapter twenty-seven, verse forty-four.
~10
# What we learned
So what did we learn tonight? From the little ant: take care of your friends. From the hoopoe: tell the truth, even when it is a big story. And from Sulayman: listen before you judge, and always say thank you to Allah.
~10
# Bedtime duas
Now, let us get ready to sleep, like the Prophet, peace be upon him, taught us. Lie on your right side. Put your hand softly under your cheek.
~3
And say with me, slowly: In Your name, O Allah, I die and I live. Sahih al-Bukhari, six thousand three hundred twenty-four.
~4
Now we say Subhan Allah, Alhamdulillah, and Allahu Akbar, like the Prophet taught his daughter Fatimah. Glory be to Allah. All praise is for Allah. Allah is the Greatest. You can count them on your fingers, until your eyes feel sleepy.
~25
The ants are sleeping in their little homes. The hoopoe is sleeping in his tree. And now, it is your turn. Good night, little one. May Allah keep you safe until the morning.
~20
"""

V['en007_sleepers_cave'] = """
# A story for the night
Tonight's story is one of the most beautiful stories in the Quran. A story about sleep. About a few young people, a cave, a dog, and a sleep that lasted for more than three hundred years. It is told in the chapter called al-Kahf, the Cave. Settle into your bed, and let the story carry you.
~8
# The young believers
Long ago, in a city ruled by a harsh king, there lived a group of young men. The people around them worshipped idols, but these young men believed in one God. The Quran says: They were young men who believed in their Lord, and We increased them in guidance. And We made their hearts firm. Chapter eighteen, verses thirteen and fourteen.
~4
They knew that if they stayed, they would be forced to give up their faith. So they decided to leave everything behind. Their homes, their families, their city. They walked out into the hills, in the quiet of the night.
~8
# The cave
They found a cave in the mountains. They went inside, and they made a prayer. Our Lord, grant us mercy from Yourself, and prepare for us right guidance in our affair. Chapter eighteen, verse ten.
~4
It is a short prayer. They did not ask for a palace, or for victory. They asked only for mercy, and for the right way.
~6
A dog had followed them, and he lay at the entrance of the cave, with his front legs stretched out on the ground. And then, Allah let sleep fall over them.
~10
# The long sleep
The Quran describes their sleep with great tenderness. You would see the sun when it rose, turning away from their cave to the right. And when it set, passing them by on the left, while they lay in its open space. Chapter eighteen, verse seventeen.
~4
You would think they were awake, yet they were asleep. And We turned them over, to the right and to the left. Chapter eighteen, verse eighteen.
~4
Outside, the years passed. Kings came and went. The city changed. Children grew old. And inside the cave, everything was still. Only the slow breathing of the sleepers, and the light of the sun moving softly across the stone.
~12
# Waking up
Then, one day, Allah woke them. They sat up and looked at each other. One of them asked: How long have we stayed here? They said: A day, or part of a day. Chapter eighteen, verse nineteen.
~4
They were hungry. So they sent one of them to the city with a silver coin, to buy some food. They told him: Be gentle, and be careful, so that no one notices you.
~4
But when he walked into the city, nothing looked the same. The streets were different. The faces were different. And when he held out his coin, the people looked at it in surprise. It was a coin from a time long gone, from the days of a king who had died centuries ago.
~4
The city had changed. Its people now believed in one God. And the story of the young men who had disappeared long ago, had become a story that people told. Now they saw it with their own eyes.
~10
# How many years
People argued about them. How many were they? Three, and the dog the fourth? Five, and the dog the sixth? Seven, and the dog the eighth? The Quran says: Say, my Lord knows best their number. Chapter eighteen, verse twenty-two.
~4
And it says: They remained in their cave for three hundred years, and added nine. Chapter eighteen, verse twenty-five.
~10
# If Allah wills
In the middle of this story, the Quran gives a small lesson. And never say of anything: I will surely do that tomorrow, without adding: if Allah wills. And remember your Lord when you forget. Chapter eighteen, verses twenty-three and twenty-four.
~6
Tomorrow belongs to Allah. Our plans are only plans. And maybe that is a comfort, tonight. You do not have to hold tomorrow in your hands. It is already in better hands.
~12
# Sleep as a sign
The story of the cave is a story of sleep. And in the Quran, sleep itself is called a sign. And among His signs is your sleep, by night and by day. Chapter thirty, verse twenty-three.
~4
Every night, Allah takes our souls in sleep, and every morning He returns them. For those young men, the night lasted three hundred and nine years. For us, it lasts only a few hours. But it is the same mercy.
~10
The Prophet, peace be upon him, also said: Whoever memorizes the first ten verses of the chapter of the Cave, will be protected from the false messiah. Sahih Muslim, eight hundred nine.
~8
So, like those young men, let us make their prayer before we sleep. Our Lord, grant us mercy from Yourself, and prepare for us right guidance in our affair.
~10
Rest now. Let the night pass gently over you, the way the sun passed gently over the cave. Good night.
~25
"""


def coz(m):
    b, et = [], 'Dua'
    for blok in re.split(r'\n\s*\n|\n(?=#|~)', m.strip()):
        blok = blok.strip()
        if not blok: continue
        for sat in blok.split('\n'):
            sat = sat.strip()
            if sat.startswith('#'): et = sat[1:].strip()
            elif sat.startswith('~'): b.append({'bosluk': float(sat[1:])})
            elif sat: b.append({'etiket': et, 'tts': sat})
    return b


for ad, m in V.items():
    P = {'dil': 'en', 'okuyucu': 'Saood_ash-Shuraym_128kbps', 'ses': 'Sulafat' if 'kids' in ad else 'Charon', 'uslup': '', 'giris': 5, 'cikis': 14, 'bolum': coz(m)}
    kel = sum(len(x['tts'].split()) for x in P['bolum'] if 'tts' in x)
    json.dump(P, open(f'iso/dua/{ad}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(ad, len(P['bolum']), 'bolum', kel, 'kelime', round(sum(x.get('bosluk', 0) for x in P['bolum']) / 60, 1), 'dk boşluk')
