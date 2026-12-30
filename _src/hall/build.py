import sys; sys.path.insert(0,'/home/claude/work/render'); from kit import *
import bmesh, json
LOGO=open('/home/claude/mediabay/_src/logo.path').read().strip()
S=reset(); random.seed(5)
G={}   # (room, kind) -> objects ; kinds: shell floor props metal glass
cur=[0]
def put(kind,*os):
    for o in os: G.setdefault((cur[0],kind),[]).append(o)
    return os[0]
def B(kind,size,loc,mat,bev=.004,rot=(0,0,0),seg=2): return put(kind,box('b',size,loc,mat,bev,seg,rot))
def La(kind,prof,mat,loc=(0,0,0),seg=36,rot=(0,0,0)): o=lathe('l',prof,mat,seg); o.location=loc; o.rotation_euler=rot; return put(kind,o)
def tube(kind,pts,r,mat,res=3,cyc=False):
    cu=D.curves.new('c','CURVE'); cu.dimensions='3D'; sp=cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts)-1); sp.use_cyclic_u=cyc; cu.resolution_u=5
    for q,p in zip(sp.bezier_points,pts): q.co=p; q.handle_left_type=q.handle_right_type='AUTO'
    cu.bevel_depth=r; cu.bevel_resolution=res; cu.materials.append(mat); return put(kind,link(D.objects.new('c',cu)))
def noise_mat(name,c1,c2,scale=(1,1,1),k=3,rough=.8,bump=.1,dist=.003,distort=.4):
    m=pbr(name,c1,rough); t=m.node_tree; b=t.nodes['Principled BSDF']; g=t.nodes.new('ShaderNodeNewGeometry'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=scale; t.links.new(g.outputs['Position'],mp.inputs[0]); n=tex(t,'ShaderNodeTexNoise',Scale=k,Detail=10,Roughness=.62,Distortion=distort); t.links.new(mp.outputs[0],n.inputs['Vector']); r=ramp(t,n.outputs['Fac'],[(.32,c1),(.68,c2)]); t.links.new(r.outputs[0],b.inputs['Base Color'])
    if bump: bp=tex(t,'ShaderNodeBump',Strength=bump,Distance=dist); t.links.new(n.outputs['Fac'],bp.inputs['Height']); t.links.new(bp.outputs[0],b.inputs['Normal'])
    return m
def woodm(name,c1,c2,axis='y',k=2.2): s={'x':(1,14,14),'y':(14,1,14),'z':(14,14,1)}[axis]; return noise_mat(name,c1,c2,s,k,.5,.12,.001,.7)
plast=noise_mat('plast',(.66,.63,.58),(.73,.70,.65),(1,1,1),1.6,.92,.1,.004); lime_=noise_mat('limest',(.52,.48,.42),(.66,.62,.55),(1,1,2.5),1.8,.6,.12,.002); floorm=noise_mat('floor',(.38,.36,.33),(.49,.465,.43),(1,1,1),2.4,.35,0); conc=noise_mat('conc',(.30,.30,.295),(.40,.40,.39),(1,1,1),1.7,.85,.16,.004); trav=noise_mat('trav',(.60,.54,.46),(.74,.69,.61),(.9,.9,7),2.2,.6,.12,.002)
waln=woodm('waln',(.085,.042,.021),(.19,.10,.052),'z'); walY=woodm('walY',(.085,.042,.021),(.19,.10,.052),'y'); oak=woodm('oak',(.33,.205,.11),(.52,.35,.205),'y'); oakz=woodm('oakz',(.33,.205,.11),(.52,.35,.205),'z'); oakx=woodm('oakx',(.33,.205,.11),(.52,.35,.205),'x'); ply=woodm('ply',(.50,.36,.21),(.66,.50,.32),'x',1.5)
blk=pbr('blk',(.018,.019,.02),.5); wht=pbr('wht',(.80,.78,.74),.6); deck=woodm('deck',(.20,.145,.10),(.33,.25,.18),'x',2); chrome=pbr('chrome',(.75,.75,.75),.2,1); brass=pbr('brass',(.7,.48,.2),.25,1); glassm=pbr('glassm',(1,1,1),.02); glassm.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=1
def emi(name,c,k): m=D.materials.new(name); t=nodes(m); e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*c,1); e.inputs[1].default_value=k; t.links.new(e.outputs[0],t.nodes['Material Output'].inputs[0]); return m
slot=emi('slot',(1,.86,.70),13); glob=emi('glob',(1,.80,.58),7); scr=emi('scr',(.75,.85,.95),1.6); sign=emi('sign',(1,.93,.82),9)
W=4.5; H=3.8; L=11.; T=.4; OP=(-1.0,2.2,2.9)   # opening in the cross walls
def y0(i): return i*(L+T)
def cross(y,mat,i=None,full=False):
    a,b,h=OP
    for x0,x1,z0,z1 in ((-W-.3,a,0,H),(b,W,0,H),(a,b,h,H)): B('shell',(x1-x0,T,z1-z0),((x0+x1)/2,y,(z0+z1)/2),mat,0)
