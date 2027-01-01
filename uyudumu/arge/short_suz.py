import json,os,re,sys,statistics as S
sys.stdout.reconfigure(encoding='utf-8');R=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'short_olc.json'),encoding='utf-8'))
E=re.compile(r'bebe|hamile|gebe|doğum|anne|emzir|süt|çocu|lohusa|baby|newborn|pregnan|birth|toddler|infant|mom|womb|fetus|breast|parent',re.I);X=re.compile(r'şarkı|song|oyunca|toy|masal|kaan|ninni|cartoon|çizgi|doll|#funny|nursery|rhyme|prank|reborn|minecraft|roblox|sprunki|gacha',re.I)
H={}
for q,v in R.items():
    for x in v:
        if E.search(x['b']) and not X.search(x['b']): H[x['id']]={**x,'q':q}
for q in R:
    v=[x for x in R[q] if x['id'] in H]
    if v and len(sys.argv)<2: print(f"{S.median([x['iz'] for x in v]):>10,.0f} {len(v):>3} {q}")
print()
for x in sorted(H.values(),key=lambda x:-x['iz'])[:110]: print(f"{x['iz']:>12,} {x['k'] or '?'} | {x['b'][:100]} | {x['id']}")
