from PIL import Image,ImageEnhance
o='/home/claude/work/real/out/'; d='/home/claude/mediabay/site/hall/'
for n,W,t in (('wide',(1920,1080),''),('tall',(930,1875),'-tall')):
    for k,f in (('on','poster'),('off','dusk')): Image.open(o+f'{n}-{k}f.png').convert('RGB').resize(W,Image.LANCZOS).save(d+f'{f}{t}.jpg',quality=84,optimize=True,progressive=True)
