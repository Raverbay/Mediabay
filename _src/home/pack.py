# python3 pack.py <tag>: pictures and distances of the walk -> site/walk
import math,json,sys,os,gzip,subprocess,glob
import numpy as np
from PIL import Image
tag=sys.argv[1]; O='/home/claude/work/real/out/'; I=O+tag+'/'; D='/home/claude/work/walkparts2/'; os.makedirs(D,exist_ok=True); OUT='/home/claude/mediabay/site/walk/'; os.makedirs(OUT,exist_ok=True); os.makedirs(D,exist_ok=True); NEAR=.25; GW,GH=480,300
def exr(p):
    import OpenEXR
    with OpenEXR.File(p) as f: c=f.channels(); k='RGB' if 'RGB' in c else 'RGBA' if 'RGBA' in c else None; a=c[k].pixels[...,0] if k else c['R'].pixels
    return np.asarray(a,np.float32)
def rays(f,gw,gh):
    import math
    a,b=math.radians(f['y']),math.radians(f['t']); d=np.array([math.sin(a)*math.cos(b),math.cos(a)*math.cos(b),math.sin(b)]); r=np.array([math.cos(a),-math.sin(a),0]); u=np.cross(r,d); v=math.tan(math.radians(f['fov'])/2)
    X,Y=np.meshgrid(((np.arange(gw)+.5)/gw*2-1)*v*f['ar'],(1-(np.arange(gh)+.5)/gh*2)*v); return d+X[...,None]*r+Y[...,None]*u,(r,u,d,v)
def quad(f,c,ex,ey,w,h,W,H):
    _,(r,u,d,v)=rays(f,2,2); P=[]
    for a,b in((-1,-1),(1,-1),(1,1),(-1,1)):
        q=np.array(c)+np.array(ex)*a*w/2+np.array(ey)*b*h/2-np.array(f['p']); z=q@d
        if z<.15: return None
        P.append(((q@r/z/v/f['ar']+1)/2*W,(1-q@u/z/v)/2*H))
    return P
def heal(im,f):
    """dark menu board: no white rim around whoever stands in front; floor lamp of the living room: a warm shade"""
    from PIL import ImageDraw,ImageFilter
    W,H=im.size; a=None
    for P,fill in((quad(f,*[sc['screens']['board'][k] for k in('c','ex','ey','w','h')],W,H) if f['n'][-3:]!='' else None,'board'),(quad(f,(2.95,RY6+6.55,Z0+1.51),(math.cos(math.radians(f['y'])),-math.sin(math.radians(f['y'])),0),(0,0,1),.44,.36,W,H),'lamp')):
        if not P or max(x for x,_ in P)<0 or min(x for x,_ in P)>W or max(x for x,_ in P)-min(x for x,_ in P)>6*W: continue
        y=f['p'][1]
        if fill=='board' and not 5<y<24 or fill=='lamp' and y<49: continue
        m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(P,fill=255); m=np.asarray(m,np.float32)/255; a=np.asarray(im,np.float32)/255 if a is None else a; lo=a.min(2)
        if fill=='board': k=(m*np.clip((a[...,2]-.42)/.2,0,1)*np.clip((a[...,2]-a[...,0]+.09)/.06,0,1))[...,None]; a=a*(1-k)+np.array([.055,.145,.135])*k
        else:
            k=(m*np.clip((lo-.60)/.16,0,1))[...,None]; ys=[q[1] for q in P]; t=np.clip((np.arange(H)[:,None,None]-min(ys))/(max(ys)-min(ys)+1e-6),0,1); a=a*(1-k)+(np.array([.97,.72,.46])*(1-t)+np.array([1,.88,.68])*t)*k
    return im if a is None else Image.fromarray((a*255+.5).clip(0,255).astype(np.uint8))
