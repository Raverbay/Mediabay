"""The outside: a small island in a bay, in the afternoon sun. Room number 8."""
exec(open('/home/claude/work/hall/big.py').read())
import numpy as np
cur[0]=8; random.seed(11); R=random.uniform
def hexc(h): h=h.lstrip('#'); return tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))
def col(n,h,rough=.8,k=2.0,sc=(1,1,1),v=.18): c=hexc(h); return noise_mat(n,tuple(x*(1-v) for x in c),tuple(min(1,x*(1+v)) for x in c),sc,k,rough,.08,.003)
dark=pbr('dark',(.05,.052,.05),.55); cotto=col('cotto','#c0613b'); verde=col('verde','#3b7263'); sabbia=col('sabbia','#b08648'); ocra=col('ocra','#c98a3a'); blu=col('blu','#3a6f94'); rosa=col('rosa','#cf8468'); bianco=col('bianco','#ece5d8',.85,2,(1,1,1),.06); granito=col('granito','#b8a08c',.95,1.3,(1,1,1.6),.35); terra=col('terra','#8a8455',1,.8,(1,1,1),.4)
soff=woodm('soff',(.36,.22,.12),(.55,.37,.21),'x',1.6); slat=woodm('slat',(.30,.17,.085),(.46,.29,.155),'z',2.2); quay=woodm('quay',(.38,.29,.20),(.54,.43,.31),'x',1.4)
warm=emi('warm',(1,.58,.26),1.0); warm2=emi('warm2',(1,.66,.34),1.9); bulb=emi('bulb',(1,.74,.42),14); let=emi('let',(1,.90,.74),7.5); letd=emi('letd',(1,.86,.66),4.5)
F=-14.4; RH=5.62   # the hall stands in front and is taller
RT=4.2   # top of the ceilings underneath
def roof(y,l,z=RT,x0=-5.7,x1=7.3,th=.24,edge=bianco):
    B('shell',(x1-x0,l,th),((x0+x1)/2,y+l/2,z+th/2),edge,.0)
    B('shell',(x1-W-.65,l-.05,.03),((x1+W+.65)/2,y+l/2,z-.012),soff,0)
def lantern(x0,x1,ya,yb,z0,z1,frame=dark,gl=warm,step=1.1):
    """a glazed box that glows, with thin uprights"""
    B('shell',(x1-x0-.12,yb-ya-.12,z1-z0),((x0+x1)/2,(ya+yb)/2,(z0+z1)/2),gl,0); B('shell',(x1-x0+.5,yb-ya+.5,.16),((x0+x1)/2,(ya+yb)/2,z1+.08),frame,0)
    n=max(2,round((yb-ya)/step))
    for k in range(n+1): B('props',(.09,.07,z1-z0),(x1-.03,ya+(yb-ya)*k/n,(z0+z1)/2),frame,0)
    n=max(2,round((x1-x0)/step))
    for k in range(n+1): B('props',(.07,.09,z1-z0),(x0+(x1-x0)*k/n,ya+.03,(z0+z1)/2),frame,0)
# ---- the island: the same shoreline is drawn by the water in hall.js
def shore(x,y):
    a=17+4*math.sin(y*.06+1.3)+2.2*math.sin(y*.17); cx=2+3*math.sin(y*.045); return (1-abs((x-cx)/a)**2.4-abs((y-42)/80)**4)*a*.42
def ss(a,b,x): t=max(0,min(1,(x-a)/(b-a))); return t*t*(3-2*t)
from mathutils import noise as NN
def ground(x,y):
    s=shore(x,y); 
    if s<0: return -.75+s*.13
    h=-.75+.585*ss(0,8.5,s); land=ss(-7.5,-12.5,x)*ss(1.5,7,s); return h+land*(.55+.75*NN.noise(Vector((x*.13,y*.13,3)))+.18*NN.noise(Vector((x*.5,y*.5,1))))+.045*NN.noise(Vector((x*.35,y*.35,0)))*ss(1,5,s)*(1 if x>12.2 or y<-23.5 or x<-6 else 0)
