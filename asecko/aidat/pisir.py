"""python asecko/aidat/pisir.py → as_aidat.json (0 numaralı apartmanın gerçek ödeme kaydı + sohbet)"""
import json, os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import sim
H, A = sim.kos(); od = [''.join('1' if x else '0' for x in H[t, 0]) for t in range(180)]; cal = [int(A[t, 0]) for t in range(180)]
# (süre, kim, metin, ek)  kim: 0 yönetici, 1–10 kat, 'd' deney notu; ek.ay = gösterilecek ay, ek.git = hızlı sar
M = [(2.7, 'd', '10 yapay zekayı aynı apartmana koydum ve aidat istedim.', dict(ay=1)),
 (3.0, 0, 'Aidat 1.000 TL. En az 7 daire öderse asansör çalışır.', {}),
 (2.5, 'd', 'Herkes kendi cebini düşünüyor, deneye deneye öğreniyor.', {}),
 (1.7, 10, 'Herkes ödemiş, elinize sağlık 🙏', {}),
 (2.0, 'd', '8. ay: 8 kişi ödedi', dict(ay=8, git=2)),
 (1.7, 0, '1. ve 2. kat, aidat?', {}),
 (1.8, 1, 'Ben asansöre binmiyorum ki 🤷', {}),
 (2.0, 2, 'Zaten çalışıyor hocam, bozulmuyor', {}),
 (1.9, 3, 'Aa, ödemeyince bir şey olmuyor muymuş 👀', dict(ay=14, git=9)),
 (2.6, 'd', '19. ay: 6 kişi ödedi. ASANSÖR DURDU ❌', dict(ay=19, git=15, dur=1)),
 (1.9, 10, '', dict(ses='2:47')),
 (2.6, 'd', '20. ay: korkudan 10 kişi birden ödedi 😅', dict(ay=20)),
 (1.6, 1, 'Çalışıyor mu? Tamamdır o zaman 👋', dict(ay=22, git=21)),
 (2.3, 'd', '39. ay: yine 6 kişi. YİNE DURDU ❌', dict(ay=39, git=23, dur=1)),
 (2.6, 0, 'Yeter! Borçluların listesini asansöre astım.', dict(ay=61, liste=1)),
 (2.0, 3, 'Adım neden kırmızıyla yazılmış 😡', {}),
 (3.3, 'd', '400 apartmanda denedim. Asansörün çalıştığı aylar: %63 → %83 ✅', dict(ay=66, git=62)),
 (2.3, 0, 'O zaman kartlı sistem! Ödemeyen binemez.', dict(ay=121, kart=1)),
 (1.4, 1, 'Olur 👍', {}),
 (1.5, 2, 'Merdiven spor zaten 💪', {}),
 (3.3, 'd', 'Kartlı sistemde çalıştığı aylar: %83 → %60 📉', dict(ay=130, git=122)),
 (2.7, 0, 'Yani en iyi çözüm milleti rezil etmek miydi?', {}),
 (1.7, 10, 'Listeyi geri asın 🙏', {}),
 (4.2, 0, 'Sizin apartmanda aidat nasıl olmalı?', dict(anket=['Herkes eşit ödesin', 'Üst kat daha çok ödesin']))]
t = .06; L = []; ay = [[0, 1]]
for i, (s, k, m, e) in enumerate(M):
    if 'ay' in e:
        if 'git' in e: n = e['ay']-e['git']+1; ay += [[round(t-.55+.6*j/n, 2), e['git']+j] for j in range(n)]
        else: ay.append([round(t, 2), e['ay']])
    L.append(dict(t=round(t, 2), k=k, m=m, **{a: b for a, b in e.items() if a in ('ses', 'dur', 'liste', 'kart', 'anket')})); t += s
sure = round(t, 2); J = dict(ad='as_aidat', sahne='as_aidat', sure=sure, fps=30, dikey=True, buyut='yumusak', zaman=[[0, 0], [sure, sure]], od=od, cal=cal, ay=ay, msj=L); json.dump(J, open('iso/sahneler/as_aidat.json', 'w', encoding='utf8'), ensure_ascii=False); print(sure, len(L))
for n in (1, 8, 14, 19, 20, 22, 39, 61, 66, 121, 130): print(n, od[n-1].count('1'), 'çalışıyor' if cal[n-1] else 'durdu', 'ödemeyen', [k+1 for k in range(10) if od[n-1][k] == '0'])
