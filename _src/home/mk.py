import sys
from PIL import Image,ImageFilter
import os
tag=sys.argv[1]; o='/home/claude/work/real/out/'; d='/home/claude/mediabay/site/hall/'
for n,W in (('wide',(2560,1440)),('tall',(1240,2500))):
    for k in('on','off'):
        f=o+f'{n}-{k}{tag}.png'
        if not os.path.exists(f): print('no',f); continue
        im=Image.open(f).convert('RGB')
        if im.size!=W: im=im.resize(W,Image.LANCZOS)
        im=im.filter(ImageFilter.UnsharpMask(radius=1.1,percent=60,threshold=1))
        im.save(d+f'home-{n}-{k}.webp',quality=86,method=6)
        if n=='wide': im.resize((1600,900),Image.LANCZOS).save(d+f'home-{n}-{k}-s.webp',quality=84,method=6)
    f=o+f'{n}-z{tag}.png'
    if os.path.exists(f):
        im=Image.open(f).convert('RGB').resize((W[0]//2,W[1]//2),Image.BOX)
        r,g,b=im.split(); r=r.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(2.2)); im=Image.merge('RGB',(r,g.filter(ImageFilter.GaussianBlur(.6)),r.filter(ImageFilter.GaussianBlur(W[1]/90)))); im.save(d+f'home-{n}-z.webp',quality=92,method=6)
        if n=='wide': im.resize((800,450)).save(d+f'home-{n}-z-s.webp',quality=92,method=6)
for f in sorted(os.listdir(d)):
    if f.startswith('home-'): print(f,os.path.getsize(d+f)//1024,'KB')