sand=col('sand','#ead7b2',.95,1.1,(1,1,1),.07); gx=[-24+k*.62 for k in range(83)]; gy=[-46+k*1.12 for k in range(157)]; me=D.meshes.new('isle'); N=len(gx); me.from_pydata([(x,y,ground(x,y)) for y in gy for x in gx],[],[(j*N+i,j*N+i+1,(j+1)*N+i+1,(j+1)*N+i) for j in range(len(gy)-1) for i in range(N-1) if max(shore(gx[i],gy[j]),shore(gx[i+1],gy[j+1]))>-4]); me.materials.append(sand); put('sand',link(D.objects.new('isle',me)))
for p in me.polygons: p.use_smooth=True
B('deck',(17.6,8.4,.14),(2.75,F-3.9,-.05),quay,0); B('deck',(4.7,118.5,.14),(7.70,44.6,-.09),quay,0)
for k in range(2): B('deck',(7.0,.46,.2),(.6,F-8.3-k*.44,-.2-k*.17),quay,0)
for k in range(34): y=F-9.2-k*.40; B('deck',(2.7,.36,.07),(.6+.9*math.sin(k*.11),y,max(ground(.6,y)+.10,-.62)),quay,0,(0,0,-.10*math.cos(k*.11)))
# ---- the front: slats around the door, light under the roof
for x0,x1,z0,z1 in ((-5.0,-1.04,0,5.56),(2.24,4.72,0,5.56),(-1.04,2.24,3.32,5.56)):
    B('shell',(x1-x0,.06,z1-z0),((x0+x1)/2,F-.26,(z0+z1)/2),dark,0); n=round((x1-x0)/.16)
    for k in range(n): B('props',(.075,.07,z1-z0),(x0+(k+.5)*(x1-x0)/n,F-.32,(z0+z1)/2),slat,0)
for x in (-1.10,2.30): B('props',(.12,.62,3.38),(x,F-.42,1.69),brass and ocra,0)
B('props',(3.52,.62,.12),(.6,F-.42,3.38),ocra,0)
B('shell',(13.0,17.6,.26),(.8,F+5.1,RH+.13),bianco,0); B('shell',(12.9,3.3,.03),(.8,F-1.95,RH-.012),soff,0); B('shell',(2.6,14.2,.03),(5.95,F+6.9,RH-.012),soff,0); B('props',(9.6,.05,.02),(-.1,F-.75,RH-.035),warm2,0)
for x in (-5.4,7.0): B('props',(.14,.14,RH),(x,F-3.4,RH/2),dark,0)
# roof sign, standing on the edge like the name of a harbour
def word(body,size,loc,rot,mat,ext=.05,space=.97,align='CENTER'):
    cu=D.curves.new('t','FONT'); cu.body=body; cu.font=D.fonts.load('/home/claude/work/hall/logo.ttf'); cu.size=size; cu.extrude=ext; cu.align_x=align; cu.resolution_u=4; cu.space_character=space; o=link(D.objects.new('t',cu)); o.location=loc; o.rotation_euler=rot; cu.materials.append(mat); return put('props',o)