def shell(i,left,mat,ceil=plast):
    y=y0(i); m=y+L/2; B('shell',(.3,L+T,H),(-W-.15,m,H/2),left,0); B('ceil',(2*W+1.6,L+T,.35),(.25,m,H+.175),ceil,0)
    o=B('floor',(2*W+.3,L+T,.3),(0,m,-.15),floorm,0)
    for x in (-2.7,2.6): B('ceil',(.09,L-1.6,.012),(x,m,H-.004),slot,0)
    for k in range(6): B('props',(.07,.055,H),(W,y+.1+k*(L-.2)/5,H/2),blk,.003)
    for z in (.04,H-.05): B('props',(.07,L,.09),(W,m,z),blk,.003)
    B('shell',(.9,L+T,.08),(W+.62,m,-.06),deck,.003)

tintw=woodm('tintw',(.50,.50,.50),(.86,.86,.86),'z'); tintw.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.6
def chair(loc,rot,wood=oakz,seat=None,kind='props',sep=False):
    seat=seat or pbr('seat',(.075,.115,.105),.85); os=[]; M=Matrix.Translation(loc)@Matrix.Rotation(rot,4,'Z')
    def leg(a,b,r0,r1):
        d=Vector(b)-Vector(a); o=lathe('leg',[(0,0),(r0,0),(r1,d.length*.55),(r1*.86,d.length),(0,d.length)],wood,20); o.matrix_world=M@Matrix.Translation(a)@d.to_track_quat('Z','Y').to_matrix().to_4x4(); return o
    os+=[leg((x*.215,-.205,0),(x*.185,-.17,.435),.0115,.0185) for x in (-1,1)]+[leg((x*.205,.245,0),(x*.20,.205,.44),.0115,.0185) for x in (-1,1)]+[leg((x*.20,.205,.42),(x*.215,.262,.765),.0185,.0150) for x in (-1,1)]
    for y,w in ((-.172,.37),(.205,.40)): b=box('rail',(w,.02,.048),(0,0,0),wood,.006,3); b.matrix_world=M@Matrix.Translation((0,y,.405)); os.append(b)
    for x in (-1,1): b=box('rail',(.02,.375,.048),(0,0,0),wood,.006,3); b.matrix_world=M@Matrix.Translation((x*.192,.017,.405)); os.append(b)
    bm=bmesh.new(); N=28; K=8; me=D.meshes.new('back'); vs=[]
    for side in (0,1):
        for k in range(K+1):
            for n in range(N+1):
                u=n/N*2-1; v=k/K; y=.262+.012*v+(-.075*(1-u*u)*-1)*.9+side*.016*(1 if 0<k<K else .7); hh=.150*(1-.16*u*u); vs.append(bm.verts.new((u*.232,y,.665+(v-.5)*hh+.035)))
    q=(N+1)*(K+1)
    for k in range(K):
        for n in range(N):
            a=k*(N+1)+n; bm.faces.new([vs[a],vs[a+1],vs[a+N+2],vs[a+N+1]]); bm.faces.new([vs[q+a+N+1],vs[q+a+N+2],vs[q+a+1],vs[q+a]])
    for n in range(N):
        for k in (0,K): a=k*(N+1)+n; bm.faces.new([vs[a],vs[q+a],vs[q+a+1],vs[a+1]] if k==0 else [vs[a+1],vs[q+a+1],vs[q+a],vs[a]])
    for k in range(K):
        for n in (0,N): a=k*(N+1)+n; bm.faces.new([vs[a],vs[a+N+1],vs[q+a+N+1],vs[q+a]])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); 
    for p in me.polygons: p.use_smooth=True
    me.materials.append(wood); o=link(D.objects.new('back',me)); o.matrix_world=M; os.append(o)
    c=box('cushion',(.43,.42,.052),(0,0,0),seat,.022,5); c.matrix_world=M@Matrix.Translation((0,.008,.455)); 
    if sep: put('chairwood',*os); put('chairseat',c)
    else: put(kind,*os,c)
