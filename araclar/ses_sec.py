"""Aday kayıtları Earshot'ın dinleme modeline dinletir, tarife en çok uyan kesiti seçer.
<earshot python> araclar/ses_sec.py <tarif.json {"ad": ["description", saniye]}> <aday klasörü> <secim.json>"""
import sys, os, json, glob
from earshot import search
tarif, kl, cik = json.load(open(sys.argv[1], encoding="utf-8")), sys.argv[2], sys.argv[3]
sec = json.load(open(cik, encoding="utf-8")) if os.path.exists(cik) else {}
for ad, (q, sn) in tarif.items():
    L = []
    for f in sorted(glob.glob(f"{kl}/{ad}__*.wav")):
        try:
            r = search.find(f, q, win=sn if sn > 6 else None, top=1); r = next(v for k, v in r.items() if isinstance(v, list) and v and isinstance(v[0], dict) and "start" in v[0])
            if r: L.append((r[0]["z"], os.path.basename(f), r[0]["start"], r[0]["end"]))
        except Exception as e: print("  atlandı", os.path.basename(f), str(e)[:90])
    L.sort(reverse=True)
    if L: sec[ad] = {"z": L[0][0], "dosya": L[0][1], "bas": L[0][2], "son": L[0][3], "yedek": L[1:3]}
    print(ad, [(x[0], x[1], round(x[2], 1), round(x[3], 1)) for x in L[:3]], flush=True)
json.dump(sec, open(cik, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