word('MediaBay',2.15,(.8,F-3.3,RH+.42),(math.radians(90),0,0),let,.07)
for x in np.linspace(-4.2,5.8,9): B('props',(.05,.05,.3),(x,F-3.25,RH+.36),dark,0)
B('props',(11.2,.06,.06),(.8,F-3.25,RH+.36),dark,0)
# ---- seven buildings, seven roofs
yy=lambda i:Y0[i]-T/2; ll=lambda i:LEN[i]+T
# 0 restaurant: low roof, chimneys
roof(.2,ll(0)-.2)
for x,y,h in ((-3.0,4.2,2.0),(-2.1,4.9,1.5)): B('shell',(.7,.7,h),(x,y,RT+h/2),cotto,0); B('props',(.9,.9,.1),(x,y,RT+h+.12),dark,0)
# 1 bar: roof terrace with a green lantern
roof(yy(1),ll(1)); lantern(-3.4,3.6,yy(1)+2.2,yy(1)+8.4,RT+.24,RT+2.5,verde,warm)
# 2 shop: the tall hall
B('shell',(9.4,ll(2),.3),(.1,yy(2)+ll(2)/2,RT+.1),dark,0); lantern(-4.4,4.8,yy(2)+.3,yy(2)+ll(2)-.3,RT+.2,RT+3.0,dark,warm,1.4); roof(yy(2),ll(2),RT+3.05,-5.4,6.6,.3); B('shell',(2.5,ll(2),.18),(6.0,yy(2)+ll(2)/2,RT+.09),dark,0)
# 3 food shop: tiled gable roof
def gable(y,l,x0,x1,z,h,mat,wall):
    m=(x0+x1)/2; me=D.meshes.new('g'); t=.16
    v=[(x0,y,z),(m,y,z+h),(x1,y,z),(x0,y+l,z),(m,y+l,z+h),(x1,y+l,z),(x0,y,z+t),(m,y,z+h+t),(x1,y,z+t),(x0,y+l,z+t),(m,y+l,z+h+t),(x1,y+l,z+t)]
    me.from_pydata(v,[],[(6,7,10,9),(7,8,11,10),(0,3,4,1),(1,4,5,2),(0,1,7,6),(1,2,8,7),(3,9,10,4),(4,10,11,5),(2,5,11,8),(0,6,9,3)]); me.materials.append(mat); put('shell',link(D.objects.new('g',me)))
    me=D.meshes.new('w'); e=.45; me.from_pydata([(x0+.9,y+e,z),(x1-.9,y+e,z),(m,y+e,z+h-.42)],[],[(0,1,2)]); me.materials.append(wall); put('shell',link(D.objects.new('w',me)))
    sl=math.atan2(h,(x1-x0)/2); n=int((x1-x0)/2/.34)
    for s in (-1,1):
        for k in range(1,n): a=k/n; B('props',(.05,l,.05),(m+s*(x1-x0)/2*a,y+l/2,z+h*(1-a)+t+.02),cotto,0,(0,s*sl,0))
gable(yy(3),ll(3),-5.8,7.2,RT,2.9,cotto,bianco); La('props',[(0,0),(.62,0),(.62,.03),(0,.03)],warm2,(.7,yy(3)+.42,RT+1.25),40,(math.radians(90),0,0)); B('shell',(2.4,ll(3)-.1,.03),(6.0,yy(3)+ll(3)/2,RT-.02),soff,0)
# 4 studio: a coloured tower with a round window
B('shell',(9.2,ll(4),.3),(.1,yy(4)+ll(4)/2,RT+.1),dark,0); B('shell',(8.6,8.2,5.2),(-.1,yy(4)+4.6,RT+2.7),rosa,0); La('props',[(0,0),(1.75,0),(1.75,.05),(0,.05)],warm2,(.6,yy(4)+.46,RT+3.0),64,(math.radians(90),0,0)); La('props',[(1.75,-.03),(1.95,-.03),(1.95,.22),(1.75,.22)],bianco,(.6,yy(4)+.5,RT+3.0),64,(math.radians(90),0,0))
for k in range(4): B('props',(.06,1.0,2.6),(4.24,yy(4)+1.7+k*1.75,RT+3.0),warm2,0)
roof(yy(4),ll(4),RT,-5.4,7.0,.2)
# 5 workshop: saw-tooth roof, light from the front
roof(yy(5),ll(5),RT,-5.5,7.0,.2); n=4; s=ll(5)/n
for k in range(n):
    y=yy(5)+k*s; me=D.meshes.new('t'); a,b,z=-4.7,5.3,RT+.2; me.from_pydata([(a,y,z),(b,y,z),(a,y+s,z),(b,y+s,z),(a,y,z+2.2),(b,y,z+2.2)],[],[(0,1,5,4),(4,5,3,2),(1,3,5),(0,4,2)]); me.materials.append(blu); put('shell',link(D.objects.new('t',me))); B('props',(9.3,.05,1.65),(.3,y-.04,z+1.15),warm,0)
    for q in range(8): B('props',(.07,.08,1.75),(-4.35+q*9.3/7,y-.08,z+1.15),dark,0)
