import json,os,glob,numpy as np
from PIL import Image
o='out/'; d='/home/claude/mediabay/site/hall/'; ix={}
q=np.linspace(0,1,256); LUT=(np.clip(.86*(q*.965)+.14*(q*q*(3-2*q))-.045*np.sin(np.pi*q)**2,0,1)*255).round().astype('uint8')
for f in sorted(glob.glob(o+'[0-4]-*.json')):
    n=os.path.basename(f)[:-5]; ix[n]=json.load(open(f)); open(d+n+'.bin','wb').write(open(o+n+'.bin','rb').read())
    if ix[n]['uv']:
        im=Image.fromarray(LUT[np.array(Image.open(o+n+'.png').convert('RGB'))]); im.save(d+n+'.webp',quality=82,method=6); im.resize((im.width//2,)*2,Image.LANCZOS).save(d+n+'-s.webp',quality=84,method=6)
json.dump(ix,open(d+'index.json','w'),separators=(',',':'))
for n in ('bag-0','bag-1','bag-2','coat','visit'):
    if os.path.exists(o+n+'.png'): Image.open(o+n+'.png').convert('RGB').save(d+n+'.webp',quality=84,method=6)
print(len(ix)); os.system(f'du -sh {d}; ls -la {d} | awk "{{print \\$5,\\$9}}" | sort -n | tail -8')
