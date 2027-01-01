# python3 pack.py <tag>: pictures and distances of the walk -> site/walk
import json,sys,os,gzip,subprocess,glob
import numpy as np
from PIL import Image
tag=sys.argv[1]; O='/home/claude/work/real/out/'; I=O+tag+'/'; D='/home/claude/mediabay/site/walk/'; os.makedirs(D,exist_ok=True); NEAR=.25; GW,GH=480,300
def exr(p):
    import OpenEXR
    with OpenEXR.File(p) as f: c=f.channels(); k='RGB' if 'RGB' in c else 'RGBA' if 'RGBA' in c else None; a=c[k].pixels[...,0] if k else c['R'].pixels
    return np.asarray(a,np.float32)
def depth(p,out):
    z=exr(p)
    if z.shape!=(GH,GW): raise SystemExit(p+str(z.shape))
    z=np.where((z<=0)|(z>3000),5000,z); near=round(float(z.min())*.98,3); q=np.clip(np.round(near/z*65535),0,65535).astype(np.int64)
    a=np.pad(q,((1,0),(1,0))); e=q-(a[1:,:-1]+a[:-1,1:]-a[:-1,:-1]); e=((e+32768)%65536)-32768; e=np.where(e<0,-2*e-1,2*e).ravel()
    if e.max()>65535: e_=((e.max())); q=None; raise SystemExit('range %s'%p)
    open(out,'wb').write(gzip.compress((e&255).astype(np.uint8).tobytes()+(e>>8).astype(np.uint8).tobytes(),9,mtime=0)); json.dump(near,open(out+'.near','w')); return near
tr=json.load(open(O+'track.json')); F=[]; sc=dict(screens={},people={})
for p in glob.glob(O+'walk-scene*.json'):
    j=json.load(open(p)); sc['screens'].update(j['screens']); [sc['people'].__setitem__(k,v) for k,v in j['people'].items() if 'head' in v]
fx=json.load(open(O+'faces.json')) if os.path.exists(O+'faces.json') else {}
for f in tr['F']+tr.get('M',[])+tr.get('C',[]):
    n=f['n']; 
    if not os.path.exists(I+n+'-z.exr'): print('manca',n); continue
    g={k:f[k] for k in('n','u','p','y','t','fov','ar','who','img') if k in f and f[k] is not None}
    if 'img' not in f:
        if not os.path.exists(I+n+'.png'): print('manca',n); continue
        s=I+n+'.png'; d=D+n+'.webp'
        if not os.path.exists(d) or os.path.getmtime(d)<os.path.getmtime(s): Image.open(s).convert('RGB').save(d,quality=84 if f.get('hi') else 78,method=6)
    d=D+n+'.bin'
    if not os.path.exists(d) or os.path.getmtime(d)<os.path.getmtime(I+n+'-z.exr'): depth(I+n+'-z.exr',d)
    g['near']=json.load(open(d+'.near'))
    if n in fx and os.path.exists(D+n+'-f.webp'): g['face']=fx[n]; g.setdefault('who',n[2:])
    g['p']=[round(x,4) for x in g['p']]; g['y']=round(g['y'],3); g['t']=round(g['t'],3); F.append(g)
K=[[round(x,4) for x in k] for k in tr['K']]
json.dump(dict(near=NEAR,grid=[GW,GH],K=K,F=F,cover=tr['cover'],**sc),open(D+'walk.json','w'),separators=(',',':'))
print(len(F),sum(os.path.getsize(D+x) for x in os.listdir(D))//1024,'KB', sum(os.path.getsize(D+x) for x in os.listdir(D) if x.endswith('.bin'))//1024,'KB distanze')