# 6 home: two white volumes and a roof garden
roof(yy(6),ll(6),RT,-5.6,7.2,.26,bianco); B('shell',(6.6,8.6,3.1),(-1.4,yy(6)+7.2,RT+1.8),bianco,0); B('shell',(8.6,9.6,.22),(-.8,yy(6)+7.2,RT+3.45),dark,0); B('props',(.05,6.4,2.2),(1.93,yy(6)+7.2,RT+1.6),warm2,0); B('props',(4.4,.05,2.0),(-1.2,yy(6)+2.87,RT+1.6),warm2,0)
for k in range(7): B('props',(.07,.06,2.2),(1.97,yy(6)+4+k*6.4/6,RT+1.6),dark,0)
# ---- coloured piers with the name of each business
NAMES=['RISTORANTE','BAR','NEGOZIO','BOTTEGA','STUDIO','LABORATORIO','CASA']; COL=[cotto,verde,sabbia,ocra,rosa,blu,bianco]
for i in range(7):
    y=(Y0[i]-T/2) if i else -.22; x1=7.05
    B('shell',(x1-W-.08,.42 if i else .5,RT-.02),((x1+W+.08)/2,y,RT/2),COL[i],0)
    nm=NAMES[i]; sz=min(.92,3.35/(len(nm)*.62)); word(nm,sz,(5.85+sz*.36,y-.27,.36),(math.radians(90),math.radians(-90),0),let if i!=6 else dark,.02,1.04,'LEFT')
    B('props',(.5,.10,.05),(5.85,y-.45,RT-.05),warm2,0)
B('shell',(x1-W-.08,.42,RT-.02),((x1+W+.08)/2,92.8-T/2,RT/2),bianco,0)
# awnings
def awning(ya,yb,m1,m2):
    n=round((yb-ya)/.45); a=math.radians(17)
    for k in range(n): B('props',(2.5,(yb-ya)/n,.03),(8.35,ya+(k+.5)*(yb-ya)/n,3.25),m1 if k%2 else m2,0,(0,a,0)); B('props',(.03,(yb-ya)/n,.24),(9.54,ya+(k+.5)*(yb-ya)/n,2.78),m1 if k%2 else m2,0)
cream=pbr('cream',(.78,.72,.60),.9)
awning(Y0[1]+.8,Y0[1]+9.2,verde,cream); awning(Y0[3]+.8,Y0[3]+9.2,cotto,cream)
# ---- life on the quay
def lamp_post(x,y,h=3.3): La('props',[(0,0),(.09,0),(.045,.12),(.035,h),(0,h)],dark,(x,y,0),12); La('props',[(.17*math.sin(math.radians(a)),.17-.17*math.cos(math.radians(a))) for a in range(0,181,18)],bulb,(x,y,h),20); point(x,y,h-.25,60,(1,.72,.42),.12)
def festoon(a,b,sag=.55,n=11):
    p=[tuple(a[k]+(b[k]-a[k])*q/n-(sag*4*(q/n)*(1-q/n) if k==2 else 0) for k in range(3)) for q in range(n+1)]; tube('props',p[::1],.009,dark,0)
    for q in p[1:-1]: La('props',[(.055*math.sin(math.radians(a)),-.11+.055-.055*math.cos(math.radians(a))) for a in range(0,181,30)],bulb,q,8)
for y in (1.5,4.2,6.9,9.6): festoon((7.2,y,RT),(10.0,y+.6,3.2)); La('props',[(0,0),(.05,0),(.045,3.25),(0,3.25)],slat,(10.0,y+.6,-.1),8)
def umbrella(x,y,m): La('props',[(0,2.72),(1.35,2.28),(1.36,2.25),(0,2.62)],m,(x,y,0),8); La('props',[(0,0),(.26,0),(.26,.06),(.024,.08),(.024,2.7),(0,2.7)],dark,(x,y,0),10); point(x,y,2.1,26,(1,.72,.45),.1)
def cafe(x,y):
    La('props',[(0,.72),(.36,.72),(.36,.75),(0,.75)],bianco,(x,y,0),20); La('props',[(.2,0),(.2,.02),(.025,.04),(.025,.72),(0,.72)],dark,(x,y,0),10)
    for a in (R(0,1),R(2.6,3.6)): La('props',[(0,.44),(.19,.44),(.19,.48),(0,.48)],cotto,(x+.62*math.cos(a),y+.62*math.sin(a),0),14); La('props',[(.15,0),(.15,.015),(.02,.03),(.02,.44)],dark,(x+.62*math.cos(a),y+.62*math.sin(a),0),8)
