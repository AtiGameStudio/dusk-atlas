"""Anlatıcısız Short: uyudumu/is/<ad>.json ("sessiz": true, her paragrafta "sn" süre, "soz" ekrandaki yazı) → müzik + efekt → cikti/<ad>.wav, iso/sahneler/uy_<ad>.json
python uyudumu/sessiz.py <ad>...    Müzik kodla üretilir (telif yok). J["muzik"]: {vurus, akor, tur: "piyano"|"kalimba"|"pad"}; görüntüde "efekt": pop | kalp | silinme | tik | parla"""
import sys, os, json, numpy as np, scipy.signal as sg
from scipy.io import wavfile
K = os.path.dirname(os.path.abspath(__file__)); I = K + '/../iso'; C = K + '/cikti'; SR = 48000; sys.stdout.reconfigure(encoding='utf-8')
def yap(ad):
    J = json.load(open(f'{K}/is/{ad}.json', encoding='utf-8')); assert J.get('sessiz'); t = 0; olay = []
    for n, p in enumerate(J['paragraf']):
        G = p['goruntu']; pay = [g.get('pay', 1) for g in G]
        for g, q in zip(G, pay): d = p['sn'] * q / sum(pay); olay.append({**g, 't0': round(t, 2), 't1': round(t + d, 2), 'p': n, 'altsiz': True}); t += d
    S = round(t, 2); N = int(S * SR); rg = np.random.default_rng(J.get('tohum', 1)); m = J['muzik']; x = np.zeros(N + SR * 6); vu = 60 / m['vurus']; f0 = lambda k: 440 * 2 ** ((k - 69) / 12)
    def nota(k, tur, d=3.): 
        z = np.arange(int(d * SR)) / SR; f = f0(k)
        if tur == 'kalimba': y = np.sin(2 * np.pi * f * z) * np.exp(-z * 3.2) + .25 * np.sin(2 * np.pi * f * 5.4 * z) * np.exp(-z * 16) + .2 * np.sin(2 * np.pi * f * 2 * z) * np.exp(-z * 6)
        else: y = sum(np.sin(2 * np.pi * f * h * z * (1 + .0002 * h * h)) * a * np.exp(-z * (1.1 + h * .9)) for h, a in ((1, 1), (2, .32), (3, .1), (4, .04)))
        return y * np.minimum(1, z / .008) * np.minimum(1, (d - z) / .3)
    def koy(s, y, g): s = int(max(0, s) * SR); q = min(len(y), len(x) - s); x[s:s + q] += y[:q] * g
    b = 0; z0 = 0.
    while z0 < S:
        ak = m['akor'][b % len(m['akor'])]; z = np.arange(int(4 * vu * SR * 1.25)) / SR; zr = np.minimum(1, z / .5) * np.minimum(1, (z[-1] - z) / .8)
        koy(z0, sum(np.sin(2 * np.pi * f0(k) * z + i) + .5 * np.sin(2 * np.pi * f0(k) * 1.003 * z) for i, k in enumerate(ak[:4])) * zr, .018)
        for i, (v, no) in enumerate([(0, ak[0]), (.5, ak[2]), (1, ak[3]), (1.5, ak[4]), (2, ak[1] + 12), (2.5, ak[3]), (3, ak[4]), (3.5, ak[2] + 12)]):
            if i % 2 and rg.random() < .35: continue
            koy(z0 + v * vu + max(0, rg.normal(0, .006)), nota(no, m.get('tur', 'piyano')), .085 if i == 0 else .06)
        for v in (0, 2): koy(z0 + v * vu, np.sin(2 * np.pi * np.cumsum(46 + 50 * np.exp(-np.arange(9600) / 900)) / SR) * np.exp(-np.arange(9600) / 2600), .10 * m.get('davul', 1))
        for v in (.5, 1.5, 2.5, 3.5): koy(z0 + v * vu, sg.sosfilt(sg.butter(2, 6500, 'high', fs=SR, output='sos'), rg.normal(size=2400)) * np.exp(-np.arange(2400) / 420), .010 * m.get('davul', 1))
        z0 += 4 * vu; b += 1
    for c in olay:
        e = c.get('efekt', 'pop' if c.get('dev') and c['t0'] > .1 else '')
        pop = lambda s, f=620, g=.10: koy(s, np.sin(2 * np.pi * np.cumsum(f * (1 + .9 * np.exp(-np.arange(5200) / 500))) / SR) * np.exp(-np.arange(5200) / 1000), g)
        if e == 'pop': pop(c['t0'] + .05)
        if e == 'soru': [pop(c['t0'] + c.get('bas2', .2) + i * c.get('ar', .45), 520 * 2 ** (i / 12), .12) for i in range(len(c['sorular']))]
        if e == 'kalp': [koy(s + d, np.sin(2 * np.pi * 56 * np.arange(7000) / SR) * np.exp(-np.arange(7000) / 1700), g) for s in np.arange(c['t0'], c['t1'] - .3, .72) for d, g in ((0, .34), (.17, .2))]
        if e == 'silinme': [koy(c['t0'] + (c['t1'] - c['t0']) * (.2 + i * .06), sg.sosfilt(sg.butter(2, [700, 5200], 'band', fs=SR, output='sos'), rg.normal(size=16000)) * np.hanning(16000), .035) for i in range(10 - c.get('kalan', 10)) if i >= 10 - c.get('once', 10)]
        if e == 'ezgi':  # ağlama ezgisi: yumuşak mırıltı, yükselen ya da alçalan
            for b_ in c['B']:
                if b_.get('soru') or b_.get('sonuk'): continue
                L = c['t1'] - c['t0']; n_ = int(L * .42 * SR); q_ = np.linspace(0, 1, n_) ** 1.3; f_ = (330 + 190 * q_) if b_['yon'] > 0 else (520 - 190 * q_); h_ = 2 * np.pi * np.cumsum(f_ * (1 + .012 * np.sin(np.arange(n_) / SR * 36))) / SR; koy(c['t0'] + L * b_.get('z0', .12), (np.sin(h_) + .35 * np.sin(2 * h_) + .12 * np.sin(3 * h_)) * np.minimum(1, np.minimum(np.arange(n_), np.arange(n_)[::-1]) / 2400), .15)
        if e == 'parla': [koy(c['t0'] + .1 + i * .07, nota(k, 'kalimba', 2.4), .07) for i, k in enumerate((76, 79, 83, 88))]
        if e == 'tik': [koy(c['t0'] + (c['t1'] - c['t0']) * (.05 + .8 * (i / 24) ** .45), sg.sosfilt(sg.butter(2, [1200, 3600], 'band', fs=SR, output='sos'), rg.normal(size=1200)) * np.exp(-np.arange(1200) / 160), .10) for i in range(25)]
    x = x[:N]; x[-int(.35 * SR):] *= np.linspace(1, 0, int(.35 * SR)); x = np.tanh(x * 1.3); x *= 10 ** (-17 / 20) / np.sqrt(np.mean(x ** 2)); x = np.tanh(x * .9); x *= min(1, .93 / np.abs(x).max()); wavfile.write(f'{C}/{ad}.wav', SR, (np.stack([x, x], 1) * 32000).astype('int16'))
    json.dump({'ad': 'uy_' + ad, 'sahne': 'uy', 'sure': S, 'fps': 30, 'dikey': True, 'buyut': 'yumusak', 'tema': {}, 'olay': olay, 'alt': []}, open(f'{I}/sahneler/uy_{ad}.json', 'w', encoding='utf-8'), ensure_ascii=False); print(ad, S, 'sn', len(olay), 'görüntü')
if __name__ == '__main__': [yap(a) for a in sys.argv[1:]]