def bottle(x,y,z,c,h=.30,r=.037): La('props',[(0,0),(r,0),(r,h*.58),(r*.8,h*.68),(r*.36,h*.78),(r*.36,h*.98),(0,h)],c,(x,y,z),20)

# ---- outside: deck, facade, sign
cur[0]=0
B('deck',(11.5,7,.16),(0,-3.6,-.08),deck,.004)
for k in range(46): B('deck',(11.5,.006,.004),(0,-7+k*.15,.001),blk,0)
for k in range(3): B('props',(5,.42,.16),(.6,-7.2-k*.4,-.22-k*.16),lime_,.004)
B('shell',(2*W+2.4,2.6,.34),(.1,-1.3,H+.2),plast,.01); cross(-T/2,trav)
B('shell',(.3,2.4,H),(-W-.15,-1.4,H/2),trav,0)
def mark(kind,mat,loc,h,rot):
    bpy.ops.object.select_all(action='DESELECT'); f='/tmp/logo.svg'; open(f,'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="36 5 302 361"><path d="{LOGO}"/></svg>'); bpy.ops.import_curve.svg(filepath=f) if hasattr(bpy.ops.import_curve,'svg') else None
def text(kind,body,size,loc,rot,mat,ext=.02):
    cu=D.curves.new('t','FONT'); cu.body=body; cu.font=D.fonts.load('/home/claude/work/hall/logo.ttf'); cu.size=size; cu.extrude=ext; cu.align_x='CENTER'; cu.resolution_u=5; cu.space_character=.97; o=link(D.objects.new('t',cu)); o.location=loc; o.rotation_euler=rot; cu.materials.append(mat); return put(kind,o)
text('props','MediaBay',.52,(.6,-.45,3.17),(math.radians(90),0,0),sign)

# ---- 1 restaurant
shell(0,waln,None); 
for k in range(76): B('props',(.028,.06,2.5),(-W+.02,.35+k*.142,1.25),waln,.004) if not(24<=k<=58) else None
B('props',(.62,5,.98),(-3.35,6,.49),walY,.004); B('props',(.78,5.2,.05),(-3.35,6,1.005),trav,.006)
for k in range(60): B('props',(.022,.05,.93),(-3.03,3.56+k*.083,.47),waln,.004)
for z in (1.35,1.85,2.35):
    B('props',(.30,4.7,.035),(-4.33,6,z),walY,.003); B('props',(.02,4.7,.012),(-4.2,6,z-.022),slot,0)
cols=[pbr('g%d'%i,c,.12) for i,c in enumerate([(.02,.06,.035),(.09,.035,.012),(.30,.20,.08),(.015,.02,.025),(.32,.33,.30)])]
for z in (1.37,1.87,2.37):
    y=3.8
    while y<8.2: bottle(-4.33+random.uniform(-.04,.04),y,z,random.choice(cols),random.uniform(.24,.33),random.uniform(.032,.043)); y+=random.uniform(.10,.19)