for x,y in ((8.8,2.6),(8.8,6.0),(8.8,9.2)): umbrella(x,y,cream); cafe(x,y)
for y in (13.2,15.4,17.6,19.8): cafe(9.2,y)
for k in range(7):  # crates of citrus in front of the food shop
    y=Y0[3]+1.6+k*1.05; B('props',(.62,.9,.34),(7.6,y,.62),slat,0,(0,.3,0)); 
    for q in range(16): La('props',[(.075*math.sin(math.radians(a)),.075-.075*math.cos(math.radians(a))) for a in range(0,181,36)],(ocra,cotto,verde)[k%3],(7.6+R(-.24,.24),y+R(-.36,.36),.76+R(0,.05)),8)
    B('props',(.5,.8,.45),(7.55,y,.22),dark,0)
straw=noise_mat('straw',(.42,.31,.16),(.62,.48,.27),(1,1,1),40,.95,.5,.01); cloth=pbr('cloth',(.86,.83,.76),.9)
def parasol(x,y,m,z): La('props',[(0,2.62),(.5,2.42),(1.15,2.02),(1.45,1.80),(1.40,1.80),(0,2.50)],m,(x,y,z),14); La('props',[(0,0),(.04,0),(.035,2.6),(0,2.6)],slat,(x,y,z-.1),8)
def lounger(x,y,r,z): 
    M=Matrix.Translation((x,y,z))@Matrix.Rotation(r,4,'Z')
    for sz,p,a in (((.66,1.35,.07),(0,-.25,.32),0),((.66,.72,.07),(0,.70,.50),.62)): b=box('l',sz,(0,0,0),cloth,.02); b.matrix_world=M@Matrix.Translation(p)@Matrix.Rotation(a,4,'X'); put('props',b)
    for u in (-.27,.27):
        for v in (-.8,.45): b=box('g',(.05,.05,.32),(0,0,0),slat,0); b.matrix_world=M@Matrix.Translation((u,v,.15)); put('props',b)
for k,(x,y) in enumerate(((13.8,-18.5),(14.6,-8.0),(14.2,14.5),(15.0,27.0),(14.0,53.0),(14.8,66.0))):
    z=ground(x,y); parasol(x,y,(straw,cream,straw,cotto,straw,cream)[k],z); lounger(x-.95,y-.2,-1.25,z); lounger(x+.95,y+.3,-1.25,ground(x+.95,y))
LEAF=[]   # position, normal
def crown(c,rx,rz,n,sz,seed,flat=.0):
    g=np.random.default_rng(seed); d=g.normal(size=(n,3)); d/=np.linalg.norm(d,axis=1,keepdims=True); d[:,2]=np.abs(d[:,2])*(1-flat)-flat*.25*np.abs(d[:,2]); r=g.uniform(.72,1,size=(n,1)); lump=1+.16*np.sin(d[:,:1]*7+seed)*np.cos(d[:,1:2]*6); p=d*r*lump*np.array([rx,rx,rz])+np.array(c)
    a=g.normal(size=(n,3)); a/=np.linalg.norm(a,axis=1,keepdims=True); b=np.cross(a,d+.3*g.normal(size=(n,3))); b/=np.linalg.norm(b,axis=1,keepdims=True)+1e-6; s=1.28*sz*g.uniform(.6,1.3,size=(n,1)); q=np.stack([p-a*s,p+b*s*.45,p+a*s,p-b*s*.45],1); nn=d*.8+.2*np.array([0,0,1]); nn/=np.linalg.norm(nn,axis=1,keepdims=True); LEAF.append((q,np.repeat(nn[:,None],4,1)))
def trunk(pts,r): 
    for a,b,k in zip(pts,pts[1:],range(9)):
        d=Vector(b)-Vector(a); o=lathe('tr',[(0,0),(r*(1-.12*k),0),(r*(1-.12*(k+1)),d.length*1.03),(0,d.length*1.03)],granito,9); o.matrix_world=Matrix.Translation(a)@d.to_track_quat('Z','Y').to_matrix().to_4x4(); put('props',o)
def pine(x,y,h,r,sd,z=.4):
    g=random.Random(sd); lx,ly=g.uniform(-1.2,1.2),g.uniform(-1,1); top=(x+lx,y+ly,z+h); mid=(x+lx*.25,y+ly*.35,z+h*.55); trunk([(x,y,z-.8),mid,(x+lx*.7,y+ly*.7,z+h*.82)],.26)
    for k in range(6): a=k*1.05+g.random(); e=(top[0]+math.cos(a)*r*.62,top[1]+math.sin(a)*r*.62,top[2]+g.uniform(-.3,.3)); trunk([(x+lx*.6,y+ly*.6,z+h*.76),e],.10); crown(e,r*.52,r*.26,330,.36,sd*10+k,.25)
    crown((top[0],top[1],top[2]+.35),r*.72,r*.34,520,.38,sd*10+8,.2)
