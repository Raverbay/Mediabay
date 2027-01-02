# original abstract prints and rugs for the rooms
from PIL import Image,ImageDraw,ImageFilter
import random,math,numpy as np
P=dict(sand=(222,205,178),cream=(238,230,214),terra=(178,86,54),sage=(122,138,112),navy=(38,54,72),ochre=(200,150,72),clay=(150,96,74),ink=(38,36,34),rose=(206,160,142),green=(58,84,68))
S=2
def fin(im,n,size):
    im=im.resize(size,3); a=np.asarray(im,np.float32); r=np.random.RandomState(hash(n)%999); g=r.normal(0,1,a.shape[:2]); g=np.asarray(Image.fromarray((g*40+128).clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.7)),np.float32)-128; a=a+g[...,None]*.10; Image.fromarray(a.clip(0,255).astype(np.uint8)).save(f'art/{n}.png')
def new(bg,w=800,h=1060): im=Image.new('RGB',(w*S,h*S),P[bg]); return im,ImageDraw.Draw(im)
def blob(d,cx,cy,r,c,seed,k=5,am=.22):
    R=random.Random(seed); ph=[(R.uniform(0,6.3),R.uniform(.3,1)/(i+1)) for i in range(k)]; pts=[]
    for i in range(240):
        a=i/240*2*math.pi; q=r*(1+am*sum(w*math.sin((j+1)*a+p) for j,(p,w) in enumerate(ph))); pts.append(((cx+q*math.cos(a))*S,(cy+q*1.15*math.sin(a))*S))
    d.polygon(pts,fill=P[c])
im,d=new('cream'); blob(d,330,380,210,'terra',1); blob(d,520,640,190,'sage',2); blob(d,300,800,110,'ochre',3); d.line([(120*S,960*S),(690*S,300*S)],fill=P['ink'],width=5*S); fin(im,'a0',(800,1060))
im,d=new('sand')
for i,c in enumerate(('navy','sage','cream','terra')): r=(300-i*66)*S; d.pieslice([400*S-r,620*S-r,400*S+r,620*S+r],180,360,fill=P[c]); d.rectangle([400*S-r,619*S,400*S+r,900*S],fill=P[c])
fin(im,'a1',(800,1060))
im,d=new('cream')
for i in range(15):
    y=170+i*48; d.line([((60+x*6)*S,(y+34*math.sin(x/17+i*.42)+10*math.sin(x/6+i))*S) for x in range(115)],fill=P[('green','green','sage','ochre')[i%4]],width=(9 if i%3 else 20)*S)
fin(im,'a2',(800,1060))
im,d=new('navy'); d.ellipse([230*S,170*S,570*S,510*S],fill=P['rose']); 
for i,c in enumerate(('green','sage','sand','terra')): d.polygon([(0,1060*S)]+[(x*8*S,(620+i*105+70*math.sin(x/16+i*1.7)+26*math.sin(x/7+i))*S) for x in range(101)]+[(800*S,1060*S)],fill=P[c])
fin(im,'a3',(800,1060))
im,d=new('sand'); R=random.Random(8)
for i in range(7):
    x=130+i*90; h=R.uniform(260,640); d.line([(400*S,1010*S),(x*S,(1010-h)*S)],fill=P['ink'],width=4*S)
    for j in range(7):
        t=.35+j*.1; px=400+(x-400)*t; py=1010-h*t
        for s in(-1,1): d.ellipse([(px+s*26-24)*S,(py-13)*S,(px+s*26+24)*S,(py+13)*S],fill=P[('green','sage','terra')[i%3]])
fin(im,'a4',(800,1060))
im,d=new('cream'); cs=('terra','ochre','navy','sage','rose','ink'); R=random.Random(5)
for a in range(4):
    for b in range(5):
        x,y=100+a*150,155+b*150; c=P[cs[R.randrange(6)]]; k=R.randrange(4); q=[x*S,y*S,(x+150)*S,(y+150)*S]
        if k==0: d.rectangle(q,fill=c)
        elif k==1: d.pieslice([(x-150)*S,y*S,(x+150)*S,(y+300)*S],270,360,fill=c)
        elif k==2: d.ellipse(q,fill=c)
        else: d.pieslice([x*S,y*S,(x+300)*S,(y+300)*S],180,270,fill=c)
fin(im,'a5',(800,1060))
def rug(n,bg,a,b,c,kind):
    w,h=1500,1000; im=Image.new('RGB',(w*S,h*S),P[bg]); d=ImageDraw.Draw(im)
    if kind==0:
        for m,co in((40,a),(62,bg),(84,b),(96,bg)): d.rectangle([m*S,m*S,(w-m)*S,(h-m)*S],fill=P[co])
        for i in range(5):
            for j in range(3):
                x,y=250+i*250,240+j*260
                for r,co in((118,a),(92,bg),(66,b),(34,c)): d.polygon([(x*S,(y-r)*S),((x+r)*S,y*S),(x*S,(y+r)*S),((x-r)*S,y*S)],fill=P[co])
    elif kind==1:
        for i in range(26): y=30+i*37; d.rectangle([0,y*S,w*S,(y+(22 if i%3 else 9))*S],fill=P[(a,bg,b)[i%3]])
        for i in range(30): d.polygon([((i*50)*S,520*S),((i*50+25)*S,470*S),((i*50+50)*S,520*S),((i*50+25)*S,570*S)],fill=P[c])
    else:
        d.rectangle([46*S,46*S,(w-46)*S,(h-46)*S],outline=P[a],width=16*S); blob(d,480,430,210,a,11); blob(d,1000,560,240,b,12); blob(d,760,300,90,c,13)
    # the weave
    A=np.asarray(im.resize((w,h),3),np.float32); yy,xx=np.mgrid[:h,:w]; A*=(1+.07*np.sin(xx*1.57)*np.sin(yy*1.57))[...,None]; r=np.random.RandomState(3).normal(0,7,(h,w,1)); Image.fromarray((A+r).clip(0,255).astype(np.uint8)).save(f'art/{n}.png')
rug('r0','cream','clay','navy','ochre',0); rug('r1','sand','sage','cream','terra',1); rug('r2','cream','terra','sage','ochre',2); rug('r3','navy','sand','clay','cream',0)
