"""The MediaBay hall: room 9, in front of the restaurant (y from -14.4 to -0.4), taller than the others."""
exec(open('/home/claude/work/hall/big.py').read())
HF=-14.4; HL=14.0; HH=5.2; DOOR=3.3
def hallroom():
    cur[0]=9; m=HF+HL/2; dk=pbr('dk',(.03,.034,.038),.5)
    slab=noise_mat('slab',(.42,.36,.29),(.60,.53,.44),(.8,.8,5),2.0,.5,.12,.002)
    B('shell',(.3,HL+.4,HH),(-W-.15,m,HH/2),plast,0); B('ceil',(2*W+1.2,HL+.4,.35),(.1,m,HH+.175),plast,0); B('floor',(2*W+.3,HL+.4,.3),(0,m,-.15),floorm,0)
    # front wall and the wall towards the first room
    for y,mt,d in ((HF-.1,slab,DOOR),(-.43,plast,2.9)):
        for x0,x1,z0,z1 in ((-W,-1.0,0,HH),(2.2,W,0,HH),(-1.0,2.2,d,HH)): B('shell',(x1-x0,.2 if y<-5 else .03,z1-z0),((x0+x1)/2,y,(z0+z1)/2),mt,0)
    n=6
    for k in range(n+1): B('props',(.07,.055,HH),(W,HF+.1+k*(HL-.2)/n,HH/2),blk,0)
    for z in (.04,3.45,HH-.05): B('props',(.07,HL,.08),(W,m,z),blk,0)
    B('shell',(.9,HL,.08),(W+.62,m,-.06),deck,0)
    # left wall: walnut, with the name in light
    B('props',(.04,9.4,HH-.02),(-W+.02,HF+7.6,HH/2),waln,0)
    for k in range(58): B('props',(.05,.07,HH-.02),(-W+.06,HF+2.98+k*.162,HH/2),walY if k%9==0 else waln,0)
    text('props','MediaBay',1.02,(-W+.16,HF+7.6,3.35),(math.radians(90),0,math.radians(90)),sign,.03)
    B('props',(.03,9.2,.03),(-W+.12,HF+7.6,HH-.12),slot,0)
    # desk: one block of stone, a walnut top, light under the edge
    B('props',(.78,4.2,1.0),(-3.1,HF+8.0,.52),slab,.03,(0,0,0),3); B('props',(.94,4.4,.06),(-3.1,HF+8.0,1.06),walY,.012,(0,0,0),3); B('props',(.02,4.0,.02),(-2.70,HF+8.0,.03),slot,0)
    B('props',(.42,.06,.30),(-3.15,HF+9.2,1.27),dk,.006,(math.radians(0),0,math.radians(68))); B('props',(.16,.16,.02),(-3.15,HF+9.2,1.10),dk,0)
    La('props',[(0,0),(.09,0),(.11,.1),(.075,.24),(.05,.30),(.055,.31),(.04,.31),(0,.26)],pbr('vs',(.42,.13,.06),.4),(-3.05,HF+6.55,1.09),32)
    g2=noise_mat('st',(.07,.12,.06),(.14,.21,.10),(1,1,1),5,.6,0); rn=random.Random(4)
    for k in range(11): a=rn.uniform(0,6.28); r=rn.uniform(.10,.30); tube('props',[(-3.05,HF+6.55,1.36),(-3.05+math.cos(a)*r*.4,HF+6.55+math.sin(a)*r*.4,1.62),(-3.05+math.cos(a)*r,HF+6.55+math.sin(a)*r,1.78+rn.uniform(0,.22))],.006,g2,1); [B('props',(.055,.012,.09),(-3.05+math.cos(a)*r*t,HF+6.55+math.sin(a)*r*t,1.36+.5*t),g2,0,(rn.uniform(-1,1),rn.uniform(-1,1),a)) for t in (.5,.65,.8,.95)]
    # model of the harbour on a plinth
    X,Yy=2.95,HF+8.9; B('props',(1.0,3.0,.80),(X,Yy,.40),wht,.012); B('props',(1.06,3.06,.03),(X,Yy,.815),dk,0); B('props',(.92,2.9,.012),(X,Yy,.835),pbr('wat',(.05,.12,.15),.15),0)
    cs=[(.42,.13,.06),(.05,.13,.10),(.48,.36,.2),(.50,.24,.06),(.42,.20,.14),(.05,.11,.17),(.70,.66,.58)]
    B('props',(.42,2.6,.02),(X+.02,Yy,.85),oak,0)
    for k in range(7): h=(.10,.13,.20,.12,.26,.12,.17)[k]; B('props',(.22,.30,h),(X-.05,Yy-1.12+k*.36,.86+h/2),pbr(f'mc{k}',cs[k],.7),.002)
    for k in range(5): La('props',[(0,.10),(.07,.12),(.075,.14),(0,.17)],g2,(X-.33,Yy-1+k*.5,.84),12); tube('props',[(X-.33,Yy-1+k*.5,.84),(X-.33,Yy-1+k*.5,.9),(X-.33,Yy-1+k*.5,.95)],.005,waln,1)
    La('props',[(0,0),(.03,0),(.018,.34),(.028,.345),(.0,.38)],wht,(X+.27,Yy+1.32,.84),16)
    # places to sit, near the water
    fab=noise_mat('fab',(.30,.115,.06),(.40,.17,.09),(1,1,1),60,.95,.1,.002); fab2=noise_mat('fab2',(.42,.39,.33),(.55,.51,.44),(1,1,1),60,.95,.1,.002)
    for x,y,r,f in ((3.5,HF+2.6,-2.0,fab),(3.4,HF+4.9,-1.2,fab2)):
        for part,s,p in (('a',(.80,.78,.24),(0,0,.32)),('b',(.80,.20,.50),(0,.34,.56)),('c',(.14,.66,.22),(-.36,-.02,.50)),('d',(.14,.66,.22),(.36,-.02,.50))):
            q=Matrix.Rotation(r+math.pi/2,4,'Z')@Vector(p); B('props',s,(x+q.x,y+q.y,q.z),f,.07,(0,0,r+math.pi/2),4)
        for a in (.8,2.3,3.9,5.4): La('props',[(0,0),(.012,0),(.018,.22),(0,.22)],waln,(x+.36*math.cos(a+r),y+.36*math.sin(a+r),0),8)
    La('props',[(0,.36),(.34,.36),(.34,.385),(0,.385)],slab,(3.0,HF+3.75,0),36); La('props',[(0,0),(.2,0),(.2,.015),(.03,.03),(.03,.36),(0,.36)],dk,(3.0,HF+3.75,0),20)
    B('props',(2.6,3.9,.014),(3.0,HF+3.75,.008),noise_mat('rug',(.50,.45,.37),(.62,.57,.48),(1,1,1),90,1,.1,.002),0)
    # rings of light
    for x,y,r,z in ((-.6,HF+5.6,1.05,3.75),(.7,HF+9.0,.78,4.05),(1.5,HF+4.2,.60,4.2)):
        o=La('props',[(r-.03,-.02),(r+.03,-.02),(r+.03,.02),(r-.03,.02),(r-.03,-.02)],glob,(x,y,z),72)
        for a in (0,2.09,4.19): tube('props',[(x+r*math.cos(a),y+r*math.sin(a),z),(x+r*.5*math.cos(a),y+r*.5*math.sin(a),(z+HH)/2),(x,y,HH)],.0035,blk,1)
        point(x,y,z-.25,58*r,(1,.80,.58),r*.7)
    # directory of the rooms, next to the passage
    B('props',(1.34,.05,2.24),(3.42,-.50,1.62),dk,.004)
    # tall plant
    La('props',[(0,0),(.27,0),(.34,.52),(.32,.55),(.30,.50),(0,.50)],slab,(-3.85,HF+1.4,0),36); lf=noise_mat('lf',(.05,.10,.045),(.11,.19,.085),(1,1,1),6,.55,0); rn=random.Random(9)
    for k in range(26):
        a=rn.uniform(0,6.28); l=rn.uniform(.9,1.75); t=rn.uniform(.25,.75); bm=bmesh.new(); vs=[]
        for j in range(9): s=j/8; w=.075*math.sin(math.pi*min(1,s*.9+.06)); r=.04+t*s**1.5; z=.5+l*s-.35*t*s*s; c=(math.cos(a),math.sin(a)); vs.append((bm.verts.new((c[0]*r-c[1]*w,c[1]*r+c[0]*w,z)),bm.verts.new((c[0]*r+c[1]*w,c[1]*r-c[0]*w,z))))
        for j in range(8): bm.faces.new([vs[j][0],vs[j][1],vs[j+1][1],vs[j+1][0]])
        me=D.meshes.new('lf'); bm.to_mesh(me); me.materials.append(lf); o=link(D.objects.new('lf',me)); o.location=(-3.85,HF+1.4,0); put('props',o)
    # light
    area((0,m,HH-.03),(0,m,0),2.4,330,(1,.86,.70),HL-3); spot((-1.6,HF+5.4,HH-.1),(-3.1,HF+8,1.0),190,1.0,(1,.84,.66)); spot((-1.9,HF+7.6,HH-.1),(-4.5,HF+7.6,2.9),160,1.5,(1,.84,.66)); spot((2.0,HF+8.9,HH-.1),(2.95,HF+8.9,.9),150,.8); spot((1.2,HF+2.0,HH-.1),(3.2,HF+3.8,.3),120,1.0,(1,.84,.66)); spot((2.6,-2.6,HH-.1),(3.42,-.5,1.6),70,.9)
    # neighbours: what stands beyond the passage
    cur[0]=99; B('dummy',(2*W,6,.3),(0,2.6,-.15),floorm,0); B('dummy',(2*W,6,.3),(0,2.6,3.95),plast,0); B('dummy',(.3,6,3.8),(-W-.15,2.6,1.9),waln,0); area((0,2.8,3.7),(0,2.8,0),1.2,140,(1,.87,.72),4)
exec(fn('text'))