for k,(x,y,h,r) in enumerate(((-14.0,30,8.6,3.7),(-13.0,66,9.6,4.0),(-13.5,92,8.6,3.6))): pine(x,y,h,r,k+3,ground(x,y))
bark=noise_mat('bark',(.27,.20,.14),(.44,.34,.24),(1,1,9),3,.95,.5,.01)
def palm(x,y,h,lean,az,sd,sz=1.0):
    g=random.Random(sd); z=ground(x,y)-.25; P=[]
    for k in range(9): t=k/8; P.append(Vector((x+math.cos(az)*lean*t**1.7,y+math.sin(az)*lean*t**1.7,z+h*t)))
    for a,b,k in zip(P,P[1:],range(9)):
        d=b-a; r0=(.19-.075*k/8)*sz*(1.45 if k==0 else 1); r1=(.19-.075*(k+1)/8)*sz; o=lathe('pt',[(0,0),(r0,0),(r1*1.12,d.length*.96),(r1,d.length*1.02),(0,d.length*1.02)],bark,10); o.matrix_world=Matrix.Translation(a)@d.to_track_quat('Z','Y').to_matrix().to_4x4(); put('props',o)
    top=P[-1]; Q=[];NQ=[]; nf=19
    for f in range(nf):
        a=f*2.39996+g.uniform(-.15,.15); up=1.15-1.75*(f/nf)+g.uniform(-.1,.1); L_=sz*g.uniform(2.7,3.5); dr=g.uniform(1.5,2.1); c=Vector((math.cos(a),math.sin(a),0)); side=Vector((-c.y,c.x,0)); prev=None; n=17
        for k in range(n+1):
            t=k/n; ang=up-dr*t*t; 
            if prev is None: p=top.copy(); prev=p; pd=(c*math.cos(ang)+Vector((0,0,math.sin(ang)))); continue
            d=c*math.cos(ang)+Vector((0,0,math.sin(ang))); q=prev+d*(L_/n); nn=(side.cross(d)); nn=nn if nn.z>0 else -nn
            w=.030*sz*(1-t*.6); Q.append([prev-side*w,prev+side*w,q+side*w*.9,q-side*w*.9]); NQ.append(nn)
            if t>.1:
                ln=sz*(.78*math.sin(math.pi*min(1,.12+t*.93))**.7+.05)
                for s_ in (-1,1):
                    dv=(side*s_*.86+d*.42-Vector((0,0,1))*(.26+.34*t)).normalized(); bw=d*(.050*sz); e=q+dv*ln; Q.append([q-bw,q+bw,e+d*.012,e-d*.012]); m_=(nn*.8+side*s_*.45).normalized(); NQ.append(m_)
            prev=q
    q=np.array([[list(v) for v in k] for k in Q]); n_=np.repeat(np.array([list(v) for v in NQ])[:,None],4,1); LEAF.append((q,n_))
    for k in range(5): a=k*1.26; La('props',[(.10*math.sin(math.radians(v)),.10-.10*math.cos(math.radians(v))) for v in range(0,181,45)],bark,(top.x+math.cos(a)*.17,top.y+math.sin(a)*.17,top.z-.32),8)
