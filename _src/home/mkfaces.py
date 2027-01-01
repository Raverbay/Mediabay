import json,sys,glob,os
from PIL import Image
t=sys.argv[1]; I=f'/home/claude/work/real/out/{t}/'; D='/home/claude/mediabay/site/walk/'; J={}
for f in glob.glob(I+'face-*.json'):
    for n,r in json.load(open(f)).items():
        ims=[Image.open(I+f'{n}-face-{s}.png').convert('RGB') for s in('base','aa','oh','ee','mm','blink')]; w,h=ims[0].size; im=Image.new('RGB',(w*6,h)); [im.paste(a.resize((w,h)),(i*w,0)) for i,a in enumerate(ims)]; im.save(D+n+'-f.webp',quality=92,method=6); J[n]=[round(v,6) for v in r]
json.dump(J,open('/home/claude/work/real/out/faces.json','w')); print(len(J))