RY6=9.3+45; Z0=1.55
def depth(p,out,f):
    z=exr(p); gh,gw=z.shape; z=np.where((z<=0)|(z>3000),5000,z); e=RY6+7.2
    if f['p'][1]>45 and f['p'][1]<e:
        # the garden behind the glass stands on one backdrop, so the sky does not sparkle between the leaves
        D=rays(f,gw,gh)[0]; yy=f['p'][1]+D[...,1]*z; b=np.where(D[...,1]>.02,(e+9-f['p'][1])/np.maximum(D[...,1],.02),60); z=np.where(yy>e+4.9,np.clip(b,1,60),z)
    z=np.maximum(z,.05); near=round(float(z.min())*.98,3); q=np.clip(np.round(near/z*65535),0,65535).astype(np.int64)
    a=np.pad(q,((1,0),(1,0))); e=q-(a[1:,:-1]+a[:-1,1:]-a[:-1,:-1]); e=((e+32768)%65536)-32768; e=np.where(e<0,-2*e-1,2*e).ravel()
    open(out,'wb').write(gzip.compress((e&255).astype(np.uint8).tobytes()+(e>>8).astype(np.uint8).tobytes(),9,mtime=0)); json.dump([near,gw,gh],open(out+'.near','w'))
def crisp(im):
    """a print-style finish: a little local contrast, a little sharpening"""
    from PIL import ImageFilter
    w,h=im.size; im=im.filter(ImageFilter.UnsharpMask(radius=h/28,percent=14,threshold=0)); return im.filter(ImageFilter.UnsharpMask(radius=1.1,percent=70,threshold=1))
tr=json.load(open(O+'track.json')); F=[]; sc=dict(screens={},people={})
for p in glob.glob(O+'walk-scene*.json'):
    j=json.load(open(p)); sc['screens'].update(j['screens']); [sc['people'].__setitem__(k,v) for k,v in j['people'].items() if 'head' in v]
fx=json.load(open(O+'faces.json')) if os.path.exists(O+'faces.json') else {}
for f in tr['F']+tr.get('M',[])+tr.get('C',[]):
    n=f['n']; 
    if not os.path.exists(I+n+'-z.exr'): print('manca',n); continue
    g={k:f[k] for k in('n','set','u','p','y','t','fov','ar','who','img') if k in f and f[k] is not None}
    if 'img' not in f:
        if not os.path.exists(I+n+'.png'): print('manca',n); continue
        s=I+n+'.png'; d=D+n+'.webp'
        if not os.path.exists(d) or os.path.getmtime(d)<os.path.getmtime(s): crisp(heal(Image.open(s).convert('RGB'),f)).save(d,quality=82 if f.get('hi') else 74,method=6)
    d=D+n+'.bin'
    if not os.path.exists(d) or os.path.getmtime(d)<os.path.getmtime(I+n+'-z.exr'): depth(I+n+'-z.exr',d,f)
    q=json.load(open(d+'.near')); g['near']=q[0]; g['g']=q[1:]
    if n in fx and os.path.exists(D+n+'-f.webp'): g['face']=fx[n]; g.setdefault('who',n.split('-')[-1])
    g['p']=[round(x,4) for x in g['p']]; g['y']=round(g['y'],3); g['t']=round(g['t'],3); F.append(g)
K=[[round(x,4) for x in k] for k in tr['K']]
# a few pictures per file, in walking order, so a phone asks for twenty files and not two hundred
from hashlib import sha1
R_=['hall','ristorante','bar','negozio','bottega','studio','laboratorio','casa']; cov=[g for g in F if g['n'].startswith('cover')]; G=[]
for c in cov: G.append([c])
for st in('tall','wide'):
    l=sorted((g for g in F if g.get('set')==st),key=lambda g:g['u'])
    while l: n=4 if any('-a-' in g['n'] or '-b-' in g['n'] for g in l[:4]) else 5; G.append(l[:n]); l=l[n:]
G+=[[g] for g in sorted((g for g in F if g['n'].startswith('m-')),key=lambda g:R_.index(g['who']))]; rest=[g for q in G for g in q if g not in cov]
for old in os.listdir(OUT): os.remove(OUT+old)
for k,gs in enumerate(G):
    b=b'MBWALK1\n'; name=f'p{k:02d}'
    for g in gs:
        at=[name]
        for x in(None if 'img' in g else '.webp','.bin','-f.webp' if 'face' in g else None):
            if x: c=open(D+g['n']+x,'rb').read(); at+=[len(b),len(c)]; b+=c
            else: at+=[0,0]
        g['pk']=at
    open(OUT+name+'.bin','wb').write(b)
json.dump(dict(K=K,F=cov+rest,cover=tr['cover'],**sc),open(OUT+'walk.json','w'),separators=(',',':'))
print(len(F),len(os.listdir(OUT)),sum(os.path.getsize(OUT+x) for x in os.listdir(OUT))//1024,'KB')
