"""Konu başına YouTube SHORTS araması (yalnız Short süzgeci): ilk 25 sonucun izlenmesi. Çıktı short_olc.json
python uyudumu/arge/short_olc.py "soru1|soru2|..." """
import yt_dlp, json, os, sys, statistics as S, urllib.parse as P, concurrent.futures as C
sys.stdout.reconfigure(encoding='utf-8'); D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'short_olc.json'); R = json.load(open(D, encoding='utf-8')) if os.path.exists(D) else {}
def g(q):
    try: r = yt_dlp.YoutubeDL(dict(quiet=True, extract_flat=True, no_warnings=True, ignoreerrors=True, playlistend=25, extractor_args={'youtube': {'lang': ['tr']}})).extract_info('https://www.youtube.com/results?search_query=' + P.quote(q) + '&sp=EgIQCQ%3D%3D', download=False)
    except Exception as e: return q, []
    return q, [dict(id=e.get('id'), b=e.get('title') or '', iz=e.get('view_count') or 0, k=e.get('channel')) for e in (r or {}).get('entries', []) if e]
with C.ThreadPoolExecutor(4) as h: Y = dict(h.map(g, sys.argv[1].split('|')))
R.update({k: v for k, v in Y.items() if v}); json.dump(R, open(D, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
for q, v in sorted(Y.items(), key=lambda a: -(S.median([x['iz'] for x in a[1]]) if a[1] else 0)):
    print(f"{S.median([x['iz'] for x in v]) if v else 0:>10,.0f} {len(v):>3}  {q}"); [print('            ', f"{x['iz']:,}", x['b'][:95]) for x in sorted(v, key=lambda x: -x['iz'])[:3]]
