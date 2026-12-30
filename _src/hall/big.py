import re
SRC=open('/home/claude/work/hall/build.py').read()
def sec(a,b): i=SRC.index('# ---- '+a); return SRC[i:SRC.index('# ---- '+b,i)]
def fn(name): m=re.search(r'^def '+name+r'\(.*?(?=^\S)',SRC,re.S|re.M); return m.group(0)
exec(SRC[:SRC.index('# ---- outside')])
LEN={0:11.,1:10.,2:17.,3:10.,4:12.,5:11.,6:19.}; Y0={0:0.,1:11.4,2:21.8,3:39.2,4:49.6,5:62.,6:73.4,7:92.8}
def y0(i): return Y0[i]
def shell2(i,left,ceil=plast,strips=(-2.7,2.6)):
    global L; L=LEN[i]; y=y0(i); m=y+L/2; B('shell',(.3,L+T,H),(-W-.15,m,H/2),left,0); B('ceil',(2*W+1.6,L+T,.35),(.25,m,H+.175),ceil,0); B('floor',(2*W+.3,L+T,.3),(0,m,-.15),floorm,0)
    for x in strips: B('ceil',(.09,L-1.6,.012),(x,m,H-.004),slot,0)
    n=round(L/2.2)
    for k in range(n+1): B('props',(.07,.055,H),(W,y+.1+k*(L-.2)/n,H/2),blk,.003)
    for z in (.04,H-.05): B('props',(.07,L,.09),(W,m,z),blk,.003)
    B('shell',(.9,L+T,.08),(W+.62,m,-.06),deck,.003)
exec(fn('table')) ; exec(fn('spot'))
def light(i,e,xs=(-2.7,2.6)):
    for x in xs: area((x,y0(i)+LEN[i]/2,H-.03),(x,y0(i)+LEN[i]/2,0),.1,e,(1,.87,.72),LEN[i]-1.8)
def point(x,y,z,e,c=(1,.76,.5),r=.07): l=D.lights.new('p','POINT'); l.energy=e; l.color=c; l.shadow_soft_size=r; o=link(D.objects.new('p',l)); o.location=(x,y,z)
def globe(x,y,z,r=.085,e=11): La('props',[(r*math.sin(math.radians(a)),r-r*math.cos(math.radians(a))) for a in range(0,181,12)],glob,(x,y,z),36); tube('props',[(x,y,z+2*r),(x,y,z+2*r+.3),(x,y,H)],.004,blk,1); point(x,y,z-.1,e)
def dome(x,y,z,m,e=34): La('props',[(.012,0),(.03,.0),(.19,-.13),(.205,-.19),(.20,-.19),(.185,-.135),(.02,-.01)],m,(x,y,z),48); La('props',[(.05*math.sin(math.radians(a)),-.02-.05+.05*math.cos(math.radians(a))) for a in range(0,181,18)],glob,(x,y,z-.05),24); tube('props',[(x,y,z),(x,y,z+.5),(x,y,H)],.004,blk,1); spot((x,y,z-.2),(x,y,0),e,2.0,(1,.74,.48))
def picture(x0,y,z,w,h): B('props',(.03,w+.05,h+.05),(x0,y,z),blk,.002)
wine=pbr('nap',(.70,.67,.60),.9); plate=pbr('plate',(.78,.77,.73),.25); green=noise_mat('gr',(.035,.075,.062),(.06,.12,.095),(1,1,1),3,.3,.05)
def tiles(c1,c2,w,h,gap=.0022,name='tile'):
    m=pbr(name,c1,.16); t=m.node_tree; b=t.nodes['Principled BSDF']; g=t.nodes.new('ShaderNodeNewGeometry'); sp=t.nodes.new('ShaderNodeSeparateXYZ'); cb=t.nodes.new('ShaderNodeCombineXYZ'); t.links.new(g.outputs['Position'],sp.inputs[0]); t.links.new(sp.outputs[1],cb.inputs[0]); t.links.new(sp.outputs[2],cb.inputs[1]); br=t.nodes.new('ShaderNodeTexBrick'); br.offset=0; br.inputs['Scale'].default_value=1; br.inputs['Brick Width'].default_value=w; br.inputs['Row Height'].default_value=h; br.inputs['Mortar Size'].default_value=gap; br.inputs['Color1'].default_value=(*c1,1); br.inputs['Color2'].default_value=(*c2,1); br.inputs['Mortar'].default_value=(.12,.13,.12,1); t.links.new(cb.outputs[0],br.inputs['Vector']); t.links.new(br.outputs['Color'],b.inputs['Base Color']); return m

