import json,os,glob,numpy as np
from PIL import Image
d='/home/claude/mediabay/site/hall/'; q=np.linspace(0,1,256); LUT=(np.clip(.86*(q*.965)+.14*(q*q*(3-2*q))-.045*np.sin(np.pi*q)**2,0,1)*255).round().astype('uint8')
for f in glob.glob(d+'[0-9]-*'): os.remove(f)
ix={}; src=[]
for f in glob.glob('out/[024]-*.json'):
    n=os.path.basename(f)[:-5]; k,rest=n.split('-'); src.append(('out/'+n,{'0':'0','2':'5','4':'7'}[k]+'-'+rest,{'0':0,'2':-39.2,'4':-47.2}[k]))
for f in glob.glob('out2/[1-6]-*.json'): n=os.path.basename(f)[:-5]; src.append(('out2/'+n,n,0))
for a,n,dz in sorted(src,key=lambda x:x[1]):
    m=json.load(open(a+'.json')); m['lo'][2]+=dz; m['hi'][2]+=dz; ix[n]=m; open(d+n+'.bin','wb').write(open(a+'.bin','rb').read())
    if m['uv']: im=Image.fromarray(LUT[np.array(Image.open(a+'.png').convert('RGB'))]); im.save(d+n+'.webp',quality=82,method=5); im.resize((im.width//2,)*2,Image.LANCZOS).save(d+n+'-s.webp',quality=84,method=5)
json.dump(ix,open(d+'index.json','w'),separators=(',',':'))
if os.path.exists('out2/honey.png'): Image.open('out2/honey.png').convert('RGB').save(d+'honey.webp',quality=84,method=6)
print(len(ix),sorted({n[0] for n in ix})); os.system(f'du -sh {d}')
