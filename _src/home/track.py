# The visit, metre by metre: shared by Blender (which takes the pictures) and by the page (which walks between them).
import json,math,sys
Z=1.55+1.62; RY=[9.3+7.5*k for k in range(8)]; R='/home/claude/work/real/out/'
def ang(p,t): return math.degrees(math.atan2(t[0]-p[0],t[1]-p[1]))
K=[]; F=[]
def k(u,p,yd,pd=-3,fd=42,yp=None,pp=0,fp=49,frame=True,hi=False,name=None,fy=None,fp_=-1,rooms='',land=0,fov=53,ar=1.6):
    """u | place | desktop: yaw, pitch, lens | phone: yaw, pitch, lens"""
    yp=yd if yp is None else yp; K.append([u,*p,yd,pd,fd,yp,pp,fp])
    if frame:
        n=name or 'f%03d'%round((u+1)*100)
        F.append(dict(n='w-'+n,set='wide',u=u,p=p,y=yd if fy is None else fy,t=(pd+fp_)/2 if name is None or n[0]=='a' else fp_,fov=47 if fd==42 and fov==53 else fov,ar=1.6,hi=int(hi),rooms=rooms,land=land))
        F.append(dict(n='t-'+n,set='tall',u=u,p=p,y=yp,t=pp,fov=fp+(2.5 if hi else 4),ar=.56 if hi else .76,hi=int(hi),rooms=rooms,land=land))
out='-1,0'
k(-1,(-22,-35,1.5),0,frame=False); K[-1][4:]=[ang((-22,-35),(.8,3)),math.degrees(math.atan2(4.0,44.3)),28,ang((-22,-35),(.8,3)),0,0]  # replaced in the page: the cover has its own two cameras
k(-.84,(-16.2,-24.5,1.9),ang((-16.2,-24.5),(0,2)),3.5,34,ang((-16.2,-24.5),(-3,2)),5,47,rooms=out,land=1,fov=50,fp_=4)
k(-.70,(-10.6,-17.6,2.2),ang((-10.6,-17.6),(1.2,1)),3,38,ang((-10.6,-17.6),(.6,1)),4,48,rooms=out,land=1,fov=52,fp_=3)
k(-.57,(-5.8,-12.4,2.5),ang((-5.8,-12.4),(2,1)),2,40,ang((-5.8,-12.4),(2,1)),3,49,rooms=out,land=1,fp_=2)
k(-.46,(-2.0,-8.9,2.75),ang((-2,-8.9),(2.3,1)),1,42,ang((-2,-8.9),(2.2,1)),2,49,rooms=out,land=1,fp_=1)
k(-.36,(.7,-6.1,3.0),ang((.7,-6.1),(2.4,2)),0,42,None,1,49,rooms=out,land=1,fp_=0)
k(-.27,(1.85,-3.9,Z),6,-1,42,None,0,49,rooms=out,land=0)
k(-.19,(2.12,-2.1,Z),4,-2,42,None,0,49,rooms=out)
k(-.12,(2.17,-.75,Z),4,-2,42,None,0,49,rooms=out)
k(-.06,(2.16,.35,Z),6,-2,42,8,0,49,rooms=out)
sara=(3.05,4.9); A=(1.3,1.7)
k(.02,(1.9,1.05,Z),14,-3,42,18,0,49,rooms=out)
k(.18,(*A,Z),19,-3,42,ang(A,sara)-1,4,49,hi=True,rooms=out,name='a-hall'); k(.43,(*A,Z),19,-3,42,ang(A,sara)-1,4,49,frame=False)
B=(1.15,3.7); dr=(2.62,8.42)
k(.52,(1.2,2.9,Z),14,-3,42,16,0,49,rooms=out)
k(.64,(*B,Z),9,-3,42,ang(B,dr)-1,7,47,hi=True,rooms=out,name='b-hall',fov=57,fp_=3); k(.75,(*B,Z),9,-3,42,ang(B,dr)-1,7,47,frame=False)
k(.86,(.95,5.9,Z),3,-2,42,4,0,49,rooms='-1,0,1')
k(.95,(.72,7.9,Z),5,-2,42,4,0,49,rooms='-1,0,1')
NM=['ristorante','bar','negozio','bottega','studio','laboratorio','casa']
P=[(2.45,4.15),(2.05,4.2),(1.95,4.35),(2.45,4.45),(2.1,4.2),(2.1,4.3),(2.0,4.35)]
T=[(3.35,3.55),(4.35,7.13),(3.45,5.15),(3.55,4.02),(4.30,6.2),(4.35,7.1),(3.35,3.75)]
BB=[(2.05,2.85),(2.45,3.85),(2.25,3.05),(2.1,2.85),(2.25,3.35),(2.45,3.85),(1.5,1.95)]
for i,n in enumerate(NM):
    y=RY[i]; u=i+1; q=','.join(str(a) for a in range(i,min(7,i+3))); a=(-.1,y+1.3); per=(P[i][0],y+P[i][1]); b=(BB[i][0],y+BB[i][1]); t=(T[i][0],y+T[i][1]); ya=33; yb=ang(b,t)-(11,9,10,11,10,9,10)[i]; pb=ang(b,t)
    k(u+.03,(.45,y-.25,Z),9,-2,42,12,0,49,rooms=q if i else '-1,0,1')
    k(u+.13,(.1,y+.6,Z),22,-3,42,28,0,49,rooms=q)
    k(u+.24,(*a,Z),ya,-3,42,ang(a,per)+1,4,49,hi=True,rooms=q,name='a-'+n); k(u+.43,(*a,Z),ya,-3,42,ang(a,per)+1,4,49,frame=False)
    m=((a[0]+b[0])/2,(a[1]+b[1])/2); k(u+.51,(*m,Z),(ya+yb)/2+1,-3,42,(ang(a,per)+pb)/2,0,49,rooms=q)
    pf=(50,57,50,50,57,57,57)[i]; pp_=(2,11,5,3,7,11,3)[i]; pd_=(-3,3,-3,-3,1,3,-3)[i]; k(u+.62,(*b,Z),yb,pd_,42,pb,pp_,pf,hi=True,rooms=q,name='b-'+n,fov=(57,64,59,57,62,64,61)[i],fp_=(1,7.5,2.5,1.5,4.5,7.5,1)[i]); k(u+.74,(*b,Z),yb,pd_,42,pb,pp_,pf,frame=False)
    if i<6:
        if abs(pb-26)>12: k(u+.775,((b[0]+1.35)/2-.06,(b[1]+3.15)/2-y/2-.16+y if 0 else (b[1]+y+3.15)/2-.16,Z),(yb+24)/2,-3,42,(pb+26)/2,pp_/2,49,rooms=q)
        k(u+.805,(1.35,y+3.15,Z),24,-2,42,26,0,49,rooms=q)
        k(u+.865,(1.0,y+4.4,Z),11,-2,42,11,0,49,rooms=q)
        k(u+.92,(.70,y+5.7,Z),6,-2,42,6,0,49,rooms=q)
    else:
        k(u+.785,(1.36,y+2.5,Z),(yb+10)/2,-3,42,(pb+8)/2,1,49,rooms=q)
        k(u+.84,(1.3,y+3.3,Z),10,-2,42,8,0,49,rooms=q)
        k(u+.96,(1.0,y+4.7,Z),4,0,42,2,1,49,rooms=q,hi=True,name='garden',fp_=1)
        k(9.0,(.95,y+4.9,Z),3,0,42,2,1,49,frame=False)
