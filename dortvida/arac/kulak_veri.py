"""dv_kulak sahnesinin örgü verisi: iki cümlenin 5 bantlı ve 40 bantlı spektrogramı. python dortvida/arac/kulak_veri.py <anlatım klasörü>"""
import sys, json, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfiltfilt
K = sys.argv[1]; COL = 48
def bant(x, n):
    k = np.geomspace(110, 7000, n + 1); o = []
    for a, b in zip(k, k[1:]):
        e = np.abs(sosfiltfilt(butter(2, [a, b], 'bandpass', fs=48000, output='sos'), x)); o.append([np.sqrt((p ** 2).mean()) for p in np.array_split(e, COL)])
    o = np.array(o); o = 20 * np.log10(o / o.max() + 1e-5); return np.clip((o + (34 if n > 9 else 30)) / 30, 0, 1)
r = []
for i in (3, 7):
    x = wavfile.read(f'{K}/dv_kulak_{i}.wav')[1].astype(float); r.append({'sn': round(len(x) / 48000, 2), **{ad: [''.join('%d' % round(v * 4) for v in s) for s in bant(x, n)] for ad, n in (('az', 5), ('cok', 40))}})
json.dump({"ad": "dv_kulak", "sahne": "dv_kulak", "sure": 34, "fps": 30, "dikey": True, "buyut": "yumusak", "anlat": [.1, 3.65, 9.1, 12.1, 14.7, 18.6, 22.7, None, 30.9], "boguk_bas": [1.25, 6.6, 16.1, 25.4, 28.3], "boguk": [[1.25, 0], [6.6, 0], [16.1, 0], [25.4, 1], [28.3, 1]], "zaman": [[0, 0], [34, 34]], "veri": r}, open('iso/sahneler/dv_kulak.json', 'w'))
print([v['sn'] for v in r])
