"""Kapı tablolarını tek görüntüde topla: python yapistir.py cikti.jpg ad ad ad"""
import sys; from PIL import Image
I=[Image.open(f'uyudumu/cikti/kapi_{a}_0.jpg') for a in sys.argv[2:]]; W=max(i.width for i in I); I=[i.crop((0,0,i.width,i.height)) for i in I]; T=Image.new('RGB',(W,sum(i.height for i in I))); y=0
for i in I: T.paste(i,(0,y)); y+=i.height
T=T.crop(T.getbbox()); T.thumbnail((1900,2600)); T.save(sys.argv[1],quality=88); print(T.size)
