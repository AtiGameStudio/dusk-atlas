"""Uzun videonun deneyleri: eğitilmiş zincir hızlı davula ve omuz atmaya ne kadar dayanıyor? python halay_deney.py <zincir.pt> [deneme=160]"""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import halay_kos as K, halay_egit as E
sys.stdout.reconfigure(encoding='utf-8'); K.tekme(1); b = K.beyin(sys.argv[1]); B = int(sys.argv[2]) if len(sys.argv) > 2 else 160; O = {}; KIM = ['halaybaşı', 'abla', 'dayı', 'damat', 'yeğen']
def ol(ad, **o):
    _, _, d, kim = K.kos(b, 5, 12, B=B, seed=7, gurultu=.3, **o); O[ad] = dict(ayakta=round(float(np.isnan(d).mean()), 3), sure=round(float(np.nanmedian(np.where(np.isnan(d), 12, d))), 2), ilk={KIM[i]: int((kim == i).sum()) for i in range(5) if (kim == i).any()}); print(ad, O[ad], flush=True)
ol('normal')
for x in (.8, 1.1, 1.2, 1.3, 1.4, 1.5): ol(f'tempo {x}', tempo=x)
for i in (0, 2, 4):
    for v in (1., 1.5, 2., 2.5): ol(f'omuz {KIM[i]} {v} m/sn', itme=[(4., i, (v, 0, 0))])
json.dump(O, open(sys.argv[1].replace('.pt', '_deney.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