wine=pbr('nap',(.70,.67,.60),.9); plate=pbr('plate',(.78,.77,.73),.25)
def table(x,y,r=.46):
    La('props',[(0,.70),(r-.02,.70),(r,.712),(r,.728),(r-.008,.738),(0,.738)],oak,(x,y,0),64); La('props',[(0,0),(.24,0),(.24,.012),(.04,.03),(.032,.06),(.032,.70),(0,.70)],blk,(x,y,0),40)
    for a in (0,180): 
        c,s=math.cos(math.radians(a+20)),math.sin(math.radians(a+20)); px,py=x+c*.27,y+s*.27
        La('props',[(0,.739),(.07,.739),(.125,.752),(.13,.756),(.12,.756),(.07,.745),(0,.744)],plate,(px,py,0),44); B('props',(.09,.16,.012),(px,py,.752),wine,.004,(0,0,math.radians(a+34)))
        La('glass',[(0,0),(.034,0),(.034,.002),(.004,.006),(.004,.085),(.02,.10),(.036,.13),(.034,.185),(.033,.185),(.035,.13),(.019,.102),(0,.09)],glassm,(x+c*.12-s*.17,y+s*.12+c*.17,.738),32)
        for sg in (-1,1): B('metal',(.012,.19,.003),(px-s*.165*sg,py+c*.165*sg,.741),chrome,.001,(0,0,math.radians(a+20-90)))
    La('props',[(0,.738),(.035,.738),(.04,.76),(.03,.80),(0,.80)],plast,(x,y,0),24)
    for q in range(7): a=random.uniform(0,6.28); tube('props',[(x,y,.79),(x+math.cos(a)*.03,y+math.sin(a)*.03,.88),(x+math.cos(a)*.085,y+math.sin(a)*.085,.93+random.uniform(0,.05))],.0022,pbr('stem',(.16,.21,.10),.8),1)
    chair((x+.02,y-.80,0),math.pi+random.uniform(-.15,.15)); chair((x-.02,y+.80,0),random.uniform(-.15,.15))
    La('props',[(.012,0),(.03,.0),(.19,-.13),(.205,-.19),(.20,-.19),(.185,-.135),(.02,-.01)],blk,(x,y,1.95),56); La('props',[(.058*math.sin(math.radians(a)),-.02-.058+.058*math.cos(math.radians(a))) for a in range(0,181,15)],glob,(x,y,1.90),24); tube('props',[(x,y,1.95),(x,y,2.9),(x,y,H)],.004,blk,1)
    l=D.lights.new('p','SPOT'); l.energy=34; l.color=(1,.74,.48); l.spot_size=2.0; l.spot_blend=.6; l.shadow_soft_size=.09; o=link(D.objects.new('p',l)); o.location=(x,y,1.76)
for x,y in ((2.75,2.6),(3.0,5.6),(2.75,8.7)): table(x,y)
for y in (4.2,6.0,7.8): 
    La('props',[(.072*math.sin(math.radians(a)),.072-.072*math.cos(math.radians(a))) for a in range(0,181,12)],glob,(-3.3,y,2.34),36); tube('props',[(-3.3,y,2.47),(-3.3,y,3),(-3.3,y,H)],.004,blk,1); l=D.lights.new('p','POINT'); l.energy=13; l.color=(1,.76,.5); l.shadow_soft_size=.08; o=link(D.objects.new('p',l)); o.location=(-3.3,y,2.25)
# tablet on the counter
B('props',(.11,.11,.012),(-3.22,4.02,1.036),blk,.003); B('props',(.02,.02,.11),(-3.22,4.02,1.09),blk,.003)
TR=(math.radians(74),0,math.radians(52)); B('props',(.235,.325,.010),(-3.205,4.00,1.27),blk,.004,TR,3)

