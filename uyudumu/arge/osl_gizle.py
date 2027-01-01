"""One Screw Left'ten kalan açık videoları gizler (silmez). Geri açmak için aynı listeyle 'ac'. python uyudumu/arge/osl_gizle.py gizle|ac"""
import json,os,sys,urllib.request,urllib.parse
sys.stdout.reconfigure(encoding='utf-8');sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../../nurgecesi')
import ig
L='ksgf55N-b1I K_KCPfUtK-g 9lRYWqzQYig oQDPzB0Br60 hLU1SrwZHo8 6s_8KQt0ni0 DU5RyxG5k9k 25feNKXiM58 B9Eofgyrw5U uTgJJdpOJkk Thud_mNLuWI cAdH0GX19WE fNJse6eke-U a71jjGGxslw Uuns_D30Csg'.split()
o=ig.al('yt:oauth:dv');T=json.load(urllib.request.urlopen('https://oauth2.googleapis.com/token',urllib.parse.urlencode({**{k:o[k] for k in('client_id','client_secret','refresh_token')},'grant_type':'refresh_token'}).encode(),timeout=60))['access_token']
d='private' if sys.argv[1]=='gizle' else 'public'
for v in L:
    r=urllib.request.Request('https://www.googleapis.com/youtube/v3/videos?part=status',json.dumps({'id':v,'status':{'privacyStatus':d,'selfDeclaredMadeForKids':False}}).encode(),{'Authorization':'Bearer '+T,'Content-Type':'application/json'},method='PUT')
    print(v,json.load(urllib.request.urlopen(r,timeout=60))['status']['privacyStatus'])