# in between, for wide screens: more of what stands beside the path comes into view
def extra(u,p,y,t,fov,rooms,land=0): F.append(dict(n='w-x%03d'%round((u+1)*1000),set='wide',u=u,p=p,y=y,t=t,fov=fov,ar=1.6,hi=0,rooms=rooms,land=land))
extra(-.945,(-20.55,-32.25,1.61),31.1,4.8,37,out,1); extra(-.905,(-18.95,-29.2,1.72),31.2,4.3,40,out,1); extra(-.87,(-17.4,-26.5,1.82),31.2,4,44,out,1)
for i in range(6): extra(i+1.892,(.85,RY[i]+5.05,Z),8,-1.5,47,','.join(str(a) for a in range(i,min(7,i+3))))
extra(7.90,(1.13,RY[6]+4.2,Z),5,0,47,'6')
def dirp(p,t): return ang(p,t),math.degrees(math.atan2(t[2]-p[2],math.hypot(t[0]-p[0],t[1]-p[1])))
cw=(-22,-35,1.5); ct=(-20.5,-25,1.4); a,b=dirp(cw,(.8,3,5.5)),dirp(ct,(-7.2,2,5.0)); cover=dict(wide=dict(p=cw,y=a[0],t=a[1]),tall=dict(p=ct,y=b[0],t=b[1]))
C=[dict(n='cover-wide',u=-1,p=cw,y=a[0],t=a[1],fov=28,ar=2560/1440,hi=0,rooms=out,land=1,img='home-wide-on.webp'),dict(n='cover-tall',u=-1,p=ct,y=b[0],t=b[1],fov=51,ar=1240/2500,hi=0,rooms=out,land=1,img='home-tall-on.webp')]
import glob,os
H={}
for f in glob.glob(R+'walk-scene*.json'):
    for n,v in json.load(open(f))['people'].items():
        if 'head' in v: H[n]=v
M=[]
for i,(n,a_) in enumerate([('hall',A)]+[(n,(-.1,RY[i]+1.3)) for i,n in enumerate(NM)]):
    if n not in H: continue
    h=H[n]['head']; d=math.hypot(a_[0]-h[0],a_[1]-h[1]); q=1.35/d; p=(h[0]+(a_[0]-h[0])*q,h[1]+(a_[1]-h[1])*q,h[2]+.04)
    M.append(dict(n='m-'+n,u=None,who=n,p=p,y=ang(p,h)+8,t=-7,fov=42,ar=1.6,hi=1,rooms=str(i-1) if i else '-1',land=0))
json.dump(dict(K=K,F=F,C=C,M=M,cover=cover),open(R+'track.json','w')); print(len(K),len(F),sum(f['hi'] for f in F))