# ---- 2 shop
cur[0]=1; Y=y0(1); cross(Y-T/2,plast); shell(1,plast,None)
rail=pbr('rail',(.55,.40,.2),.3,1); tube('metal',[(-4.02,Y+1.2,1.72),(-4.02,Y+2.8,1.72),(-4.02,Y+4.6,1.72)],.012,brass); 
for y in (1.2,4.6): tube('metal',[(-4.02,Y+y,1.72),(-4.25,Y+y,1.72),(-4.48,Y+y,1.72)],.012,brass)
fab=[(.62,.57,.48),(.30,.33,.31),(.055,.075,.085),(.42,.24,.15),(.70,.67,.60),(.16,.19,.16),(.47,.42,.35),(.09,.085,.08)]
def garment(y,c,ln):
    N,K=26,24; bm=bmesh.new(); m=noise_mat('fab',c,tuple(v*1.25 for v in c),(1,1,1),60,.95,.25,.0012); g=[]; ph=random.uniform(0,6); tw=random.uniform(-.25,.25)
    for side in (-1,1):
        for k in range(K+1):
            v=k/K
            for n in range(N+1):
                u=n/N*2-1; w=(.055+.175*min(1,v*7)**.6) if v<.16 else .228+.045*v; z=1.655-v*ln-(.085*abs(u)**1.2 if v<.3 else .085*abs(u)**1.2*max(0,1-(v-.3)*2.4)); th=(.012+.030*min(1,v*4))*(1-abs(u)**5)+.010*math.sin(u*9+ph)*v+.007*math.sin(u*17+ph*2)*v; g.append(bm.verts.new((-4.02+u*w+tw*.02*v,y+side*th+.012*math.sin(u*4+ph)*v,z)))
    q=(N+1)*(K+1)
    for k in range(K):
        for n in range(N): a=k*(N+1)+n; bm.faces.new([g[a],g[a+1],g[a+N+2],g[a+N+1]]); bm.faces.new([g[q+a+N+1],g[q+a+N+2],g[q+a+1],g[q+a]])
    me=D.meshes.new('gar'); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); me.materials.append(m)
    for p in me.polygons: p.use_smooth=True
    put('props',link(D.objects.new('gar',me))); tube('metal',[(-4.02,y,1.64),(-4.02,y,1.685),(-4.02+.018,y,1.715),(-4.02,y,1.735)],.0022,chrome,1)
yy=Y+1.42
for n in range(19): garment(yy,fab[(n*3)%8],random.choice((.72,.76,.98,1.05))); yy+=random.uniform(.13,.19)
B('props',(.42,3.6,.42),(-4.24,Y+2.9,.21),oak,.004)
for n in range(5): B('props',(.24,.32,.12),(-4.2,Y+1.6+n*.62,.48),[wht,trav,wht,pbr('bx',(.055,.11,.11),.7),wht][n],.003,(0,0,random.uniform(-.1,.1)))
for z in (.45,.95,1.45,1.95,2.45): B('props',(.40,3.1,.04),(-4.27,Y+8.0,z),oak,.003)
for y in (6.45,8.0,9.55): B('props',(.40,.04,2.5),(-4.27,Y+y,1.25),oakz,.003)
def knit(x,y,z,n):
    for k in range(n): c=random.choice(fab); B('props',(.29,.34,.052),(x+random.uniform(-.01,.01),y+random.uniform(-.008,.008),z+.028+k*.056),noise_mat('kn',c,tuple(v*1.2 for v in c),(1,1,1),90,.95,.3,.0015),.020,(0,0,random.uniform(-.03,.03)),4)
for z in (.47,.97,1.47): 
    for y in (6.85,7.45,8.45,9.05): knit(-4.25,Y+y,z,random.randint(3,6))
leath=[noise_mat('le%d'%i,c,tuple(v*1.3 for v in c),(1,1,1),30,.42,.12,.0008) for i,c in enumerate([(.22,.10,.045),(.03,.055,.055),(.50,.40,.28)])]
def bag(x,y,z,m,s=1,r=0,k='props'):
    o=B(k,(.13*s,.30*s,.22*s),(x,y,z+.11*s),m,.022*s,(0,0,r),4); R_=Matrix.Rotation(r,3,'Z'); pts=[Vector((0,-.085*s,.21*s)),Vector((0,-.075*s,.31*s)),Vector((0,0,.345*s)),Vector((0,.075*s,.31*s)),Vector((0,.085*s,.21*s))]; tube(k,[tuple(Vector((x,y,z))+R_@p) for p in pts],.0065*s,m)
