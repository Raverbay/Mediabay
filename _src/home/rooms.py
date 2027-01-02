# The rooms behind the hall: one straight walk through seven spaces, every one with its consultant and its screen.
import json
from person import person,freeze
RY=[9.3+7.5*k for k in range(8)]; XL,XR,OL,OR=-2.8,6.6,-1.1,2.1; SCREENS={}; PEOPLE={}; ONLY=os.environ.get('ROOMS'); ONLY=set(map(int,ONLY.split(','))) if ONLY else set(range(-1,7))
def lathe(p,loc,m,seg=40,s=1,smooth=True):
    V=[];F=[]; n=len(p)
    for i in range(seg):
        a=2*math.pi*i/seg
        for r,z in p: V.append((r*s*math.cos(a),r*s*math.sin(a),z*s))
    for i in range(seg):
        j=(i+1)%seg
        for k in range(n-1): F.append((i*n+k,j*n+k,j*n+k+1,i*n+k+1))
    me=D.meshes.new('l'); me.from_pydata(V,[],F); me.polygons.foreach_set('use_smooth',[smooth]*len(F)); me.materials.append(m); me.validate(); o=link(D.objects.new('l',me)); o.location=loc
    if smooth: me.shade_smooth(); q=o.modifiers.new('e','EDGE_SPLIT'); q.split_angle=math.radians(40)
    return o
def rbox(c,sz,m,rot=0,bev=.006,name='r'):
    o=box(-sz[0]/2,sz[0]/2,-sz[1]/2,sz[1]/2,0,sz[2],m,bev,name); o.location=c; o.rotation_euler=(0,0,rot); return o
def soft_box(c,sz,m,rot=0,r=.09,tilt=0):
    """a cushion: rounded, slightly swollen"""
    bpy.ops.mesh.primitive_cube_add(size=1); o=C.object; o.scale=sz; bpy.ops.object.transform_apply(scale=True); b=o.modifiers.new('b','BEVEL'); b.width=min(r,min(sz)*.48); b.segments=5; q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=2; t=D.textures.get('wr') or D.textures.new('wr','CLOUDS'); t.noise_scale=.35; d=o.modifiers.new('d','DISPLACE'); d.texture=t; d.strength=.022; d.texture_coords='GLOBAL'; o.data.materials.append(m); o.location=(c[0],c[1],c[2]+sz[2]/2); o.rotation_euler=(tilt,0,rot); o.data.shade_smooth(); return o
