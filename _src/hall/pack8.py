"""Bring the outside (room 8) into the site: textures, raw meshes, halo points. Then run pack3.py."""
import json,shutil,glob,os
from PIL import Image
o='/home/claude/work/hall/out6/'; raw='/home/claude/work/hall/raw/'; d='/home/claude/mediabay/site/hall/'; ix=json.load(open(raw+'index.json'))
for f in glob.glob(o+'8-*.json')+glob.glob('/home/claude/work/hall/out4/9-*.json'):
    o=os.path.dirname(f)+'/'; n=os.path.basename(f)[:-5]; ix[n]=json.load(open(f)); shutil.copy(o+n+'.bin',raw)
    if ix[n]['uv']:
        for x in (('','-n') if n[0]=='8' else ('',)): im=Image.open(o+n+x+'.png').convert('RGB'); im.save(d+n+x+'.webp',quality=82,method=5); im.resize((im.width//2,)*2,Image.LANCZOS).save(d+n+x+'-s.webp',quality=84,method=5)
if os.path.exists(o:='/home/claude/work/hall/out6/halo.json'): shutil.copy(o,d)
import numpy as np
def tris(n,keep):
    m=ix[n]; b=open(raw+n+'.bin','rb').read(); V=m['v']; q=np.frombuffer(b,'<u2',V*4).reshape(-1,4)[:,:3]/65535; P=np.array(m['lo'])+q*(np.array(m['hi'])-np.array(m['lo'])); h=V*12; I=np.frombuffer(b,'<u4' if m['wide'] else '<u2',m['i'],h).reshape(-1,3); I=I[keep(P[I].mean(1),I)]; used=np.unique(I); re=np.zeros(V,np.uint32); re[used]=np.arange(len(used)); wide=len(used)>65535
    a=np.frombuffer(b,'<u2',V*4).reshape(-1,4)[used]; e=np.frombuffer(b,'<u4',V,V*8)[used]; open(raw+n+'.bin','wb').write(a.tobytes()+e.tobytes()+re[I].astype(np.uint32 if wide else np.uint16).tobytes()); m.update(v=len(used),i=int(I.size),wide=bool(wide)); print(n,V,'->',len(used))
tris('0-shell',lambda c,I:c[:,2]<.415); tris('0-props',lambda c,I:c[:,2]<.42)
ix['9-ceil']['hi'][0]=4.56  # the edge of the ceiling must not show outside
ix.pop('0-deck',None); [os.remove(f) for f in glob.glob(d+'0-deck*')]
json.dump(ix,open(raw+'index.json','w'),separators=(',',':')); shutil.copy(raw+'index.json',d); print(sorted(k for k in ix if k[0] in '89'))
