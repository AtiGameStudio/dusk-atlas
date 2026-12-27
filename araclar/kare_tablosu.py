from PIL import Image;import glob,sys,re
o=sys.argv[1];f=sorted(glob.glob(o+'/*.png'),key=lambda p:float(re.findall(r'_([\d.]+)\.png',p)[0]));n=int(sys.argv[2]) if len(sys.argv)>2 else 6
w=int(sys.argv[3]) if len(sys.argv)>3 else 300;_i=Image.open(f[0]);h=w*_i.height//_i.width
im=Image.new('RGB',(n*w,-(-len(f)//n)*h))
for i,p in enumerate(f): im.paste(Image.open(p).convert('RGB').resize((w,h),Image.LANCZOS),((i%n)*w,(i//n)*h))
im.save(o+'/sheet.jpg',quality=88)