PALMS=((-7.4,-19.5,8.2,1.5,2.6,1.1),(-9.6,-15.0,10.4,1.9,2.2,1.15),(-7.6,-9.5,7.2,1.1,3.3,1.0),(-10.8,-5.0,9.4,1.6,2.9,1.1),(-8.4,3,8.4,1.4,2.7,1),(-11.5,12,10.8,1.8,3.0,1.15),(-8.6,21,7.6,1.2,3.4,1),(-10.2,41,9.8,1.7,2.8,1.1),(-8.8,52,8.0,1.3,3.1,1),(-11,78,10.2,1.7,2.9,1.1),(-8.4,104,8.6,1.5,2.3,1.05),(-5.0,109,7.4,1.3,2.0,1),(12.4,-13.2,8.8,1.9,-.5,1.1),(14.6,-3.5,7.4,1.6,-.3,1),(12.6,10.8,9.4,1.8,.2,1.1),(15.0,21.5,7.8,1.7,-.2,1),(12.9,33.5,9.0,1.6,.3,1.05),(14.2,46,7.6,1.6,0,1),(12.8,60,9.2,1.7,.2,1.1),(14.0,75,8.2,1.6,-.1,1),(12.4,89,9.0,1.8,.4,1.05),(10.5,107,8.8,1.9,.9,1.1),(7.0,111.5,7.0,1.4,1.2,.95))
for k,(x,y,h,l,a,z_) in enumerate(PALMS): palm(x,y,h,l,a,300+k,z_)
def olive(x,y,h,r,sd,z=0): La('props',[(0,0),(.36,0),(.44,.5),(.42,.54),(0,.50)],bianco,(x,y,z),20); trunk([(x,y,z+.45),(x+.08,y,z+h*.62),(x+.02,y+.05,z+h*.8)],.055); crown((x,y,z+h),r,r*.82,420,.13,sd)
for k,(x,y) in enumerate(((-4.4,F-5.4),(7.7,-12.6),(7.9,12.2),(7.9,38.0),(7.9,50.6),(7.9,62.2),(7.9,73.6))): olive(x,y,2.2,.85,50+k)
for x,y in ((3.8,yy(6)+1.6),(3.6,yy(6)+14)): crown((x,y,RT+1.1),.9,.7,300,.14,int(70+x*10))
# granite and shrubs on the land side
def rock(x,y,z,s,sd,mat=granito,sub=3):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1); g=random.Random(sd); from mathutils import noise as N; o=Vector((g.random()*50,g.random()*50,0))
    for v in bm.verts: k=1+.42*N.noise(v.co*1.1+o)+.16*N.noise(v.co*2.6+o); v.co=Vector((v.co.x*s[0]*k,v.co.y*s[1]*k,v.co.z*s[2]*k))
    me=D.meshes.new('r'); bm.to_mesh(me); bm.free(); me.materials.append(mat); o=link(D.objects.new('r',me)); o.location=(x,y,z); put('shell',o)
    for p in me.polygons: p.use_smooth=True
for k in range(46):
    y=R(-30,112); side=-1 if k%3 else 1; x=None
    for q in range(60):
        x=side*R(6 if side<0 else 13,24); 
        if -.6<shore(x,y)<(5.0 if side<0 else 1.6): break
    z=ground(x,y); w=R(.5,1.7) if side<0 else R(.3,.8); rock(x,y,z,(w*R(.8,1.3),w*R(.8,1.3),w*R(.55,.95)),100+k,granito,3)
for x,y,w in ((-12.5,-25,2.3),(-10.2,-28.5,1.5),(-14.2,-20.5,2.0),(13.5,-30,1.3),(15.0,-27.4,.8),(-16.5,2,2.4),(-17,24,2.0),(-15.5,58,2.5),(-14,100,2.2),(11.5,116,1.7),(-3,119,1.6)): rock(x,y,ground(x,y)+.1,(w*1.15,w,w*.8),int(700+x*7+y),granito,4)
for k in range(58): y=R(-16,108); x=R(-15.5,-6.6); s_=R(.45,1.15); shore(x,y)>3 and crown((x,y,ground(x,y)+s_*.25),s_,s_*.75,120,.15,200+k)
for k in range(12): y=R(-24,104); x=R(11.6,13.2); s_=R(.3,.6); crown((x,y,ground(x,y)+.1),s_,s_*.8,70,.12,400+k)
# ---- boats
def boat(x,y,l,w,rot,c1,c2,mast=0):
    N=22; M=9; bm=bmesh.new(); g=[]; Mx=Matrix.Translation((x,y,-.75))@Matrix.Rotation(rot,4,'Z')
    for i in range(N+1):
        t=i/N*2-1; bw=w/2*max(0,1-abs(t)**2.6)**.62; sh=.62+.34*t*t+.16*max(0,t); row=[]
        for j in range(M+1): a=j/M*math.pi; row.append(bm.verts.new((math.cos(a)*bw*(.86+.14*abs(math.cos(a))),t*l/2,sh-math.sin(a)**.7*(sh+.22))))
        g.append(row)
    for i in range(N):
        for j in range(M): bm.faces.new([g[i][j],g[i][j+1],g[i+1][j+1],g[i+1][j]])
    me=D.meshes.new('b'); bm.to_mesh(me); bm.free(); me.materials.append(c1); o=link(D.objects.new('b',me)); o.matrix_world=Mx; put('props',o)
    for p in me.polygons: p.use_smooth=True
    for s in (0,M): pts=[Mx@g_ for g_ in [Vector((math.cos(s/M*math.pi)*w/2*max(0,1-abs(i/N*2-1)**2.6)**.62,(i/N*2-1)*l/2,.64+.34*(i/N*2-1)**2+.16*max(0,i/N*2-1))) for i in range(0,N+1,2)]]; tube('props',[tuple(p) for p in pts],.045,c2,1)
    for t in (-.45,0,.4): b=box('s',(w*.86*(1-abs(t)**2.6)**.62,.28,.05),(0,0,0),slat,0); b.matrix_world=Mx@Matrix.Translation((0,t*l/2,.46)); put('props',b)
    if mast:
        b=lathe('m',[(0,0),(.075,0),(.04,mast),(0,mast)],bianco,10); b.matrix_world=Mx@Matrix.Translation((0,l*.06,.2)); put('props',b); b=lathe('bm',[(0,0),(.15,.1),(.17,l*.2),(.10,l*.42),(0,l*.43)],cream,12); b.matrix_world=Mx@Matrix.Translation((0,l*.04,1.55))@Matrix.Rotation(math.radians(92),4,'X'); put('props',b)
        top=Mx@Vector((0,l*.06,mast)); 
        for e in (Vector((0,l/2,1.0)),Vector((0,-l/2,.95)),Vector((w*.45,l*.05,.7)),Vector((-w*.45,l*.05,.7))): tube('props',[tuple(top),tuple((top+(Mx@e))/2),tuple(Mx@e)],.011,dark,0)