scrm={}
def screen(name,c,w,h,nrm,tilt=0,glow=(.80,.86,.84),e=1.1,frame=True,depth=.035):
    """a display: dark frame and lit face here, the real contents are drawn by the browser on the same plane"""
    a=math.atan2(nrm[0],-nrm[1]); ex=Vector((math.cos(a),math.sin(a),0)); n=Vector((math.sin(a)*math.cos(tilt),-math.cos(a)*math.cos(tilt),math.sin(tilt))); ey=n.cross(ex); M=Matrix((ex,ey,n)).transposed().to_4x4(); M.translation=Vector(c)
    if frame: o=box(-w/2-.018,w/2+.018,-h/2-.018,h/2+.018,-depth,-.002,metal,.006,'fr'); o.matrix_world=M
    me=D.meshes.new('scr'); me.from_pydata([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[],[(0,1,2,3)]); m=emi('scr'+name,glow,e) if e else paper; me.materials.append(m); o=link(D.objects.new('scr',me)); o.matrix_world=M
    SCREENS[name]=dict(c=[round(q,5) for q in Vector(c)+n*.002],ex=[round(q,5) for q in ex],ey=[round(q,5) for q in ey],w=w,h=h,mul=0 if e else 1); return M
paper=plain('paper',(.80,.79,.77),.6); plaster=plain('plaster',(.66,.62,.56),.85); steel=plain('steel',(.55,.55,.56),.22,1); black=plain('black',(.012,.012,.013),.35); cer=plain('cer',(.74,.71,.66),.25); linen=None
def gl(n,c,r=0,ior=1.47): 
    m,N,L,b=mat(n); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['IOR'].default_value=ior; b.inputs['Transmission Weight'].default_value=1; return m
def cloth(n,scale=2.2,tint=(1,1,1),bright=1.,nor=1.2):
    m=tex(n,scale,tint,bright=bright,nor=nor); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Sheen Weight'].default_value=.25; return m
clear=gl('clear',(.97,.98,.98)); green=gl('greeng',(.16,.30,.10)); amber=gl('amberg',(.55,.20,.03)); wine=gl('wine',(.06,.10,.05)); honey=gl('honey',(.95,.46,.04),0,1.49); oil=gl('oil',(.80,.66,.10),0,1.47)
def bottle(loc,m,h=.31,cap=None,lab=None):
    k=h/.31; lathe([(.001,.002),(.034,.002),(.0375,.008),(.0375,.185),(.034,.205),(.018,.232),(.0135,.25),(.0135,.298),(.0155,.299),(.0155,.31),(.0115,.31)],loc,m,28,k)
    if lab: lathe([(.0381,.06),(.0381,.15)],loc,lab,28,k)
    if cap: lathe([(.001,.316),(.0162,.316),(.0162,.268)],loc,cap,20,k)
def jar(loc,inside,lid,lab=None,s=1):
    lathe([(.001,0),(.040,0),(.043,.005),(.043,.092),(.037,.103),(.037,.112)],loc,clear,32,s); lathe([(.001,.004),(.0395,.004),(.0395,.088),(.001,.088)],loc,inside,32,s); lathe([(.001,.122),(.039,.122),(.040,.119),(.040,.102)],loc,lid,32,s)
    if lab: lathe([(.0436,.025),(.0436,.072)],loc,lab,32,s)
def pendant(x,y,z,r=.20,m=None,w=60):
    box(x-.004,x+.004,y-.004,y+.004,z+.02,Z1,metal,0); lathe([(.02,.20),(.05,.19),(r*.75,.10),(r,0),(r-.006,0),(r*.74,.094),(.05,.18)],(x,y,z-.16),m or metal,48); lathe([(.001,.0),(.03,.01),(.04,.04),(.03,.07),(.001,.08)],(x,y,z-.13),bulb,20); area((x,y,z-.10),(x,y,0),.12,.12,w,spread=150)
SH_=[('searsia_burchellii/1k',3),('searsia_lucida/1k',5),('wild_rooibos_bush/1k',5)]
bulb=emi('bulb',(1,.74,.46),14)
VAR={}; STATES=dict(base={},aa={'AA_VI_10_aa':.85},oh={'AA_VI_13_O':.9},ee={'AA_VI_11_E':.8},mm={'AA_VI_01_PP':.8},blink={'AK_09_EyeBlinkLeft':1,'AK_10_EyeBlinkRight':1})
def who(path,anim,fr,x,y,to,face,z=None,name=None,rot=0,key=26):
    PEOPLE[name]=dict(x=x,y=y)
    if os.environ.get('NOPPL'): return
    for st in (STATES if os.environ.get('FACES') else ['base']):
        arm,ms=person(path,anim,fr); r=math.atan2(to[0]-x,-(to[1]-y))+rot; fc={'AK_44_MouthSmileLeft':.38,'AK_45_MouthSmileRight':.38,'AK_19_EyeSquintLeft':.15,'AK_20_EyeSquintRight':.15}; fc.update(STATES[st]); hd=arm.matrix_world@arm.pose.bones['Bip01 Head'].matrix.to_translation(); pe=arm.matrix_world@arm.pose.bones['Bip01 Pelvis'].matrix.to_translation()
        M=Matrix.Translation((x,y,Z0+.013))@Matrix.Rotation(r,4,'Z')@Matrix.Translation((-pe.x,-pe.y,0)); h2=M@hd; ob=freeze(arm,ms,M,fc,name='who'); lo=min((o.matrix_world@v.co).z for o in ob for v in o.data.vertices)
        for o in ob: o.location.z+=Z0+.013-lo; o.hide_render=st!='base'
        VAR[st]=ob; PEOPLE[name].update(head=[h2.x,h2.y,h2.z+Z0+.013-lo+.07],r=r)
    hd_=Vector((x,y,Z0+1.55)); dv=(Vector((to[0],to[1],0))-Vector((x,y,0))).normalized(); sd=Vector((-dv.y,dv.x,0)); area(hd_+dv*1.9+sd*1.0+Vector((0,0,1.15)),hd_,.7,.7,key,(1,.86,.72)); area(hd_-dv*1.2-sd*1.2+Vector((0,0,1.2)),hd_,.4,.4,22,(1,.80,.60))
def crowd_cam(k): return (-.1,RY[k]+1.3)
FACE=json.loads(os.environ.get('FACE','{}'))
# ---------- shells
def wall_(n,sc,c,br): return tex(n,sc,c,bright=br,nor=.8)
WL=[wall_('clay_plaster',.45,(1,.80,.66),1.5),wall_('painted_plaster_wall',.5,(1,.96,.88),1.25),wall_('painted_plaster_wall',.5,(1,.95,.88),1.3),wall_('clay_plaster',.45,(1,.95,.84),2.2),wall_('painted_plaster_wall',.5,(1,.98,.95),1.35),wall_('grey_plaster_02',.45,(1,.98,.94),1.3),wall_('painted_plaster_wall',.5,(.93,.95,.86),1.2)]
FL=[tex('herringbone_parquet',.55,(.74,.66,.60),(.18,.45),bright=.95,nor=.4),tex('interior_tiles',.55,(1,1,.98),(.12,.35),bright=1.35,nor=.6),tex('wood_floor',.5,(.95,.95,1.0),(.2,.45),bright=1.5,nor=.4,rot=(0,0,math.pi/2)),tex('terracotta_floor_tiles',.7,(.84,1.05,1.05),(.2,.5),bright=1.9,nor=.8),floor,floor,tex('herringbone_parquet',.55,(.95,.90,.86),(.18,.45),bright=1.35,nor=.4)]
CE=[soffit,soffit,plaster,plaster,plain('whitec',(.70,.68,.64),.9),wallc,plaster]
for k in range(7):
    y=RY[k]; e=y+7.2; n=y+7.5
    box(XL-.3,XR+.3,y-.3 if k else 9,n,Z0-.35,Z0,slab,0); box(XL,XR,y if k else 9,n,Z0,Z0+.012,FL[k],0)
    box(XL-.3,XR+.3,y-.3 if k else 9,n,Z1+.10,Z1+.5,roofc,0); box(XL,XR,y-.3 if k else 9,n,Z1+.02,Z1+.10,CE[k],0)
    box(XL-.3,XL,y-.3 if k else 9,n,Z0-.1,Z1+.1,WL[k],0); box(XR,XR+.3,y-.3 if k else 9,n,Z0-.1,Z1+.1,[walnut,WL[1],WL[2],WL[3],WL[4],WL[5],WL[6]][k],0)
    if k<6:
        m=[walnut,WL[1],WL[2],WL[3],WL[4],WL[5]][k]
        box(XL,OL,e,n,Z0,Z1+.02,m,0); box(OR,XR,e,n,Z0,Z1+.02,m,0); box(OL,OR,e,n,Z0+2.75,Z1+.02,m,0)
        for a in((OL-.05,OL+.01,e-.03,n+.03,Z0,Z0+2.78),(OR-.01,OR+.05,e-.03,n+.03,Z0,Z0+2.78),(OL-.05,OR+.05,e-.03,n+.03,Z0+2.74,Z0+2.80)): box(*a,metal,.003)
        for a in((XL,OL-.05,e-.018),(OR+.05,XR,e-.018)): box(a[0],a[1],a[2],e,Z0,Z0+.07,metal,.002)
    # the same lamps of the hall, a line of evening light along the left wall, a grazing light on the end wall
    far=ONLY!={k} and k not in ONLY
    if far: area((1.9,y+3.5,Z1-.02),(1.9,y+3.5,0),5,4,330)
    for x in(() if far else (-1.9,1.0,3.3,5.5)):
        for yy in(1.7,4.9): area((x,y+yy,Z1-.02),(x,y+yy,0),.22,.22,(38,44,78,70)[(-1.9,1.0,3.3,5.5).index(x)],spread=120); lathe([(.05,0),(.062,0),(.062,.012)],(x,y+yy,Z1+.006),black,24)
    area((4.3,e-.75,Z1-.04),(4.3,e-.05,Z0+1.1),4.2,.08,210); area((XL+.5,y+3.6,Z1-.03),(XL+.02,y+3.6,Z0+1),.10,6.6,150,(.60,.74,1)); box(XL+.44,XL+.56,y+.3,y+6.9,Z1+.004,Z1+.022,sky_line,0) if 0 else None
# ---------- 0 restaurant
def table(x,y,ch,seed=0):
    r=random.Random(seed); put('round_wooden_table_02/1k',(x,y,Z0+.012),seed,(1.18,1.18,1)); z=Z0+.765
    for a in ch:
        put('dining_chair_02/1k',(x+.72*math.cos(a),y+.72*math.sin(a),Z0+.012),a-math.pi/2+r.uniform(-.12,.12)+math.pi*0,1); px,py=x+.29*math.cos(a),y+.29*math.sin(a)
        lathe([(.001,.004),(.085,.004),(.092,.007),(.128,.018),(.130,.021),(.090,.011),(.001,.008)],(px,py,z),cer,48); b=a+.62; lathe([(.001,0),(.034,0),(.034,.003),(.005,.006),(.004,.075),(.018,.092),(.036,.13),(.037,.16),(.031,.205),(.030,.205),(.0355,.16),(.0345,.131),(.016,.095),(.001,.090)],(x+.34*math.cos(b),y+.34*math.sin(b),z),clear,32)
        for q,l in((-1,.19),(1,.20)): t=(-math.sin(a)*q*.155,math.cos(a)*q*.155); rbox((px+t[0],py+t[1],z+.001),(l,.014,.003),steel,a,.0012)
    lathe([(.001,0),(.035,0),(.038,.004),(.038,.062),(.034,.062),(.034,.02),(.001,.02)],(x,y,z),clear,28); lathe([(.001,.018),(.031,.018),(.031,.040),(.001,.040)],(x,y,z),plain('wax',(.85,.80,.68),.5),24); lathe([(.001,.046),(.005,.051),(.001,.066)],(x,y,z),emi('flame',(1,.55,.18),40),12)
if 0 in ONLY:
    y=RY[0]; table(4.9,y+3.0,(.4,2.4,4.3),1); table(5.3,y+5.35,(1.2,3.3,5.2),2); table(-1.55,y+4.4,(1.57,-1.57),3); pendant(4.9,y+3.0,Z0+1.95); pendant(5.3,y+5.35,Z0+1.95); pendant(-1.55,y+4.4,Z0+1.95)
    for k in range(22): x=2.2+k*.2; box(x,x+.05,y+7.10,y+7.2,Z0+.02,Z1,walnut,.003)
    for j,z in enumerate((1.05,1.45,1.85)): # wine, lying and standing
        box(3.1,6.3,y+6.86,y+7.12,Z0+z,Z0+z+.03,oak,.003)
        for i in range(24):
            if (i*7+j*5)%11<8: bottle((3.25+i*.13,y+6.99,Z0+z+.03),(wine,wine,green,amber)[(i*5+j)%4],.31,(black,plain('capr',(.30,.03,.03),.4))[i%2],paper)
    box(3.1,6.3,y+7.085,y+7.10,Z0+2.20,Z0+2.215,warm,0); box(3.1,6.3,y+6.7,y+7.12,Z0,Z0+.86,walnut,.004); box(3.06,6.34,y+6.66,y+7.12,Z0+.86,Z0+.90,wallc,.004)
    for i in range(5): put(f'ceramic_vase_0{1+i%4}/1k',(3.4+i*.16,y+6.9,Z0+.90),i,.5)
    put('brass_vase_01/1k',(5.9,y+6.9,Z0+.90),0,.8); put('potted_plant_01/1k',(6.1,y+.9,Z0+.01),1,1.5); put('potted_plant_04/1k',(4.9,y+6.92,Z0+.90),0,1.3)
    cx,cy=crowd_cam(0); rbox((3.35,y+3.55,Z0+.012),(.40,.34,.02),metal,-.75,.004); rbox((3.35,y+3.55,Z0+.03),(.05,.05,1.02),metal,-.75,.004); screen('tablet',(3.35,y+3.55,Z0+1.38),.52,.738,(cx-3.35,cy-y-3.55+y-0) if 0 else (cx-3.35,cy-(y+3.55)),.12)
    who('Professions/Business_Male_06','m_idle_neutral_01',10,2.45,y+4.15,(cx,cy),{},name='ristorante')
# ---------- 1 bar
if 1 in ONLY:
    y=RY[1]; tg=tex('rounded_square_tiled_wall',.9,(.16,.40,.33),(.10,.35),bright=1.0,nor=.8); box(OR+.06,XR,y+7.16,y+7.2,Z0,Z1,tg,0); box(2.5,6.0,y+5.0,y+5.62,Z0,Z0+1.04,walnut,.005); box(2.42,6.08,y+4.86,y+5.70,Z0+1.04,Z0+1.09,wallc,.006); box(2.55,5.95,y+4.985,y+4.999,Z0+.05,Z0+.07,soft,0)
    for i in range(34): box(2.52+i*.103,2.56+i*.103,y+4.97,y+5.0,Z0+.1,Z0+1.03,walnut,.003)
    for x in(3.1,3.9,4.7,5.5): put('metal_stool_01/1k',(x,y+4.45,Z0+.012),x*3,.92)
    screen('board',(4.35,y+7.13,Z0+2.05),1.95,1.123,(0,-1)); box(2.45,6.5,y+6.85,y+7.16,Z0,Z0+.95,walnut,.004); box(2.4,6.55,y+6.8,y+7.16,Z0+.95,Z0+.99,wallc,.004)
    for i in range(19): bottle((2.62+i*.125+(1.3 if i>8 else 0),y+7.02,Z0+.99),(amber,clear,green,oil,honey)[i*3%5],.27+.05*(i%3),(black,brass,steel)[i%3],paper if i%2 else None)
    # the espresso machine, built from simple polished parts
    ex,ey=5.05,y+5.34; rbox((ex,ey,Z0+1.13),(.80,.42,.09),steel,0,.02); rbox((ex,ey+.06,Z0+1.22),(.80,.30,.24),black,0,.02); rbox((ex,ey,Z0+1.44),(.84,.46,.06),steel,0,.02); rbox((ex,ey-.155,Z0+1.36),(.78,.10,.09),steel,0,.02)
    for dx in(-.2,.2): lathe([(.001,0),(.030,0),(.036,.02),(.036,.05),(.001,.05)],(ex+dx,ey-.15,Z0+1.31),steel,28); rbox((ex+dx,ey-.25,Z0+1.325),(.026,.16,.024),black,0,.01)
    for i in range(12): lathe([(.001,0),(.022,0),(.036,.045),(.038,.055),(.035,.055),(.020,.006),(.001,.006)],(ex-.33+(i%6)*.13,ey+(-.07 if i<6 else .07),Z0+1.50),cer,26)
    for x in(3.1,3.9,4.7,5.5): pendant(x,y+5.15,Z0+2.58,.12,brass,40)
    for x,yy,s in((-1.7,1.9,5),(-1.7,4.9,8)): put('round_wooden_table_02/1k',(x,y+yy,Z0+.012),s,1); [put('metal_stool_02/1k',(x+.62*math.cos(a+s),y+yy+.62*math.sin(a+s),Z0+.012),a,1) for a in(0,2.1,4.2)]
    put('potted_plant_02/1k',(6.1,y+1.0,Z0+.01),2,1.5); cx,cy=crowd_cam(1); who('Adults/Male_Adult_08','m_idle_neutral_02',60,2.05,y+4.2,(cx,cy),{},name='bar',rot=.18)
# ---------- 2 shop
def garment(x,y,z,m,seed,w=.44,l=.95,face=0):
    """a jacket on its hanger, seen mostly from the side: shoulders, sleeves, soft folds"""
    r=random.Random(seed); V=[];F=[]; A,B=40,34; o1=Vector((r.random()*9,r.random()*9,0))
    for j in range(B):
        t=j/(B-1); sh=min(1,(t/.10)**.6) if t<.10 else 1; W=(.07+(w/2-.07)*sh)*(1+.10*t); T=.030+.045*min(1,t*3)+.018*t
        for i in range(A):
            a=2*math.pi*i/A; c,s_=math.cos(a),math.sin(a); f=noise.noise(Vector((c*2.2,s_*2.2,t*1.3))+o1)*.030*t+.010*math.sin(a*9+seed)*t; p=(W+f)*math.copysign(abs(c)**.75,c); q=(T+f*.8)*math.copysign(abs(s_)**.8,s_); V.append((p,q,-.06-t*l-(.05*abs(c)**2 if t<.12 else 0)))
    for j in range(B-1):
        for i in range(A): F.append((j*A+i,j*A+(i+1)%A,(j+1)*A+(i+1)%A,(j+1)*A+i))
    me=D.meshes.new('ga'); me.from_pydata(V,[],F); me.materials.append(m); me.shade_smooth(); o=link(D.objects.new('ga',me)); o.location=(x,y,z); o.rotation_euler=(0,0,face)
    for s_ in(-1,1): # sleeves
        V=[];F=[]
        for j in range(18):
            t=j/17; R=.062-.016*t
            for i in range(18): a=2*math.pi*i/18; f=noise.noise(Vector((math.cos(a),math.sin(a)+s_*4,t*5))+o1)*.014; V.append((s_*(w/2-.015+.05*math.sin(t*2.2))+(R+f)*math.cos(a),(R+f)*.85*math.sin(a),-.11-t*.56))
        for j in range(17):
            for i in range(18): F.append((j*18+i,j*18+(i+1)%18,(j+1)*18+(i+1)%18,(j+1)*18+i))
        me=D.meshes.new('sl'); me.from_pydata(V,[],F); me.materials.append(m); me.shade_smooth(); q=link(D.objects.new('sl',me)); q.location=(x,y,z); q.rotation_euler=(0,0,face)
    lathe([(.003,-.07),(.003,.03)],(x,y,z),steel,8)
if 2 in ONLY:
    y=RY[2]; W_=[cloth('caban',2.4,bright=.8),cloth('poly_wool_herringbone',2.6,bright=1.3),cloth('rough_linen',2.6,(1,.94,.84)),cloth('terlenka',2.4),cloth('ribbed_corduroy',3,(.9,1,.85)),cloth('fabric_leather_01',2,bright=.8),cloth('hessian_380',2.4,(1,.92,.80)),cloth('cotton_jersey',2.4,(1,.9,.85)),cloth('denim_fabric_05',2.6)]
    box(OR+.06,XR,y+7.17,y+7.2,Z0,Z1,oak,0)
    # the rail along the right wall, the folded clothes on the shelves, the table in the middle
    for z in(1.72,): box(6.05,6.08,y+3.2,y+6.6,Z0+z,Z0+z+.03,brass,.006); [box(6.05,6.6,y+a,y+a+.03,Z0+z,Z0+z+.03,brass,.004) for a in(3.2,6.57)]
    for i in range(19): garment(6.06,y+3.38+i*.170,Z0+1.70,W_[(i*4+i//5)%9],i,.42+.03*(i%3),.86+.10*(i%4),.10*math.sin(i*2.3))
    for j,z in enumerate((.45,.95,1.45,1.95)):
        box(2.5,5.5,y+6.78,y+7.17,Z0+z,Z0+z+.035,walnut,.003); box(2.5,5.5,y+7.150,y+7.165,Z0+z-.02,Z0+z-.005,warm,0) if j else None
        for i in range(7):
            if (i+j*3)%5==4: put(f'ceramic_vase_0{1+(i+j)%4}/1k',(2.8+i*.41,y+6.97,Z0+z+.035),i,.85); continue
            if (i+j)%6==5: continue
            for q in range(2+(i*j)%3+(j==0)*2): rbox((2.8+i*.41+rnd.uniform(-.008,.008),y+6.97,Z0+z+.035+q*.047),(.31,.27,.045),W_[(i*2+q+j)%9],rnd.uniform(-.03,.03),.018)
    rbox((4.55,y+4.35,Z0+.012),(1.5,.8,.06),walnut,.0,.004); [rbox((4.55+a,y+4.35+b,Z0+.07),(.05,.05,.66),metal,0,.003) for a in(-.66,.66) for b in(-.32,.32)]; rbox((4.55,y+4.35,Z0+.73),(1.6,.9,.045),oak,0,.006)
    for i in range(3):
        for q in range(4): rbox((4.05+i*.42,y+4.50,Z0+.775+q*.05),(.33,.29,.048),W_[(i*3+q)%9],rnd.uniform(-.04,.04),.019)
    put('fishermans_hat/1k',(4.05,y+4.10,Z0+.81),.6,1); put('round_spectacles/1k',(4.45,y+4.08,Z0+.80),2.7,1); put('brass_vase_04/1k',(5.15,y+4.1,Z0+.775),0,1); put('mid_century_lounge_chair/1k',(-1.7,y+4.9,Z0+.01),1.9); put('side_table_01/1k',(-1.9,y+3.7,Z0+.01),.1); put('ceramic_vase_03/1k',(-1.9,y+3.7,Z0+.56),0,.9); put('potted_plant_01/1k',(-2.2,y+6.5,Z0+.01),2,1.7); put('potted_plant_02/1k',(6.0,y+1.0,Z0+.01),.5,1.4)
    cx,cy=crowd_cam(2); screen('totem',(3.45,y+5.15,Z0+1.10),.98,1.94,(cx-3.45,cy-(y+5.15)),0); rbox((3.45,y+5.15,Z0+.012),(1.06,.34,.05),metal,math.atan2(cx-3.45,-(cy-y-5.15)),.006)
    who('Adults/Female_Adult_05','f_idle_neutral_02',10,1.95,y+4.35,(cx,cy),{},name='negozio')
# ---------- 3 food store
if 3 in ONLY:
    y=RY[3]; sw=tex('stone_wall_02',.45,(1,.90,.78),bright=1.35,nor=2.0); box(OR+.06,XR,y+7.15,y+7.2,Z0,Z1,sw,0); lid=plain('lid',(.60,.44,.20),.3,1); kraft=cloth('hessian_380',3,(1,.90,.72)); card=plain('card',(.44,.29,.16),.8)
    for j,z in enumerate((.10,.62,1.12,1.60,2.06)):
        box(2.4,6.5,y+6.72,y+7.13,Z0+z,Z0+z+.04,oak,.004)
        if j: box(2.45,6.45,y+7.10,y+7.115,Z0+z-.022,Z0+z-.006,warm,0)
        x=2.52; i=0
        while x<6.36:
            k=(i//9+j*2)%5; d=.095
            for b in range(2):
                yy=y+6.84+b*.13; zz=Z0+z+.04
                if k==0: jar((x,yy,zz),honey,lid,paper,1)
                elif k==1: bottle((x,yy,zz),green,.30,black,paper)
                elif k==2: jar((x,yy,zz),plain('tom',(.50,.05,.02),.4),lid,paper,1.05)
                elif k==3: bottle((x,yy,zz),oil,.27,lid,None)
                else: rbox((x,yy,zz),(.080,.075,.19+.03*(i%2)),[kraft,paper,card][i%3],rnd.uniform(-.06,.06),.006)
            x+=d+(.10 if i%9==8 else 0); i+=1
    for x in(2.4,3.77,5.13,6.46): box(x,x+.04,y+6.72,y+7.13,Z0,Z0+2.62,oak,.004)
    # the counter, wooden crates, the parcel ready to go
    rbox((4.75,y+4.5,Z0+.012),(2.3,.72,.90),oak,0,.006); rbox((4.75,y+4.5,Z0+.912),(2.42,.82,.05),wallc,0,.006)
    for i in range(11): jar((3.85+i%4*.11,y+4.24+i//4*.11,Z0+.962),honey,lid,paper,1)
    rbox((5.35,y+4.52,Z0+.962),(.46,.34,.26),card,.18,.004); rbox((5.35,y+4.52,Z0+1.2222),(.05,.342,.0012),plain('tape',(.62,.50,.33),.3),.18,0); rbox((5.28,y+4.345,Z0+1.05),(.16,.002,.10),paper,.18,0); put('wooden_display_shelves_01/1k',(-2.5,y+3.9,Z0+.012),0,1.25)
    for i in range(14): rbox((-2.5,y+3.45+.43*(i%3),Z0+.10+.47*(i//3)),(.20,.24,.20),[kraft,card,paper][i%3],0,.006) if i<9 else None
    for cxx,cyy,s in((5.75,1.6,.1),(5.75,2.35,-.1)):
        for q in range(2):
            for t in range(4): rbox((cxx,y+cyy+(.20 if t%2 else -.20)*(t<2),Z0+.03+q*.34+(0 if t<2 else 0)),(.56,.018,.28),oak,s,.002) if t<2 else rbox((cxx+(.27 if t==2 else -.27),y+cyy,Z0+.03+q*.34),(.018,.40,.28),oak,s,.002)
            for g in range(9): bottle((cxx-.2+.1*(g%5),y+cyy-.08+.14*(g//5),Z0+.05+q*.34),green,.30,black,paper)
    pendant(4.0,y+4.5,Z0+2.1,.22,plain('enam',(.06,.15,.12),.3),60); pendant(5.5,y+4.5,Z0+2.1,.22,plain('enam2',(.06,.15,.12),.3),60); cx,cy=crowd_cam(3); screen('label',(3.55,y+4.02,Z0+1.42),.86,.543,(cx-3.55,cy-(y+4.02)),.06); rbox((3.55,y+4.02,Z0+.012),(.40,.3,.02),metal,-.8,.004); rbox((3.55,y+4.05,Z0+.03),(.05,.05,1.12),metal,-.8,.004)
    who('Adults/Male_Adult_14','m_idle_breathe_01',10,2.45,y+4.45,(cx,cy),{},name='bottega')
# ---------- 4 design studio
if 4 in ONLY:
    y=RY[4]; white_=plain('whitew',(.80,.79,.77),.8); box(OR+.06,XR,y+7.17,y+7.2,Z0,Z1,white_,0)
    for i,x in enumerate((3.0,4.3,5.6)): screen(f'art{i}',(x,y+7.13,Z0+1.72),1.07,1.53,(0,-1),0,e=0,depth=.03); area((x,y+6.3,Z1-.05),(x,y+7.15,Z0+1.7),.3,.1,40)
    rbox((4.5,y+4.75,Z0+.72),(2.5,1.0,.045),oak,0,.006); [rbox((4.5+a,y+4.75+b,Z0+.012),(.05,.05,.71),black,0,.003) for a in(-1.15,1.15) for b in(-.42,.42)]
    for n,(x,yy,w,h,d,a) in {'box0':(4.15,4.62,.30,.40,.24,-.45),'box1':(4.62,4.50,.20,.26,.18,-.15)}.items(): # packaging: white here, printed by the browser
        rbox((x,y+yy,Z0+.765),(w,d,h),paper,a,.002); nx,ny=math.sin(a),-math.cos(a); screen(n,(x+nx*(d/2+.001),y+yy+ny*(d/2+.001),Z0+.765+h/2),w*.985,h*.985,(nx,ny),0,e=0,frame=False); tx_,ty_=-math.cos(a),-math.sin(a); screen(n+'s',(x+tx_*(w/2+.001),y+yy+ty_*(w/2+.001),Z0+.765+h/2),d*.985,h*.985,(tx_,ty_),0,e=0,frame=False)
    screen('desk',(5.35,y+4.95,Z0+1.17),.98,.58,(-.55,-.9),0); rbox((5.35+.03,y+4.97,Z0+.765),(.28,.2,.012),metal,-.55,.003); rbox((5.38,y+4.99,Z0+.77),(.05,.03,.25),metal,-.55,.003)
    for i in range(9): rbox((3.55+.07*(i%3),y+4.45+.10*(i//3),Z0+.766),(.06,.09,.004),plain(f'sw{i}',[(.55,.13,.05),(.05,.16,.12),(.03,.06,.16),(.72,.55,.32),(.60,.30,.18),(.13,.13,.13),(.78,.70,.58),(.30,.38,.25),(.66,.20,.12)][i],.6),.1*i%0.3,0)
    put('stationery_supplies/1k',(4.95,y+4.42,Z0+.83),.5,1); put('clipboard/1k',(3.85,y+5.02,Z0+.768),.4,1); put('Camera_01/1k',(4.95,y+5.08,Z0+.768),2.6,1); put('metal_stool_02/1k',(4.0,y+3.95,Z0+.012),1,1.05); put('modern_arm_chair_01/1k',(5.2,y+3.7,Z0+.012),.3+math.pi*0,.95)
    for z in(.5,1.0,1.5): box(6.28,6.6,y+1.3,y+5.9,Z0+z,Z0+z+.03,oak,.003)
    for i in range(40): z=(.53,1.03,1.53)[i%3]; h=.20+rnd.random()*.11; rbox((6.44,y+1.45+i*.108,Z0+z),(.19,.03+.03*rnd.random(),h),plain(f'bb{i}',[(.62,.60,.56),(.50,.13,.06),(.05,.14,.12),(.70,.52,.25),(.05,.07,.14),(.35,.33,.30)][rnd.randrange(6)],.65),0,.002)
    put('mid_century_lounge_chair/1k',(-1.6,y+5.0,Z0+.01),2.2); put('potted_plant_01/1k',(-2.2,y+6.4,Z0+.01),.3,1.7); put('potted_plant_02/1k',(2.55,y+6.7,Z0+.01),1.4,1.25); pendant(4.0,y+4.75,Z0+2.0,.26,plain('pw',(.75,.73,.70),.4),60); pendant(5.0,y+4.75,Z0+2.0,.26,plain('pw2',(.75,.73,.70),.4),60)
    cx,cy=crowd_cam(4); who('Adults/Female_Adult_14','f_idle_neutral_03',10,2.1,y+4.2,(cx,cy),{},name='studio')
# ---------- 5 workshop
if 5 in ONLY:
    y=RY[5]; box(OR+.06,XR,y+7.15,y+7.2,Z0,Z1,oak,0); screen('bench',(4.35,y+7.10,Z0+1.90),1.95,1.123,(0,-1))
    rbox((4.4,y+6.55,Z0+.80),(3.9,.75,.07),oak,0,.006); [rbox((4.4+a,y+6.55+b,Z0+.012),(.09,.09,.79),oak,0,.005) for a in(-1.85,0,1.85) for b in(-.28,.28)]; rbox((4.4,y+6.55,Z0+.25),(3.7,.6,.03),oak,0,.004)
    put('hand_plane_no4/1k',(3.35,y+6.45,Z0+.87),.4,1.1); put('measuring_tape_01/1k',(3.75,y+6.35,Z0+.87),1.0,1.1); put('Drill_01/1k',(5.35,y+6.45,Z0+.87),.4,1.1); put('clipboard/1k',(4.3,y+6.4,Z0+.872),.1,1.1); put('drill_press_01/1k',(5.95,y+6.6,Z0+.87),.2,.85)
    for i in range(9): rbox((2.9+i*.11,y+6.72,Z0+.28),(.09,.30,.05+.25*((i*3)%4)/4),[oak,walnut][i%2],0,.003)
    for i in range(7): o=rbox((6.35-.035*i,y+5.6-.0*i,Z0+.02),(.028,.24+.05*(i%3),2.1+.13*(i%4)),[oak,walnut,oak][i%3],0,.002); o.rotation_euler=(0,-.07-.01*i,0)
    # tools hanging on the right wall
    box(6.54,6.6,y+2.6,y+5.2,Z0+.95,Z0+2.25,walnut,.004)
    def hang(p,yy,z,s=1,ry=0): 
        for me,mw in load(p): o=link(D.objects.new('p',me)); M=mw.copy(); o.matrix_world=Matrix.Translation((6.50,y+yy,Z0+z))@Matrix.Rotation(-math.pi/2,4,'Z')@Matrix.Rotation(ry,4,'Y')@Matrix.Diagonal((s,s,s,1))@M
    hang('cross_pein_hammer/1k',4.05,1.85,1.35); hang('wooden_hammer_01/1k',4.30,1.85,1.35); hang('pliers/1k',4.55,1.85,1.4); hang('adjustable_wrench/1k',4.78,1.72,1.35)
    for me,mw in load('handsaw_wood/1k'): o=link(D.objects.new('p',me)); o.matrix_world=Matrix.Translation((6.50,y+3.7,Z0+1.85))@mw
    for i in range(6): rbox((6.49,y+3.2+i*.13,Z0+1.18),(.022,.022,.11),[plain('hr',(.45,.06,.03),.35),oak][i%2],0,.006); lathe([(.004,0),(.004,.16)],(6.49,y+3.2+i*.13,Z0+1.29),steel,10)
    # the chair being made, and its parts
    put('modern_arm_chair_01/1k',(3.75,y+4.85,Z0+.60),-.55,1); rbox((3.75,y+4.85,Z0+.55),(1.1,1.1,.05),oak,.25,.006); [rbox((3.75+a,y+4.85+b,Z0+.012),(.07,.07,.54),oak,.25,.004) for a in(-.38,.38) for b in(-.38,.38)]
    put('modern_arm_chair_01/1k',(5.3,y+4.2,Z0+.012),-.9,1); put('tool_cart/1k',(-2.1,y+4.3,Z0+.012),1.57,1); put('wooden_ladder/1k',(-2.2,y+6.2,Z0+.012),1.4,1.2); put('wooden_stool_01/1k',(2.5,y+6.2,Z0+.012),0,1.2); pendant(3.9,y+5.2,Z0+2.25,.24,plain('pd',(.10,.11,.11),.4),75); pendant(5.3,y+5.2,Z0+2.25,.24,plain('pd2',(.10,.11,.11),.4),75)
    cx,cy=crowd_cam(5); who('Professions/Wood_Male_01','m_idle_neutral_05',10,2.1,y+4.3,(cx,cy),{},name='laboratorio',key=46)
# ---------- 6 home: a living room open on the garden
if 6 in ONLY:
    y=RY[6]; e=y+7.2; sf=cloth('terlenka',2.2,(1,.97,.92),bright=1.25); cu=cloth('rough_linen',2.6,(.9,.55,.38)); rg=cloth('curly_teddy_natural',1.2,(1,.95,.88),bright=1.1,nor=2)
    for x0,x1 in((XL,-.45),(-.45,1.9),(1.9,4.25),(4.25,XR)): pane(x0,e,x1,e) if x0!=-.45 else pane(1.9,e+.08,4.25,e+.08); box(x0-.022,x0+.022,e-.05,e+.05,Z0,Z1+.02,metal,.002)
    box(XL,XR,e-.05,e+.05,Z0,Z0+.04,metal,.002); box(XL,XR,e-.05,e+.05,Z1-.04,Z1+.02,metal,.002)
    rbox((4.2,y+5.0,Z0+.013),(3.2,2.5,.022),rg,0,.01)
    sx,sy=4.45,y+5.95
    rbox((sx,sy,Z0+.06),(2.5,.95,.16),sf,0,.03); [soft_box((sx+a,sy-.06,Z0+.21),(.82,.82,.20),sf,0) for a in(-.82,0,.82)]; [soft_box((sx+a,sy+.34,Z0+.34),(.82,.24,.46),sf,0,tilt=-.16) for a in(-.82,0,.82)]; [soft_box((sx+a,sy,Z0+.12),(.20,.98,.50),sf,0) for a in(-1.33,1.33)]; soft_box((sx-.95,sy+.08,Z0+.42),(.46,.17,.42),cu,.25,tilt=-.3); soft_box((sx+.92,sy+.08,Z0+.42),(.46,.17,.42),cloth('ribbed_corduroy',3,(.75,1,.8)),-.25,tilt=-.3)
    put('modern_coffee_table_01/1k',(4.3,y+4.75,Z0+.035),1.57,1.1); put('ceramic_vase_04/1k',(4.05,y+4.75,Z0+.46),0,.7); rbox((4.6,y+4.72,Z0+.465),(.28,.20,.03),plain('mag',(.10,.20,.20),.5),.2,.003); rbox((4.61,y+4.71,Z0+.495),(.24,.17,.025),paper,-.1,.003); put('mid_century_lounge_chair/1k',(5.75,y+3.5,Z0+.012),-1.0)
    # the kitchen along the right wall, behind the visitor's right shoulder
    fr=plain('front',(.28,.34,.26),.45); box(5.98,6.6,y+.15,y+2.55,Z0+.10,Z0+.88,fr,.002); [box(5.965,5.98,y+.17+i*.6,y+.17+i*.6+.58,Z0+.12,Z0+.86,fr,.004) for i in range(4)]; box(5.94,6.6,y+.15,y+2.57,Z0+.88,Z0+.92,wallc,.004); box(6.28,6.6,y+.15,y+2.55,Z0+1.5,Z0+2.3,oak,.004); box(6.30,6.34,y+.2,y+2.5,Z0+1.485,Z0+1.498,warm,0)
    put('potted_plant_01/1k',(6.1,y+6.5,Z0+.01),1,1.8); put('potted_plant_01/1k',(-2.1,y+6.3,Z0+.01),2.4,1.7); put('modern_wooden_cabinet/1k',(-2.5,y+3.6,Z0+.012),1.57,1); put('bronze_whale_statue/1k',(-2.5,y+3.2,Z0+.69),1.2,.5); put('decorative_book_set_01/1k',(-2.5,y+4.0,Z0+.69),1.57,1) if glob.glob(A+'ph-models-*/decorative_book_set_01/1k/*.gltf') else None
    lathe([(.14,0),(.15,.01),(.01,.02),(.01,1.45)],(2.95,y+6.55,Z0+.012),metal,32); lathe([(.20,0),(.15,.30),(.149,.30),(.199,0)],(2.95,y+6.55,Z0+1.36),emi('shade',(1,.72,.45),2.2),40); area((2.95,y+6.55,Z0+1.5),(2.95,y+6.55,0),.2,.2,45)
    cx,cy=crowd_cam(6); screen('home',(3.35,y+3.75,Z0+1.30),1.22,.703,(cx-3.35,cy-(y+3.75)),.0); q=math.atan2(cx-3.35,-(cy-y-3.75)); rbox((3.37,y+3.79,Z0+.012),(.6,.4,.02),metal,q,.005); rbox((3.37,y+3.79,Z0+.03),(.06,.05,1.0),metal,q,.004)
    who('Adults/Male_Adult_03','m_idle_waiting_01',10,2.0,y+4.35,(cx,cy),{},name='casa')
    LT=5 in ONLY # two full rooms at once: fewer kinds of plants outside
    # the garden: stone terrace, olive-like trees, low shrubs, the evening sky
    box(XL-1.5,XR+1.5,e+.05,e+4.6,Z0-.3,Z0-.02,slab,.01); G0=.9
    for x,yy,p,s,r in((-3.6,7.5,'island_tree_01/1k',1.3,.5),(6.4,8.2,'island_tree_02/1k',1.5,2.0),(1.6,13,'island_tree_01/1k',1.7,3.5),(-9,15,'island_tree_02/1k',1.9,1),(13,14,'island_tree_01/1k',1.9,4)):
        if LT: p='island_tree_01/1k'
        put(p,(x,e+yy,G0-.1),r,s,center=True); spot((x+.8,e+yy-1.6,G0+.2),(x,e+yy,G0+4),900,1.2)
    area((1,e+9,G0+11),(1,e+9,0),16,10,1300,(.45,.58,1)); area((2,e+2.2,Z0+3.0),(2,e+5,Z0),6,.3,260,(1,.78,.55))
    for i in range(90): x=rnd.uniform(-14,18); yy=rnd.uniform(5.0,26); a,b=SH_[1 if LT else i%3]; put(a,(x,e+yy,G0-.05),rnd.random()*6.28,rnd.uniform(.7,1.3)*(1.6 if 'rooibos' in a else 1),part=rnd.randrange(b))
    for i in range(7): put('namaqualand_boulder_04/2k',(rnd.uniform(-8,12),e+rnd.uniform(5.5,10),G0-.25),rnd.random()*6,rnd.uniform(.35,.8),center=True)
# hall
if -1 in ONLY: who('Professions/Business_Female_01','f_idle_neutral_01',10,3.05,4.9,(1.3,1.5),{},name='hall',key=60)
if -1 in ONLY: screen('dir',(.35+0,8.55,Z0+1.45),.01,.01,(0,-1),frame=False) if 0 else screen('dir',(2.62,8.42,Z0+1.55),.72,1.234,(0,-1))
json.dump(dict(screens=SCREENS,people=PEOPLE),open('/home/claude/work/real/out/walk-scene%s.json'%os.environ.get('ROOMS','').replace(',','_'),'w'))
