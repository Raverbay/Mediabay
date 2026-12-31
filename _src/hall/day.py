"""Daylight in the rooms: less pink, a little more open. Reads the baked pictures, writes the textures of rooms 0-7 and 9."""
import json,os,sys,numpy as np
from PIL import Image
H='/home/claude/work/hall/'; d='/home/claude/mediabay/site/hall/'; ix=json.load(open(d+'index.json')); q=np.linspace(0,1,256); LUT=(np.clip(.86*(q*.965)+.14*(q*q*(3-2*q))-.045*np.sin(np.pi*q)**2,0,1)*255)
back={'5':'2','7':'4'}; n=0
for k,m in ix.items():
    if not m['uv'] or k[0]=='8': continue
    r,rest=k.split('-'); f=H+(f'out4/{k}.png' if r=='9' else f'out/{back.get(r,r)}-{rest}.png' if r in '0'+'57' and not os.path.exists(H+f'out2/{k}.png') else f'out2/{k}.png')
    if not os.path.exists(f): print('missing',k,f); continue
    a=np.array(Image.open(f).convert('RGB')); a=(a.astype(np.float32) if r=='9' else LUT[a].astype(np.float32))/255; y=a@np.array([.3,.59,.11]); a=a*np.array([.968,1.012,1.085]); a=np.clip(a,0,1)**.90; g=(a@np.array([.3,.59,.11]))[...,None]; a=np.clip(g+(a-g)*1.05,0,1)
    im=Image.fromarray((a*255).round().astype('uint8')); im.save(d+k+'.webp',quality=82,method=5); im.resize((im.width//2,)*2,Image.LANCZOS).save(d+k+'-s.webp',quality=84,method=5); n+=1
print(n,'textures')