for y,m in ((6.95,0),(7.5,2),(8.5,1),(9.1,0)): bag(-4.24,Y+y,1.97,leath[m],1,random.uniform(-.1,.1))
B('props',(.95,2.3,.62),(2.75,Y+4.7,.31),lime_,.006); bag(2.7,Y+4.0,.62,leath[0],1.35,.5); bag(2.85,Y+4.75,.62,leath[1],1.25,-.3); bag(2.7,Y+5.45,.62,leath[2],1.3,.25)
B('props',(.62,1.7,.40),(2.9,Y+8.4,.23),noise_mat('bou',(.62,.58,.50),(.74,.70,.62),(1,1,1),70,.95,.5,.004),.10,(0,0,0),6)
B('props',(1.06,.07,2.02),(-2.35,Y+8.75,1.06),blk,.006,(0,0,math.radians(24)))   # totem display
B('props',(1.2,.42,.05),(-2.35,Y+8.75,.025),blk,.006,(0,0,math.radians(24)))

# ---- 3 workshop
cur[0]=2; Y=y0(2); cross(Y-T/2,conc); shell(2,conc,None,conc)
La('props',[(0,0),(.98,0),(1.0,.02),(1.0,.20),(.985,.22),(0,.22)],ply,(-1.95,Y+6.3,0),96)
chair((-1.95,Y+6.3,.22),math.radians(-28),tintw,pbr('seatW',(.7,.7,.7),.85),sep=True)
B('props',(.85,2.7,.075),(3.0,Y+5.2,.87),oak,.006)
for x in (2.68,3.32):
    for y in (4.0,6.4): B('props',(.09,.09,.83),(x,Y+y,.415),oakz,.004)
B('props',(.62,2.5,.04),(3.0,Y+5.2,.25),oak,.003)
for n in range(4): B('props',(.03,.44,.05),(2.85+n*.06,Y+4.5+n*.03,.935),oak,.004,(0,0,.1*n))
for n in range(5): tube('props',[(3.1+.05*n,Y+5.6,.93),(3.1+.05*n,Y+5.8,.93),(3.1+.05*n,Y+6.05,.93)],.016,oak,3)
B('props',(.09,.24,.07),(2.8,Y+5.2,.945),oak,.01); B('metal',(.05,.20,.012),(2.8,Y+5.2,.912),chrome,.002); 
for n in range(9): B('props',(.035,random.uniform(.16,.26),random.uniform(2.1,2.9)),(-4.25+.045*(n%3),Y+1.2+n*.23,1.3),random.choice((oakz,waln,oakz,ply)),.003,(0,math.radians(-7),0))
B('props',(.05,3.2,1.5),(-4.46,Y+6.6,1.75),ply,.003)
for n in range(9): 
    y=Y+5.2+n*.35; z=1.95+.18*((n*7)%3)
    B('props',(.03,.035,.12),(-4.41,y,z),oakz,.008); B('metal',(.012,.03,.20),(-4.41,y,z-.16),chrome,.002)
for n in range(6): B('props',(.5,1.5,.045),(-4.1,Y+9.6,.12+n*.055),random.choice((oak,walY)),.003)
SW=(-2.95,y0(3)-T-.03,1.72); B('props',(2.56,.05,1.50),(SW[0],SW[1],SW[2]),blk,.006)

# ---- 4 homes
cur[0]=3; Y=y0(3); cross(Y-T/2,trav); shell(3,trav,None)
B('props',(2.1,1.4,.06),(-1.95,Y+5.6,.80),oakx,.006); 
for x in (-2.8,-1.1): B('props',(.06,1.2,.77),(x,Y+5.6,.385),oakz,.004)
card=pbr('card',(.80,.78,.73),.85); 
def blob(r,z,h,sd,cx,cy):
    random.seed(sd); ph=[random.uniform(0,6.28) for _ in range(4)]; bm=bmesh.new(); N=72; vs=[]
    for k in (0,1): vs.append([bm.verts.new((max(-.98,min(.98,cx+math.cos(a)*r*1.35*(1+.13*math.sin(2*a+ph[0])+.07*math.sin(3*a+ph[1])))),max(-.64,min(.64,cy+math.sin(a)*r*(1+.12*math.sin(3*a+ph[2])))),z+k*h)) for a in [2*math.pi*i/N for i in range(N)]])
    bm.faces.new(vs[1]); 
    for i in range(N): bm.faces.new([vs[0][i],vs[0][(i+1)%N],vs[1][(i+1)%N],vs[1][i]])
    bmesh.ops.triangulate(bm,faces=bm.faces); me=D.meshes.new('bl'); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); me.materials.append(card); o=link(D.objects.new('bl',me)); o.location=(-1.95,Y+5.6,0); put('props',o)