boat(25.5,-12,4.8,1.7,.35,cotto,cream); boat(27.5,14,5.2,1.8,-.25,bianco,verde); boat(33,40,8.6,2.7,.2,bianco,slat,10.5); boat(-20.5,-33,4.8,1.7,.9,blu,cream)
b0=len(G[(8,'props')]); boat(17.6,-24.0,4.6,1.65,1.15,verde,cream)
for o in G[(8,'props')][b0:]: o.matrix_world=Matrix.Translation((17.6,-24,-.30))@Matrix.Rotation(.20,4,'Y')@Matrix.Translation((-17.6,24,.30))@Matrix.Translation((0,0,.30))@o.matrix_world
# ---- light of the evening
def dusk(k=1.0):
    t=nodes(S.world); t.nodes.clear(); bg=t.nodes.new('ShaderNodeBackground'); ou=t.nodes.new('ShaderNodeOutputWorld'); t.links.new(bg.outputs[0],ou.inputs[0]); co=t.nodes.new('ShaderNodeTexCoord'); sp=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(co.outputs['Generated'],sp.inputs[0]); r=ramp(t,sp.outputs[2],[(0,(.80,.80,.76)),(.12,(.62,.74,.86)),(.40,(.30,.50,.80)),(1,(.13,.28,.58))]); t.links.new(r.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=1.05*k
    su=D.lights.new('s','SUN'); su.energy=5.6*k; su.angle=.012; su.color=(1,.86,.66); so=link(D.objects.new('s',su)); so.rotation_euler=Vector((-.60,.56,-.52)).to_track_quat('-Z','Y').to_euler()
    for i in range(7): y=Y0[i]+LEN[i]/2; area((W+.25,y,2.2),(W+5,y,.6),3.2,LEN[i]*5,(1,.82,.62),LEN[i]-.6)

# lights are drawn by the browser as plain glowing shapes, with a halo at these points
HALO=[]
def split_glow():
    for (r,k),os_ in list(G.items()):
        for o in list(os_):
            m=o.data.materials[0].name if o.data and o.data.materials else ''
            g='glowa' if m in('bulb','let','letd') else 'glowb' if m in('warm','warm2') else None
            if g:
                os_.remove(o); G.setdefault((r,g),[]).append(o); bpy.context.view_layer.update()
                if m=='bulb': c=o.matrix_world@(sum((Vector(b) for b in o.bound_box),Vector())/8); HALO.append([round(c.x,2),round(c.z,2),round(-c.y,2),2.6 if c.z>12 else .62 if max(o.dimensions)<.2 else 1.9])
