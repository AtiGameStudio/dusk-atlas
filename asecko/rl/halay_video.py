"""Halay videosu: çekim listesini koşturur, çizim verisi + zamanlama + ses olaylarını yazar.
python asecko/rl/halay_video.py <senaryo.py> <tek.pt> <zincir.pt> <anlatım klasörü | -> [ad=ara_beyin.pt ...]
Senaryo dosyası: AD, DIKEY, SATIR (anlatım satırları), KUR(ctx) -> çekim listesi. Süreler anlatım klasöründen."""
import sys, os, json, runpy, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import halay_kos as K, halay_egit as E, halay_model as H
KOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..'); sys.stdout.reconfigure(encoding='utf-8')
class Ctx:
    def __init__(s, tek, zin, ek=()): s.y = {'tek': tek, 'zincir': zin, **dict(e.split('=', 1) for e in ek)}; s.iz = {}; s.olay = {}; s.bilgi = {}; s._b = {}
    def beyin(s, k, g='son'):
        if (k, g) not in s._b: s._b[k, g] = K.beyin(s.y[k], g)
        return s._b[k, g]
    def kos(s, ad, k, g, sn, n=None, B=8, sec='orta', gurultu=0., **o):
        """B deneme koşar; sec: 'orta' ortanca süreli deneme, 'uzun', ya da sıra no. Bilgi: ortalama ayakta süre"""
        n = n or (5 if k == 'zincir' else 1); K.tekme(k not in ('tek', 'dur')); w, S, d, kim = K.kos(s.beyin(k, g), n, sn, B=B, gurultu=gurultu, **o); dd = np.where(np.isnan(d), sn+1, d); i = sec if isinstance(sec, int) else int(np.argmin(np.abs(dd-sec))) if isinstance(sec, float) else int(np.argsort(dd)[len(dd)//2]) if sec == 'orta' else int(np.argmax(dd))
        s.iz[ad] = K.iz(w, S[i]); q = S[i]; dus = None if np.isnan(d[i]) else float(d[i]); s.bilgi[ad] = dict(dus=dus, ort=float(np.minimum(dd, sn).mean()), tam=float(np.isnan(d).mean()), kim=int(kim[i]))
        O = [(t, 'a', 1 if h > .5 else .7, .5-.25*p if n > 1 else 0) for t, p, _, h in K.ayaklar(w, q)]
        z = q[:, 1:1+w.nq].reshape(len(q), n, 27)[..., 2]
        for p in range(n):
            y = np.where(z[:, p] < .42)[0]
            if len(y): O.append((float(y[0]*E.DT), 'd', 1., .5-.25*p if n > 1 else 0))
        s.olay[ad] = sorted(O); print(ad, s.bilgi[ad]); return s.bilgi[ad]
def _cok(s, ad, k, g, sn, B=24, **o):
    """aynı anda çalışan B bağımsız damat (izgara çekimi)"""
    K.tekme(k not in ('tek', 'dur')); w, S, d, _ = K.kos(s.beyin(k, g), 1, sn, B=B, gurultu=1, **o); s.iz[ad] = K.iz(w, S); s.olay[ad] = []; s.bilgi[ad] = dict(dus=None)
Ctx.cok = _cok
def main(sen, tek, zin, an, *ek):
    M = runpy.run_path(sen); c = Ctx(tek, zin, ek); ad = M['AD']; A = json.load(open(f'{an}/{ad}.json')) if an != '-' else [max(1.2, len(x)/15) for x in M['SATIR']]
    V = M['KUR'](c, A); sure = round(V['sure'], 2); so = [list(x) for x in V.get('ses', [])]
    for q in V['cekim']:
        a, b = q['v']; s0, hz = q.get('s0', 0), q.get('hiz', 1)
        if q.get('dilsiz'): continue
        for t, k, g, p in c.olay.get(q['iz'], []):
            v = a+(t-s0)/hz
            if a <= v < b-.03: so.append([round(v, 3), k, g*q.get('ses_kz', 1), p])
    J = dict(**V.get('cfg', {}), ad=ad, sahne='as_dugun', sure=sure, fps=30, dikey=M['DIKEY'], buyut='yumusak', zaman=[[0, 0], [sure, sure]], iz=f'{ad}_veri.json', anlatim=dict(ses=M.get('SES', 'Sadaltager'), satir=M['SATIR']), anlat=V['anlat'], sur=A, cekim=V['cekim'], yazi=V['yazi'], muzik=V['muzik'], ses_olay=sorted(so))
    json.dump(J, open(f'{KOK}/iso/sahneler/{ad}.json', 'w', encoding='utf-8'), ensure_ascii=False); json.dump(dict(iz=c.iz, egri=V.get('egri', {})), open(f'{KOK}/iso/sahneler/{ad}_veri.json', 'w'))
    json.dump(c.bilgi, open(f'{os.path.dirname(tek)}/{ad}_bilgi.json', 'w'), indent=1); print('süre', sure, 'olay', len(so))
if __name__ == '__main__': main(*sys.argv[1:])