B('props',(1.98,1.30,.03),(-1.95,Y+5.6,.845),card,.002)
for k in range(9): blob(.86-.083*k,.86+k*.022,.0225,40+k//3,-.18-.02*k,.16+.012*k)
random.seed(9); win=emi('win',(1,.72,.40),9)
def house(x,y,z,w,d,h,r=0):
    c=(-1.95+x,Y+5.6+y,z); B('props',(w,d,h),(c[0],c[1],z+h/2),card,.001,(0,0,r)); B('props',(w*1.10,d*1.10,.007),(c[0],c[1],z+h+.003),card,.001,(0,0,r)); R_=Matrix.Rotation(r,3,'Z'); p=R_@Vector((0,-d/2-.0008,0)); B('props',(w*.72,.0022,h*.5),(c[0]+p.x,c[1]+p.y,z+h*.46),win,0,(0,0,r))
house(.10,-.12,.905,.34,.17,.085,.12); house(.27,-.02,.905,.17,.24,.145,.12); house(-.35,-.05,.95,.22,.15,.075,-.2); house(-.62,.12,.93,.16,.14,.07,.3); house(.60,-.30,.862,.24,.13,.07,-.1); house(.66,.12,.862,.15,.20,.10,.2)
for n in range(34): 
    a=random.uniform(0,6.28); rr=random.uniform(.3,.8); x,y=math.cos(a)*rr*1.1,math.sin(a)*rr*.72; h=random.uniform(.05,.085); La('props',[(0,0),(.0025,0),(.0025,.02),(.020,.026),(.012,h*.7),(0,h)],pbr('tr',(.30,.36,.24),.9) if n%3 else card,(-1.95+max(-.93,min(.93,x)),Y+5.6+max(-.6,min(.6,y)),.86),9)
random.seed(7); fabs=noise_mat('sofa',(.42,.38,.32),(.52,.475,.41),(1,1,1),80,.95,.4,.002)
B('props',(.92,2.3,.20),(3.45,Y+6.2,.26),fabs,.05,(0,0,0),5); B('props',(.24,2.3,.46),(3.82,Y+6.2,.52),fabs,.08,(0,0,0),6)
for y in (5.68,6.72): B('props',(.72,1.0,.17),(3.35,Y+y,.43),fabs,.06,(0,0,0),6)
for y,c in ((5.35,(.30,.17,.10)),(7.0,(.09,.13,.13))): B('props',(.14,.44,.42),(3.62,Y+y,.68),noise_mat('cu',c,tuple(v*1.3 for v in c),(1,1,1),70,.95,.3,.002),.065,(0,math.radians(14),.1),6)
La('props',[(0,.30),(.36,.30),(.375,.315),(.36,.33),(0,.33)],trav,(2.2,Y+6.2,0),64); La('props',[(0,0),(.16,0),(.10,.30),(0,.30)],trav,(2.2,Y+6.2,0),48)
La('props',[(0,0),(.05,.0),(.085,.06),(.075,.13),(.03,.17),(.035,.19),(0,.17)],conc,(2.2,Y+6.15,.33),36)
La('props',[(0,0),(.16,0),(.16,.015),(.012,.03),(.012,1.45),(0,1.45)],blk,(3.7,Y+8.1,0),32); La('props',[(.12,1.42),(.21,1.42),(.16,1.72),(.155,1.72),(.20,1.425)],wht,(3.7,Y+8.1,0),48); l=D.lights.new('p','POINT'); l.energy=26; l.color=(1,.74,.48); l.shadow_soft_size=.06; o=link(D.objects.new('p',l)); o.location=(3.7,Y+8.1,1.56)
B('props',(2.56,.05,1.50),(SW[0],y0(4)-T-.03,1.72),blk,.006)
for i,m in enumerate((trav,oakz,conc,waln,lime_,plast)): B('props',(.03,.32,.32),(-4.47,Y+1.5+(i%3)*.42,1.35+(i//3)*.42),m,.002)

# ---- terrace
cur[0]=4; Y=y0(4); cross(Y-T/2,trav); B('deck',(11.5,8.2,.16),(0,Y+3.9,-.08),deck,.004); B('shell',(2*W+2.4,2.2,.34),(.1,Y+1.0,H+.2),plast,.01)
for k in range(54): B('deck',(11.5,.006,.004),(0,Y+k*.15,.001),blk,0)
B('props',(.5,2.6,.42),(-3.6,Y+3.6,.21),lime_,.008); 
for x,y in ((3.6,5.4),(3.6,2.0)): La('props',[(0,0),(.30,0),(.36,.30),(.35,.34),(.33,.34),(.33,.30),(0,.29)],conc,(x,Y+y,0),48)
random.seed(3); leaf=noise_mat('leaf',(.09,.13,.075),(.19,.24,.14),(1,1,1),6,.6,0)
for x,y in ((3.6,5.4),(3.6,2.0)):
    for n in range(60):
        a=random.uniform(0,6.28); t=random.uniform(.2,1.0); h=random.uniform(.45,.95); bm=bmesh.new(); vs=[]
        for k in range(6): s=k/5; w=.013*math.sin(math.pi*min(1,s*.92+.08)); r=.05+t*.34*s**1.6; z=.30+h*s-.22*t*s*s; c=(math.cos(a),math.sin(a)); vs.append((bm.verts.new((c[0]*r-c[1]*w,c[1]*r+c[0]*w,z)),bm.verts.new((c[0]*r+c[1]*w,c[1]*r-c[0]*w,z))))
        for k in range(5): bm.faces.new([vs[k][0],vs[k][1],vs[k+1][1],vs[k+1][0]])
        me=D.meshes.new('lf'); bm.to_mesh(me); me.materials.append(leaf); o=link(D.objects.new('lf',me)); o.location=(x,Y+y,0); put('props',o)

# ---- light
t=nodes(S.world); bg=t.nodes.get('Background') or t.nodes.new('ShaderNodeBackground'); co=t.nodes.new('ShaderNodeTexCoord'); sp=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(co.outputs['Generated'],sp.inputs[0]); r=ramp(t,sp.outputs[2],[(0,(1.0,.60,.40)),(.10,(.70,.52,.48)),(.32,(.30,.40,.54)),(1,(.10,.17,.29))]); t.links.new(r.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=1.0; ou=t.nodes.get('World Output') or t.nodes.new('ShaderNodeOutputWorld'); t.links.new(bg.outputs[0],ou.inputs[0])
su=D.lights.new('s','SUN'); su.energy=3.6; su.angle=.03; su.color=(1,.60,.36); so=link(D.objects.new('s',su)); so.rotation_euler=Vector((-.86,.30,-.20)).to_track_quat('-Z','Y').to_euler()
for i in range(4):
    for x in (-2.7,2.6): a=area((x,y0(i)+L/2,H-.03),(x,y0(i)+L/2,0),.1,(95,150,135,130)[i],(1,.87,.72),L-1.8); 
def spot(loc,tg,e,size=.7,c=(1,.88,.74)): l=D.lights.new('sp','SPOT'); l.energy=e; l.color=c; l.spot_size=size; l.spot_blend=.7; l.shadow_soft_size=.05; o=link(D.objects.new('sp',l)); o.location=loc; o.rotation_euler=(Vector(tg)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
spot((-.4,y0(2)+4.6,3.7),(-1.95,y0(2)+6.3,.6),150,.75); spot((-1.0,y0(3)+4.2,3.7),(-1.95,y0(3)+5.6,.9),120,.8); spot((-2.4,y0(1)+2.9,3.7),(-4.1,y0(1)+2.9,1.0),120,1.3); spot((-2.4,y0(1)+7.9,3.7),(-4.2,y0(1)+8,1.2),120,1.2); spot((1.8,y0(1)+4.7,3.7),(2.75,y0(1)+4.7,.6),80,.8)
for x in (-2.7,3.4): spot((x,-1.6,3.95),(x,-.3,.5),60,1.0)
