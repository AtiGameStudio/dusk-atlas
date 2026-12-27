# UZUN 1: "deney defteri". Bütün sayılar ölçüm: egri.json (160 deneme), ayak yüksekliği, zincir2_deney.json, dur.pt
# Koş: halay_video.py bu.py tek.pt zincir2.pt <anlatım> t2=tek2.pt t3=tek3.pt dur=dur.pt
AD = 'as_halay_uzun'; DIKEY = False; SES = 'Charon'
import sys, os; sys.path.insert(0, 'asecko/rl/senaryo')
from _uzun_metin import BOLUM   # [(metin, ek_sn, çekimler, notlar, ses)]
SATIR = [b[0] for b in BOLUM]
def KUR(c, A):
    from _uzun_metin import KOS
    KOS(c); T = []; t = .4; C = []; N = []; O = []; M = []; so = []; bol = None
    for i, ((m, ek, cek, notl, *_), a) in enumerate(zip(BOLUM, A)):
        T.append(round(t, 2)); son = t+a+ek; top = sum(o for o, _ in cek); v = t if i else 0.
        for o, q in cek:
            q = dict(q); e = v+(son-v if q is cek[-1][1] else (son-(t if i else 0))*o/top); q['v'] = [round(v, 2), round(e, 2)]; C.append(q); v = e
        C[-1]['v'][1] = round(son, 2)
        for n in notl:
            if n[0] == 'ok': O.append([round(t+n[1], 2), round(son, 2), *n[2:]])
            else: N.append([round(t+n[0], 2), round(son, 2), *n[1:]])
        t = son
    FIN = 15.; f = t; K = [(3.6, [[7.4, -1.0, 2.0, 0, 0, 1.05, 36], [6.2, -1.6, 1.6, 0, 0, 1.0, 36]]), (3.4, [[3.4, -3.8, 1.25, 0, -.4, .95, 40], [3.8, -3.2, 1.2, 0, -.3, .95, 40]]), (2.8, [[3.0, .2, .45, 0, .1, .6, 40], [3.0, -.5, .45, 0, .0, .6, 40]]), (99, [[5.4, 2.6, 1.6, 0, .2, .95, 38], [9.0, -.4, 2.8, 0, 0, 1.2, 38]])]; v = f-.0; s = 0.
    for d, k in K:
        e = min(f+FIN, v+d); C.append(dict(v=[round(v, 2), round(e, 2)], iz='final', s0=round(s, 2), gece=1, kam=k)); s += e-v; v = e
        if v >= f+FIN: break
    sure = f+FIN; son_ = None
    for q in C:
        if q.get('bolum') and q['bolum'] != bol: q['bolumilk'] = 1; so.append([q['v'][0]+.05, 'sayfa', 1, 0])
        bol = q.get('bolum', bol); hz = q.get('hiz', 1); s0 = q.get('s0', 0)
        if q.get('gece'): continue
        dus = c.bilgi[q['iz']]['dus']
        if q.get('sayac') is not None:
            q['sayac'] = dict(son=dus) if dus else {}
            if dus and dus > s0+(q['v'][1]-q['v'][0])*hz-.9: s0 = q['s0'] = max(0, round(dus-(q['v'][1]-q['v'][0])*hz+1., 2))   # düşüş ekranda görünsün
        if q.get('nesil') and q['nesil'] != son_: so.append([q['v'][0]+.1, 'kalem', 1, 0])
        elif q.get('nesil'): q['ilk'] = 0
        son_ = q.get('nesil')
        if not q.get('davul') or hz < .5: continue
        e = q['v'][1] if dus is None else min(q['v'][1], q['v'][0]+max(0, dus-s0)/hz); tm = q.get('tempo', 1); M.append([q['v'][0], round(e, 2), s0*tm, 'davul', hz*tm])
    M.append([f, sure, 0, 'tam', 1]); so.append([sure-3.4, 'alkis', 1, 0]); so += [[n[0], 'kalem', .7, 0] for n in N]
    return dict(sure=sure, anlat=T, cekim=C, yazi=[], muzik=M, ses=so, cfg=dict(defter=1, notlar=N, oklar=O, kalabalik=24))