def bar():
    cur[0]=1; Y=y0(1); cross(Y-T/2,plast); shell2(1,plast); light(1,95)
    B('props',(.03,8.0,1.55),(-W+.015,Y+5.0,1.95),tiles((.035,.115,.092),(.055,.165,.13),.10,.10),0)
    terr=noise_mat('terr',(.50,.46,.40),(.72,.68,.61),(1,1,1),38,.35,0)
    B('props',(.70,5.4,1.02),(-2.75,Y+5.2,.51),green,.01); B('props',(.86,5.6,.055),(-2.75,Y+5.2,1.05),terr,.012,(0,0,0),3)
    for k in range(66): B('props',(.022,.055,.94),(-2.395,Y+2.57+k*.081,.50),green,.006)
    B('props',(.60,6.4,.90),(-4.18,Y+5.2,.45),walY,.004); B('props',(.64,6.5,.04),(-4.18,Y+5.2,.92),terr,.004)
    # espresso machine
    mx,my=-4.12,Y+4.1; B('metal',(.46,.92,.30),(mx,my,1.17),chrome,.03,(0,0,0),5); B('props',(.50,.98,.05),(mx,my,.985),blk,.008); B('props',(.40,.90,.035),(mx,my,1.335),blk,.006)
    for y in (-.25,.25): La('metal',[(0,0),(.042,0),(.045,.02),(.045,.07),(0,.07)],chrome,(mx+.27,my+y,1.10),28); tube('props',[(mx+.29,my+y,1.105),(mx+.38,my+y,1.10),(mx+.45,my+y,1.09)],.013,blk)
    for k in range(18): La('props',[(0,0),(.024,0),(.038,.05),(.036,.05),(.022,.006),(0,.006)],plate,(mx-.13+(k%3)*.10,my-.36+(k//3)*.145,1.355),22)
    La('props',[(0,0),(.09,0),(.09,.20),(.06,.24),(.06,.28),(.085,.42),(.09,.43),(0,.43)],blk,(-4.12,Y+3.15,.94),32)
    for z in (1.62,2.05): 
        B('props',(.24,3.6,.03),(-4.32,Y+6.4,z),oak,.003); B('props',(.016,3.6,.01),(-4.21,Y+6.4,z-.02),slot,0); y=Y+4.75
        while y<Y+8.1: 
            if random.random()<.55: bottle(-4.32,y,z+.015,random.choice([pbr('g%d'%i,c,.12) for i,c in enumerate([(.02,.06,.035),(.12,.045,.015),(.30,.20,.08),(.32,.33,.30)])]),random.uniform(.24,.32),random.uniform(.032,.04))
            else: La('props',[(0,0),(.028,0),(.036,.07),(.036,.11),(.034,.11),(.03,.01),(0,.008)],plate,(-4.32,y,z+.015),22)
            y+=random.uniform(.10,.17)
    # pastry case
    cy=Y+3.55; B('props',(.52,1.3,.03),(-2.75,cy,1.095),oak,.004); B('props',(.50,1.28,.012),(-2.75,cy,1.27),wht,.002); crust=noise_mat('cr',(.42,.20,.06),(.66,.38,.14),(1,1,1),55,.55,.4,.002)
    for lv,z in enumerate((1.112,1.278)):
        for k in range(7):
            for x in (-.13,.10):
                px,py=-2.75+x,cy-.54+k*.18; pts=[(px+math.cos(a)*.052,py+math.sin(a)*.052,z+.026) for a in (.2,1.1,2.0,2.9)]
                if (k+lv)%3: 
                    cu=D.curves.new('cr','CURVE'); cu.dimensions='3D'; sp=cu.splines.new('BEZIER'); sp.bezier_points.add(3); cu.bevel_depth=.026; cu.bevel_resolution=4; cu.use_fill_caps=True
                    for q,p,rr in zip(sp.bezier_points,pts,(.35,1.05,1.05,.35)): q.co=p; q.radius=rr; q.handle_left_type=q.handle_right_type='AUTO'
                    cu.materials.append(crust); put('props',link(D.objects.new('cr',cu)))
                else: La('props',[(0,0),(.045,0),(.058,.02),(.05,.045),(.02,.058),(0,.06)],crust,(px,py,z),26)
    for a in ((.005,1.3,.36,-2.49,cy),(.005,1.3,.36,-3.01,cy),(.52,.005,.36,-2.75,cy-.65),(.52,.005,.36,-2.75,cy+.65)): B('glass',a[:3],(a[3],a[4],1.29),glassm,0)
    B('glass',(.52,1.3,.006),(-2.75,cy,1.47),glassm,0); point(-2.75,cy,1.6,4)
    for k in range(4):
        x,y=-1.95,Y+4.7+k*.86; La('props',[(0,.70),(.17,.70),(.185,.715),(.185,.735),(.17,.75),(0,.752)],pbr('st',(.36,.13,.06),.6),(x,y,0),40); La('props',[(0,0),(.20,0),(.20,.012),(.03,.03),(.024,.05),(.024,.70),(0,.70)],blk,(x,y,0),32); tube('props',[(x+.15*math.cos(a),y+.15*math.sin(a),.26) for a in (0,1.57,3.14,4.71)],.008,blk,2,True)
    for k in range(5): globe(-2.75,Y+3.0+k*1.1,2.32,.085,10)
    for x,y in ((3.0,2.4),(3.0,5.0),(3.0,7.6)):
        La('props',[(0,.70),(.30,.70),(.31,.712),(.31,.728),(0,.735)],terr,(x,Y+y,0),48); La('props',[(0,0),(.20,0),(.20,.012),(.03,.03),(.026,.70),(0,.70)],blk,(x,Y+y,0),32)
        for s in (-1,1): chair((x,Y+y+s*.62,0),0 if s>0 else math.pi,walY if False else oakz,pbr('st2',(.36,.13,.06),.7))
        La('props',[(0,0),(.058,0),(.06,.006),(0,.008)],plate,(x-.08,Y+y,.735),26); La('props',[(0,0),(.024,0),(.038,.05),(.036,.05),(.022,.006),(0,.006)],plate,(x-.08,Y+y,.742),24); B('props',(.10,.004,.14),(x+.12,Y+y+.02,.805),wht,.001,(0,0,.4))
    B('props',(2.56,.05,1.50),(-2.95,y0(2)-T-.03,1.72),blk,.006)

def shop():
    global Y
    s=sec('2 shop','3 workshop'); s=s.replace("cur[0]=1; Y=y0(1); cross(Y-T/2,plast); shell(1,plast,None)","cur[0]=2; Y=y0(2); cross(Y-T/2,plast); shell2(2,plast)"); s=s.replace("bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); me.materials.append(m)","bm.normal_update(); [f.normal_flip() for i_,f in enumerate(list(bm.faces)) if (f.normal.y>0)!=(i_%2==1)]; bm.to_mesh(me); me.materials.append(m)"); exec(s,globals()); light(2,165)
    spot((-2.4,Y+2.9,3.7),(-4.1,Y+2.9,1.0),120,1.3); spot((-2.4,Y+7.9,3.7),(-4.2,Y+8,1.2),120,1.2); spot((1.8,Y+4.7,3.7),(2.75,Y+4.7,.6),80,.8)
    lin=noise_mat('lin',(.55,.49,.40),(.68,.62,.52),(1,1,1),60,.95,.3,.002); cur_=noise_mat('curt',(.20,.12,.075),(.28,.17,.11),(1,1,1),40,.95,.2,.002)
    # fitting rooms: curtains on a rail
    tube('metal',[(-3.05,Y+10.75,2.45),(-3.05,Y+12.6,2.45),(-3.05,Y+14.45,2.45)],.014,brass)
    for k in range(4): B('shell',(1.45,.08,2.6),(-3.78,Y+10.75+k*1.233,1.3),plast,0)
    for k in range(3):
        a=Y+10.82+k*1.233; w=.80 if k!=1 else 1.12; bm=bmesh.new(); N=70; vs=[]
        for j in range(9):
            for n in range(N+1): u=n/N; vs.append(bm.verts.new((-3.05+.045*math.sin(u*w*46+j*.05)*(1-.15*j/8),a+u*w,2.42-j/8*2.38)))
        for j in range(8):
            for n in range(N): q=j*(N+1)+n; bm.faces.new([vs[q],vs[q+1],vs[q+N+2],vs[q+N+1]])
        bm.normal_update(); [f.normal_flip() for f in bm.faces if f.normal.x<0]; me=D.meshes.new('cu'); bm.to_mesh(me); me.materials.append(cur_)
        for p in me.polygons: p.use_smooth=True
        put('props',link(D.objects.new('cu',me)))
    B('props',(.05,.86,2.06),(-2.98,Y+10.2,1.05),oakz,.004,(0,0,math.radians(0))); B('metal',(.01,.76,1.96),(-2.95,Y+10.2,1.05),chrome,0)
    # dressed dummies
    def dummy(x,y,m,h=1.0,r=0):
        pr=[(0,.86),(.10,.86),(.165,.90),(.178,.97),(.150,1.08),(.138,1.16),(.165,1.28),(.182,1.36),(.165,1.45),(.095,1.505),(.052,1.53),(.050,1.60),(.0,1.605)]; o=lathe('d',pr,m,48); o.scale=(1.0,.66,1.0); o.location=(x,y,0); o.rotation_euler=(0,0,r); put('props',o); La('props',[(0,0),(.17,0),(.17,.015),(.016,.03),(.016,.88),(0,.88)],blk,(x,y,0),32); La('props',[(0,1.605),(.035,1.605),(.03,1.635),(0,1.64)],oak,(x,y,0),24)
        sk=[(.182,.98),(.21,.80),(.27,.52),(.30,.42),(.298,.42),(.20,.80)]; v=[];f=[];S_=84
        for i in range(S_):
            a=2*math.pi*i/S_
            for q,(rr,z) in enumerate(sk[:4]): k=1+.045*math.sin(a*14)*q/3; v.append((math.cos(a)*rr*k,math.sin(a)*rr*k*.72,z*h))
        for i in range(S_):
            for q in range(3): f.append((i*4+q+1,((i+1)%S_)*4+q+1,((i+1)%S_)*4+q,i*4+q))
        me=D.meshes.new('sk'); me.from_pydata(v,[],f); me.materials.append(m); o=link(D.objects.new('sk',me)); o.location=(x,y,0); o.rotation_euler=(0,0,r); put('props',o)
        for p in me.polygons: p.use_smooth=True
    B('props',(1.5,3.0,.14),(2.9,Y+11.9,.07),oak,.006); 
    for (x,y,c) in ((2.75,11.0,(.30,.33,.31)),(3.1,11.9,(.62,.56,.46)),(2.75,12.8,(.42,.20,.11))): dummy(x,Y+y,noise_mat('dr',c,tuple(v*1.2 for v in c),(1,1,1),70,.95,.3,.0015),1,random.uniform(-.4,.4))
    # shoes on wall shelves, till
    for z in (.9,1.35,1.8):
        B('props',(.30,1.75,.03),(-4.33,Y+15.75,z),oak,.003); B('props',(.014,1.75,.01),(-4.2,Y+15.75,z-.02),slot,0)
        for k in range(5):
            for s in (0,.11):
                y=Y+15.05+k*.35+s-.05; m=leath[(k+int(z*10))%3]; o=B('props',(.25,.085,.05),(-4.31,y,z+.04),m,.02,(0,0,0),4); La('props',[(0,0),(.040,0),(.043,.05),(.038,.052),(.034,.01),(0,.01)],m,(-4.37,y,z+.055),20)
    B('props',(.75,2.1,.98),(-2.3,Y+15.7,.49),lime_,.006); B('props',(.80,2.15,.04),(-2.3,Y+15.7,1.0),oak,.004); bag(-2.3,Y+15.0,1.02,leath[1],1.2,.4)
    spot((-1.0,Y+12.6,3.7),(-3.1,Y+12.6,1.2),130,1.2); spot((1.4,Y+11.9,3.7),(2.9,Y+11.9,1.0),150,1.0); spot((-2.4,Y+15.7,3.7),(-4.2,Y+15.7,1.3),90,1.0)

def bottega():
    cur[0]=3; Y=y0(3); brick=noise_mat('calce',(.62,.53,.42),(.76,.68,.57),(1,1,1),2.2,.95,.45,.008); cross(Y-T/2,brick); shell2(3,brick,plast,()); 
    for k in range(9): B('ceil',(2*W,.15,.20),(0,Y+.7+k*1.08,H-.10),oakx,.006)
    for x in (-2.2,1.6): area((x,Y+5,H-.25),(x,Y+5,0),.3,95,(1,.82,.62),8)
    rust=woodm('rust',(.22,.125,.065),(.38,.235,.13),'y')
    for z in (.32,.82,1.32,1.82,2.32): B('props',(.40,6.6,.045),(-4.27,Y+4.9,z),rust,.005); B('props',(.016,6.5,.01),(-4.09,Y+4.9,z-.028),slot,0) if z>.5 else None
    for y in (1.6,3.8,6.0,8.2): B('props',(.40,.055,2.4),(-4.27,Y+y,1.2),oakz,.004)
    honey=pbr('hon',(.62,.28,.035),.12); hon2=pbr('ho2',(.30,.095,.02),.12); lid=pbr('lid',(.55,.42,.22),.35); lab=pbr('lab',(.80,.77,.70),.8); oil=pbr('oil',(.10,.13,.02),.1); tom=pbr('tom',(.38,.045,.02),.2); rind=noise_mat('rind',(.46,.32,.15),(.62,.47,.26),(1,1,1),30,.8,.4,.003); cer=[pbr('c%d'%i,c,.3) for i,c in enumerate([(.70,.67,.60),(.10,.18,.22),(.38,.16,.08),(.28,.33,.25)])]
    def jar(x,y,z,m,s=1): La('props',[(0,0),(.034*s,0),(.038*s,.006*s),(.038*s,.075*s),(.030*s,.088*s),(0,.088*s)],m,(x,y,z),26); La('props',[(0,.086*s),(.033*s,.086*s),(.033*s,.104*s),(0,.105*s)],lid,(x,y,z),24); La('props',[(.0385*s,.018*s),(.0388*s,.02*s),(.0388*s,.062*s),(.0385*s,.064*s)],lab,(x,y,z),26)
    for z,ms in ((.845,(honey,hon2,honey)),(1.345,(tom,honey,hon2))):
        y=Y+1.75
        while y<Y+3.7: jar(-4.2,y,z,ms[int(y*1.6)%3],1.25); jar(-4.34,y+.03,z,ms[int(y*1.6)%3],1.25); y+=.115
    for z in (1.845,1.345,.845):
        y=Y+3.98
        while y<Y+5.9: bottle(-4.25,y,z,oil if z>1 else pbr('vin',(.05,.01,.015),.1),.29,.034); La('props',[(.0345,.05),(.0348,.052),(.0348,.12),(.0345,.122)],lab,(-4.25,y,z),20); y+=.125
    for z,n in ((.345,3),(.845,4),(1.345,4)):
        for k in range(n):
            y=Y+6.35+k*(1.7/n); r=.13 if z<.5 else .105
            for h in range(2 if k%2 else 1): La('props',[(0,0),(r*.95,0),(r,.012),(r,.078),(r*.95,.09),(0,.09)],rind,(-4.27,y,z+h*.092),36)
    for z in (1.845,2.345):
        for k in range(7): c=cer[(k*3+int(z*2))%4]; La('props',[(0,0),(.05,0),(.085,.05),(.09,.12),(.06,.19),(.045,.22),(.05,.235),(.045,.235),(.04,.22),(0,.2)] if k%2 else [(0,0),(.05,0),(.12,.045),(.13,.075),(.125,.075),(.05,.012),(0,.01)],c,(-4.27,Y+(1.95 if z>2 else 6.3)+k*(.27),z),36)
    for y in (1.95,2.6,3.2): B('props',(.36,.50,.24),(-4.25,Y+y,.11),rust,.004)
    bread=noise_mat('br',(.36,.17,.06),(.60,.36,.17),(1,1,1),26,.8,.5,.004)
    for x,y,n in ((2.9,2.6,6),(3.0,3.7,5)):
        La('props',[(0,0),(.26,0),(.34,.20),(.355,.21),(.33,.20),(.25,.02),(0,.02)],noise_mat('bask',(.30,.18,.08),(.46,.30,.15),(1,1,14),30,.8,.6,.006),(x,Y+y,.76),48)
        for k in range(n): a=k*6.28/n; o=La('props',[(0,0),(.07,.004),(.10,.04),(.08,.085),(0,.105)],bread,(x+.15*math.cos(a),Y+y+.15*math.sin(a),.82+.03*(k%2)),28)
    B('props',(1.1,3.2,.07),(3.0,Y+3.4,.725),oak,.006)
    for x in (2.6,3.4):
        for y in (2.0,4.8): B('props',(.09,.09,.69),(x,Y+y,.345),oakz,.004)
    for y,r in ((6.5,.34),(7.4,.34)): 
        La('props',[(0,0),(r*.84,0),(r*.98,.24),(r,.42),(r*.98,.60),(r*.84,.84),(0,.84)],walY if False else rust,(3.2,Y+y,0),40)
        for z in (.12,.30,.54,.72): q=r*(.92 if z in(.12,.72) else 1.0); La('metal',[(q+.004,0),(q+.009,.0),(q+.009,.045),(q+.004,.045)],chrome,(3.2,Y+y,z-.02),40)
    for k in range(3): La('props',[(0,0),(.105,0),(.11,.012),(.11,.08),(.105,.092),(0,.092)],rind,(3.2,Y+6.5,.84+k*.094),40)
    # tasting table, in front of the shelves
    B('props',(1.0,2.3,.075),(-1.95,Y+5.6,.80),oak,.008)
    for x in (-2.3,-1.6):
        for y in (4.7,6.5): B('props',(.085,.085,.76),(x,Y+y,.38),oakz,.004)
    for k,(x,y) in enumerate(((-2.05,4.72),(-1.9,4.88),(-2.18,4.92),(-1.72,4.76))): jar(x,Y+y,.838,(honey,hon2,honey,hon2)[k],1.7)
    B('props',(.26,.42,.022),(-1.85,Y+6.35,.848),walY,.006); La('props',[(0,0),(.095,0),(.10,.01),(.10,.07),(.095,.08),(0,.08)],rind,(-1.86,Y+6.30,.86),40); B('props',(.02,.26,.012),(-1.68,Y+6.35,.866),oak,.003)
    B('props',(.10,.22,.012),(-2.02,Y+5.55,.845),blk,.003); B('props',(.018,.10,.20),(-2.05,Y+5.55,.94),blk,.004); B('props',(.030,.80,.52),(-2.02,Y+5.55,1.24),blk,.006,(0,math.radians(-7),0))
    for y in (4.7,6.4): dome(-1.95,Y+y,2.35,pbr('dm',(.30,.115,.05),.5),30)
    for y in (2.7,4.3): dome(3.0,Y+y,2.35,pbr('dm',(.30,.115,.05),.5),30)
    spot((-1.8,Y+5,3.4),(-4.2,Y+5,1.3),160,1.6); 

def studio_():
    cur[0]=4; Y=y0(4); cross(Y-T/2,plast); shell2(4,plast); light(4,130)
    B('props',(1.55,3.7,.05),(-2.0,Y+6.2,.75),wht,.006); 
    for y in (4.75,7.65): B('props',(1.3,.05,.73),(-2.0,Y+y,.365),oakz,.004)
    B('props',(.24,.30,.012),(-2.35,Y+6.9,.782),blk,.004); B('props',(.03,.06,.24),(-2.40,Y+6.9,.90),blk,.004); B('props',(.028,1.02,.62),(-2.36,Y+6.9,1.24),blk,.008); B('props',(.14,.42,.014),(-1.90,Y+6.9,.784),wht,.004); B('props',(.10,.06,.024),(-1.86,Y+7.24,.788),wht,.010,(0,0,0),4)
    base=pbr('packw',(.72,.72,.72),.75)
    B('packbox',(.26,.26,.36),(-1.88,Y+5.35,.957),base,.0025,(0,0,math.radians(24))); B('packbox',(.17,.17,.22),(-1.60,Y+5.02,.887),base,.002,(0,0,math.radians(8))); B('packbox',(.34,.22,.075),(-2.22,Y+5.0,.815),base,.002,(0,0,math.radians(33)))
    cols=[(.56,.17,.07),(.06,.17,.16),(.68,.50,.22),(.62,.58,.50),(.10,.12,.20),(.40,.42,.30),(.66,.36,.28)]
    for k,c in enumerate(cols): B('props',(.05,.17,.0016),(-1.52+.0,Y+5.85+.0,.778+k*.0018),pbr('sw',c,.6),0,(0,0,math.radians(-52+k*15)))
    for k in range(3): B('props',(.297,.21,.0012),(-1.72+k*.05,Y+6.18+k*.02,.777+k*.0014),wht,0,(0,0,math.radians(8*k-6)))
    La('props',[(0,0),(.038,0),(.038,.10),(.035,.10),(.035,.006),(0,.006)],conc,(-2.45,Y+6.1,.775),28)
    for k in range(6): a=k*1.05; tube('props',[(-2.45,Y+6.1,.79),(-2.45+.015*math.cos(a),Y+6.1+.015*math.sin(a),.87),(-2.45+.032*math.cos(a),Y+6.1+.032*math.sin(a),.955)],.0036,pbr('pn',cols[k%7],.5),1)
    chair((-1.0,Y+6.7,0),-math.pi/2+.2,oakz,pbr('s3',(.10,.13,.16),.8)); chair((-1.0,Y+5.4,0),-math.pi/2-.25,oakz,pbr('s3',(.10,.13,.16),.8))
    for k,y in enumerate((3.3,4.95,6.6)): picture(-W+.02,Y+y,1.78,1.12,1.58)
    # long model shelf and 3D printer by the window
    B('props',(.55,6.4,.05),(3.75,Y+6.2,.86),oak,.005)
    for y in (3.2,5.2,7.2,9.2): B('props',(.5,.05,.84),(3.75,Y+y,.42),oakz,.004)
    clay=pbr('clay',(.70,.66,.59),.85); P=[[(0,0),(.05,0),(.085,.07),(.07,.16),(.032,.21),(.035,.25),(0,.25)],[(0,0),(.07,0),(.075,.02),(.02,.05),(.018,.20),(.09,.27),(.10,.33),(0,.34)],[(0,0),(.045,0),(.05,.18),(.022,.22),(.022,.29),(0,.29)],[(0,0),(.10,0),(.105,.05),(.08,.09),(0,.10)],[(0,0),(.06,0),(.095,.09),(.095,.20),(.085,.20),(.08,.09),(0,.02)]]
    for k in range(9): La('props',P[k%5],clay if k%3 else pbr('m2',cols[(k*2)%7],.6),(3.72+.05*(k%2),Y+3.4+k*.36,.885),40)
    px,py=3.72,Y+7.7
    for a in (-.23,.23):
        for b in (-.23,.23): B('props',(.03,.03,.52),(px+a,py+b,1.145),blk,.003)
    B('props',(.50,.50,.05),(px,py,.91),blk,.006); B('props',(.50,.50,.03),(px,py,1.40),blk,.006); B('props',(.36,.36,.012),(px,py,.965),chrome if False else conc,.002); B('metal',(.46,.012,.012),(px,py,1.17),chrome,0); B('props',(.06,.05,.08),(px+.02,py,1.165),pbr('hd',(.56,.17,.07),.5),.006); La('props',P[0],pbr('pr',(.56,.17,.07),.55),(px,py,.972),56)
    for k in range(4): La('props',[(.02,0),(.09,0),(.09,.012),(.06,.012),(.06,.055),(.09,.055),(.09,.067),(.02,.067)],pbr('sp',cols[k],.5),(3.72,Y+8.4+k*.0,.885+k*.069),32)
    B('props',(.9,1.9,.42),(1.9,Y+9.9,.21),noise_mat('ott',(.36,.20,.12),(.46,.27,.17),(1,1,1),80,.95,.4,.003),.10,(0,0,0),6)
    for x,y in ((-2.0,5.2),(-2.0,7.0)): dome(x,Y+y,2.45,wht,34)
    spot((-1.6,Y+4.9,3.7),(-4.4,Y+4.9,1.8),190,1.3); spot((-.6,Y+4.2,3.6),(-1.9,Y+5.25,.9),110,.7); spot((1.6,Y+6,3.7),(3.75,Y+6,1.0),130,1.5)
    B('props',(2.56,.05,1.50),(-2.95,y0(5)-T-.03,1.72),blk,.006)

def home():
    global Y
    s=sec('4 homes','terrace'); s=s.replace("cur[0]=3; Y=y0(3); cross(Y-T/2,trav); shell(3,trav,None)","cur[0]=6; Y=y0(6); cross(Y-T/2,trav); shell2(6,trav)"); s=re.sub(r"^B\('props',\(2\.56,\.05,1\.50\),\(SW\[0\].*$","",s,flags=re.M); exec(s,globals()); light(6,185)
    pw=Y+9.6; B('shell',(3.3,.18,H),(-2.85,pw+.09,H/2),waln,0); B('props',(2.56,.05,1.50),(-2.95,pw-.03,1.72),blk,.006)
    # kitchen
    fr=pbr('fronts',(.72,.72,.72),.55); a,b=Y+10.0,Y+14.6
    for k in range(4): B('fronts',(.02,.72,2.36),(-3.86,a+.40+k*.0+ (k*.0),1.30),fr,.003) if k<1 else None
    B('props',(.60,.76,2.44),(-4.18,a+.40,1.22),wht,.003); 
    for k in range(5): B('fronts',(.02,.735,.70),(-3.86,a+1.18+k*.75,.47),fr,.003); B('metal',(.012,.20,.012),(-3.84,a+1.18+k*.75,.74),brass,0)
    B('metal',(.012,.012,.5),(-3.84,a+.12,1.25),brass,0)
    B('props',(.58,3.80,.80),(-4.18,a+2.68,.44),wht,.002); st=stone('travertino'); B('props',(.64,3.84,.04),(-4.17,a+2.68,.875),trav,.004); B('props',(.02,3.84,.62),(-4.47,a+2.68,1.20),trav,.002)
    B('props',(.30,3.8,.04),(-4.33,a+2.68,1.62),oak,.003); B('props',(.014,3.8,.01),(-4.2,a+2.68,1.595),slot,0)
    for k in range(13): La('props',[(0,0),(.04,0),(.07,.045),(.072,.075),(.068,.075),(.04,.01),(0,.008)] if k%3 else [(0,0),(.045,0),(.05,.12),(.03,.15),(0,.15)],plate if k%2 else conc,(-4.33,a+.95+k*.29,1.642),26)
    tube('metal',[(-4.36,a+2.9,.895),(-4.36,a+2.9,1.18),(-4.28,a+2.9,1.24),(-4.18,a+2.9,1.20),(-4.17,a+2.9,1.14)],.012,brass); B('props',(.40,.56,.012),(-4.15,a+1.7,.900),blk,.003)
    B('fronts',(1.0,2.3,.84),(-2.05,a+2.55,.44),fr,.004); B('props',(1.14,2.5,.045),(-2.05,a+2.55,.885),trav,.006); La('props',[(0,0),(.08,0),(.17,.07),(.18,.10),(.17,.10),(.08,.012),(0,.01)],conc,(-2.1,a+2.0,.908),44)
    for k in range(5): La('props',[(.036*math.sin(math.radians(q)),.036-.036*math.cos(math.radians(q))) for q in range(0,181,20)],pbr('lem',(.68,.46,.05),.5),(-2.1+.07*math.cos(k*1.26),a+2.0+.07*math.sin(k*1.26),.935),20)
    for y in (1.8,2.6,3.4): La('props',[(0,.62),(.16,.62),(.175,.635),(.17,.66),(0,.665)],oak,(-1.2,a+y,0),36); La('props',[(0,0),(.17,0),(.17,.012),(.022,.03),(.020,.62),(0,.62)],blk,(-1.2,a+y,0),28)
    for y in (2.0,3.1): globe(-2.05,a+y,1.95,.12,16)
    # dining
    dx,dy=2.75,Y+13.0; B('props',(1.05,2.5,.045),(dx,dy,.735),oak,.014,(0,0,0),4)
    for s in (-1,1): B('props',(.70,.07,.71),(dx,dy+s*.85,.355),oakz,.006)
    for sx,r in ((-1,math.pi/2),(1,-math.pi/2)):
        for y in (-.75,0,.75): chair((dx+sx*.78,dy+y,0),r,oakz,fabs if False else pbr('s4',(.42,.38,.31),.9))
    La('props',[(0,0),(.06,0),(.10,.09),(.085,.20),(.035,.26),(.04,.29),(0,.27)],conc,(dx,dy,.758),40)
    for k in range(9): q=random.uniform(0,6.28); tube('props',[(dx,dy,1.02),(dx+math.cos(q)*.05,dy+math.sin(q)*.05,1.2),(dx+math.cos(q)*.17,dy+math.sin(q)*.17,1.32+random.uniform(0,.14))],.0026,pbr('stem',(.16,.21,.10),.8),1); La('props',[(0,0),(.018,.012),(.022,.03),(0,.05)],pbr('fl',(.66,.52,.38),.9),(dx+math.cos(q)*.17,dy+math.sin(q)*.17,1.33+random.uniform(0,.1)),10)
    La('props',[(.02,0),(.05,.0),(.36,-.16),(.38,-.22),(.37,-.22),(.34,-.16),(.03,-.012)],wht,(dx,dy,2.05),64); La('props',[(.07*math.sin(math.radians(q)),-.03-.07+.07*math.cos(math.radians(q))) for q in range(0,181,15)],glob,(dx,dy,2.0),28); tube('props',[(dx,dy,2.05),(dx,dy,2.9),(dx,dy,H)],.004,blk,1); spot((dx,dy,1.78),(dx,dy,0),55,2.2,(1,.76,.5))
    # bedroom corner
    B('props',(.10,3.4,1.25),(-4.40,Y+17.0,.70),walY,.006)
    for k in range(28): B('props',(.03,.05,1.25),(-4.33,Y+15.36+k*.122,.70),waln,.006)
    lin=noise_mat('lino',(.70,.66,.59),(.80,.76,.69),(1,1,1),50,.95,.35,.004); du=noise_mat('duv',(.34,.36,.33),(.42,.44,.40),(1,1,1),50,.95,.4,.004)
    B('props',(2.15,1.86,.20),(-3.2,Y+17.0,.20),oak,.02); B('props',(2.08,1.78,.24),(-3.2,Y+17.0,.42),lin,.07,(0,0,0),6); B('props',(1.45,1.96,.13),(-2.86,Y+17.0,.545),du,.06,(0,0,0),6)
    for y in (16.55,17.45): B('props',(.42,.72,.17),(-4.0,Y+y,.62),lin,.08,(0,math.radians(-16),0),7)
    for y in (15.75,18.25): B('props',(.42,.42,.36),(-4.08,Y+y,.22),oakz,.006); La('props',[(0,0),(.05,0),(.05,.012),(.008,.02),(.008,.20),(0,.20)],brass if False else blk,(-4.1,Y+y,.40),24); La('props',[(.075,.18),(.11,.18),(.08,.33),(.076,.33),(.105,.183)],glob,(-4.1,Y+y,.40),36); point(-3.95,Y+y,.78,5)
    B('props',(2.4,3.0,.012),(-2.2,Y+17.0,.007),noise_mat('rug',(.50,.43,.34),(.62,.55,.45),(1,1,1),90,.98,.5,.003),.003)
    spot((-1.0,Y+4.2,3.7),(-1.95,Y+5.6,.9),120,.8); spot((-1.6,a+2.5,3.7),(-4.0,a+2.5,.9),150,1.4); spot((-1.4,Y+17,3.7),(-3.6,Y+17,.6),110,1.0)
    point(3.7,Y+8.1,1.56,26,(1,.74,.48),.06)
BUILD={1:bar,2:shop,3:bottega,4:studio_,6:home}
def dummies(i):
    for j in (i-1,i+1):
        a=Y0.get(j); 
        if a is None: continue
        l=LEN.get(j,11.); cur[0]=99; B('dummy',(.3,l+T,H),(-W-.15,a+l/2,H/2),plast,0); B('dummy',(2*W+1.6,l+T,.35),(.25,a+l/2,H+.175),plast,0); B('dummy',(2*W+.3,l+T,.3),(0,a+l/2,-.15),floorm,0); area((0,a+l/2,H-.03),(0,a+l/2,0),1.2,160,(1,.87,.72),l-2)
    cur[0]=99; e=y0(i)+LEN[i]+T/2; cross(e,plast)
    G.setdefault((99,'dummy'),[]).extend(G.pop((99,'shell'),[]))
def world_sun(): s=sec('light','light') if False else SRC[SRC.index('# ---- light'):SRC.index('for i in range(4):',SRC.index('# ---- light'))]; exec(s,globals())
