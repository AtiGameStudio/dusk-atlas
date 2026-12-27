"""python asecko/gel/uzun_kur.py <anlatım klasörü> → as_dilkursu.json zamanları (ders kartı olan cümle 1,5 sn geç başlar)"""
import json, sys; Y='iso/sahneler/as_dilkursu.json'; C=json.load(open(Y,encoding='utf8')); D=json.load(open(sys.argv[1]+'/as_dilkursu.json')); V=json.load(open(sys.argv[2]+'/d10.json'))
once={2:1.3,10:1.3,15:1.3,20:1.3,23:1.3}; sonra={0:1.2,1:.9,3:.5,5:1.0,7:2.4,9:.9,11:.5,14:1.2,16:1.6,17:2.4,18:.8,19:2.0,20:.5,21:.8,22:1.2,24:1.4,25:1.0}
t=.35; A=[]; B=[]
for i,d in enumerate(D): A.append(round(t+once.get(i,0),2)); B.append(round(t,2)); t=A[-1]+d+sonra.get(i,.45)
C.update(sure=round(t+3.6,2),fps=30,dikey=False,buyut='yumusak',anlat=A,bas=B,sur=D,egri=V['egri'],yazi=[]); C['zaman']=[[0,0],[C['sure']]*2]; json.dump(C,open(Y,'w',encoding='utf8'),ensure_ascii=False,indent=0); print(C['sure'],A)
