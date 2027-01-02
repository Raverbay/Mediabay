import bpy,math,random,os,sys,glob
from mathutils import Vector,Matrix,noise
import addon_utils
bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('io_scene_gltf2')
D=bpy.data; S=bpy.context.scene; C=bpy.context; A='/home/claude/work/assets/'; rnd=random.Random(4); LAND=os.environ.get('LAND','1')=='1'; sys.path.insert(0,'/home/claude/work/real')
def link(o): S.collection.objects.link(o); return o
def mat(n):
    m=D.materials.new(n); m.use_nodes=True; return m,m.node_tree.nodes,m.node_tree.links,m.node_tree.nodes['Principled BSDF']
def tex(n,scale=.25,tint=(1,1,1),rough=None,rot=0,nor=.7,bright=1.0,box=True):
    f=glob.glob(A+f'ph-textures-*/{n}/2k')[0]; m,N,L,b=mat(n+str(scale)+str(tint)); co=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(scale,)*3; mp.inputs['Rotation'].default_value=rot if isinstance(rot,tuple) else (0,0,rot); L.new(co.outputs['Object'],mp.inputs[0])
    def im(k,nc):
        q=(glob.glob(f'{f}/*{k}*') or glob.glob(f'{f}/*col*'))[0]; i=N.new('ShaderNodeTexImage'); i.image=D.images.load(q,check_existing=True); i.projection='BOX'; i.projection_blend=.15
        if nc: i.image.colorspace_settings.name='Non-Color'
        L.new(mp.outputs[0],i.inputs[0]); return i
    d=im('diff',0); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; L.new(d.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(*[t*bright for t in tint],1); L.new(mx.outputs[2],b.inputs['Base Color'])
    r=im('rough',1); 
    if rough: mr=N.new('ShaderNodeMapRange'); mr.inputs[3].default_value,mr.inputs[4].default_value=rough; L.new(r.outputs[0],mr.inputs[0]); L.new(mr.outputs[0],b.inputs['Roughness'])
    else: L.new(r.outputs[0],b.inputs['Roughness'])
    nm=N.new('ShaderNodeBump'); nm.inputs['Strength'].default_value=nor*.5; nm.inputs['Distance'].default_value=.01; L.new(d.outputs[0],nm.inputs['Height']); L.new(nm.outputs[0],b.inputs['Normal']); return m
def plain(n,c,r=.5,metal=0,**k):
    m,N,L,b=mat(n); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=metal; return m
def emi(n,c,s):
    m,N,L,b=mat(n); b.inputs['Base Color'].default_value=(0,0,0,1); b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=s; LAMPM.append((b.inputs['Emission Strength'],s)); return m
LAMPM=[]; LAMPS=[]
def box(x0,x1,y0,y1,z0,z1,m,bev=.006,name='b'):
    me=D.meshes.new(name); v=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)]; me.from_pydata(v,[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]); me.materials.append(m); o=link(D.objects.new(name,me))
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=2
    return o
def area(p,to,sx,sy,w,c=(1,.845,.67),spread=180):
    l=D.lights.new('a','AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.energy=w; l.color=c; l.spread=math.radians(spread); o=link(D.objects.new('a',l)); o.location=p; o.rotation_euler=(Vector(to)-Vector(p)).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; o.visible_glossy=False; LAMPS.append(o); return o
LIB={}
def load(path):
    if path in LIB: return LIB[path]
    b=set(D.objects); sl=glob.glob(A+f'ph-models-slim/{path}/*.gltf'); bpy.ops.import_scene.gltf(filepath=(sl or glob.glob(A+f'ph-models-[!s]*/{path}/*.gltf'))[0]); C.view_layer.update(); r=[]
    for o in [o for o in D.objects if o not in b]:
        if o.type=='MESH': r.append((o.data,o.matrix_world.copy()))
    for o in [o for o in D.objects if o not in b]: D.objects.remove(o)
    for me,_ in r:
        for m in me.materials:
            if not m or not m.node_tree or m.get('g'): continue
            m['g']=1; N=m.node_tree.nodes; L=m.node_tree.links; b=next((n for n in N if n.type=='BSDF_PRINCIPLED'),None)
            if not b: continue
            k=(.5,.34,1.10) if any(q in path for q in('namaqua','boulder','rock')) else (.5,.72,1.0) if any(q in path for q in('tree','searsia','rooibos')) else None
            if k and b.inputs['Base Color'].links:
                h=N.new('ShaderNodeHueSaturation'); h.inputs['Hue'].default_value,h.inputs['Saturation'].default_value,h.inputs['Value'].default_value=k; l=b.inputs['Base Color'].links[0].from_socket; L.new(l,h.inputs['Color']); out=h.outputs[0]
                if k[1]<.5: # wet and dark near the water
                    g=N.new('ShaderNodeNewGeometry'); z=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'],z.inputs[0]); q=N.new('ShaderNodeMapRange'); q.inputs[1].default_value=.10; q.inputs[2].default_value=.42; q.inputs[3].default_value=.30; q.inputs[4].default_value=1; L.new(z.outputs[2],q.inputs[0]); x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; L.new(out,x.inputs[6]); L.new(q.outputs[0],x.inputs[7]); out=x.outputs[2]
                    q2=N.new('ShaderNodeMapRange'); q2.inputs[1].default_value=.10; q2.inputs[2].default_value=.40; q2.inputs[3].default_value=.16; q2.inputs[4].default_value=.85; L.new(z.outputs[2],q2.inputs[0]); L.new(q2.outputs[0],b.inputs['Roughness'])
                L.new(out,b.inputs['Base Color'])
    for me,_ in r: me.use_fake_user=True
    LIB[path]=r; return r
def put(path,loc,rot=0,s=1,part=None,tilt=(0,0),center=False):
    if not LAND and loc[1]<60 and ('namaqualand' in path or 'island_tree' in path or 'searsia' in path or 'rooibos' in path): return
    for i,(me,mw) in enumerate(load(path)):
        if part is not None and i!=part: continue
        o=link(D.objects.new('p',me)); M=mw.copy()
        if center or part is not None: M.translation=Vector((0,0,0))
        s_=s if isinstance(s,tuple) else (s,)*3
        o.matrix_world=Matrix.Translation(loc)@Matrix.Rotation(rot,4,'Z')@Matrix.Rotation(tilt[0],4,'X')@Matrix.Rotation(tilt[1],4,'Y')@Matrix.Diagonal((*s_,1))@M
# ---------- materials
roofc=tex('concrete_layers_02',.28,bright=1.35,nor=1.0); wallc=tex('concrete_wall_009',.33,bright=1.05); slab=tex('concrete_wall_009',.25,(1,.97,.93),bright=.85); floor=tex('concrete_floor_worn_001',.35,(1,.93,.84),(.12,.30),bright=2.0,nor=.25); oak=tex('oak_wood_planks',.42,(.88,.90,.93),bright=1.12,nor=.5,rot=(0,0,math.pi/2)); walnut=tex('walnut_veneer',.5,(.66,.58,.52),(.30,.5),nor=.4); deck=tex('hinoki_planks',.55,(.66,.58,.52),nor=1.0); metal=plain('metal',(.016,.016,.018),.38,.9); white=plain('white',(.72,.70,.66),.75); brass=plain('brass',(.50,.34,.16),.28,1)
def glassm():
    m=D.materials.new('glass'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear(); t=N.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(.93,.96,.95,1); g=N.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=0; f=N.new('ShaderNodeFresnel'); f.inputs[0].default_value=1.5; x=N.new('ShaderNodeMixShader'); o=N.new('ShaderNodeOutputMaterial'); mm=N.new('ShaderNodeMath'); mm.operation='MULTIPLY'; mm.inputs[1].default_value=1.0; L.new(f.outputs[0],mm.inputs[0]); L.new(mm.outputs[0],x.inputs[0]); L.new(t.outputs[0],x.inputs[1]); L.new(g.outputs[0],x.inputs[2]); L.new(x.outputs[0],o.inputs[0]); return m
glass=glassm()
# ---------- pavilion: floor 1.55, ceiling 4.75
Z0,Z1=1.55,4.75; X0,X1,Y0,Y1=-11,11,0,9
box(-13.2,13.6,-3.4,11,Z0-.42,Z0,slab,.012,'platform'); box(-13.9,13.4,-2.9,11.4,Z1+.10,Z1+.62,roofc,.014,'roof'); soffit=tex('oak_wood_planks',.62,(.58,.62,.66),bright=1.05,nor=.5,rot=(0,0,math.pi/2)); box(-13.7,13.2,-2.7,11.2,Z1+.02,Z1+.10,soffit,.002,'soffit')
box(X0,X1,Y0,Y1,Z0,Z0+.012,floor,0,'floor')
box(-4.2,-1.1,8.6,9,Z0,Z1+.02,walnut,0,'back'); box(2.1,10.6,8.6,9,Z0,Z1+.02,walnut,0,'back'); box(-1.1,2.1,8.6,9,Z0+2.75,Z1+.02,walnut,0,'back'); box(10.6,11,2.2,9,Z0,Z1+.02,wallc,0,'side'); box(-11,-9.0,8.7,9,Z0,Z1+.02,wallc,0); box(-9.0,-4.2,8.7,9,Z0,Z1+.02,oak,0)
for k in range(75):
    x=-4.15+k*.197; box(x,x+.045,8.50,8.60,Z0+(2.77 if -1.13<x+.022<2.13 else .02),Z1,walnut,.003)
for a in((-1.16,-1.1,8.46,9.3,Z0,Z0+2.78),(2.1,2.16,8.46,9.3,Z0,Z0+2.78),(-1.16,2.16,8.46,9.3,Z0+2.75,Z0+2.81)): box(*a,metal,.003)
# glass and slender frames
def pane(x0,y0,x1,y1): 
    me=D.meshes.new('g'); me.from_pydata([(x0,y0,Z0+.03),(x1,y1,Z0+.03),(x1,y1,Z1),(x0,y0,Z1)],[],[(0,1,2,3)]); me.materials.append(glass); link(D.objects.new('glass',me))
n=9; w=(X1-X0)/n
for i in range(n):
    if i==5: continue # the open door
    pane(X0+i*w,Y0,X0+(i+1)*w,Y0)
pane(X0+5*w+1.9,Y0+.09,X0+6*w+1.9,Y0+.09)
for i in range(n+1): x=X0+i*w; box(x-.022,x+.022,-.05,.05,Z0,Z1+.02,metal,.002)
for i in range(4): pane(X0,Y0+i*2.2,X0,Y0+(i+1)*2.2); box(X0-.05,X0+.05,Y0+(i+1)*2.2-.022,Y0+(i+1)*2.2+.022,Z0,Z1+.02,metal,.002)
for a in((X0,X1,-.05,.05),(X0-.05,X0+.05,0,8.8)): box(*a,Z0,Z0+.05,metal,.002); box(*a,Z1-.04,Z1+.02,metal,.002)
# ---------- inside
warm=emi('warm',(1,.68,.38),22); soft=emi('soft',(1,.74,.48),6)
box(3.6,8.2,5.4,6.2,Z0,Z0+1.06,walnut,.006); box(3.45,8.35,5.25,6.35,Z0+1.06,Z0+1.12,wallc,.006); box(3.7,8.1,5.36,5.385,Z0+.05,Z0+.07,soft,0)
for x in(4.6,5.9,7.2):
    box(x-.004,x+.004,5.796,5.804,Z0+2.05,Z1,metal,0)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.15,location=(x,5.8,Z0+1.95),segments=40,ring_count=24); o=C.object; o.data.materials.append(emi('globe',(1,.76,.50),9)); bpy.ops.object.shade_smooth()
box(-9.6,-9.55,2.2,6.8,Z1-.36,Z1-.32,warm,0); box(-8.7,-1.5,8.40,8.42,Z0+3.02,Z0+3.05,warm,0)
# shelves with objects, a large framed picture, seats
for z in(.75,1.35,1.95): box(-8.6,-1.6,8.18,8.60,Z0+z,Z0+z+.035,metal,.002)
for k in range(26):
    z=(.785,1.385,1.985)[k%3]; x=-8.4+rnd.random()*6.3; r=rnd.random()
    if r<.45: put(f'ceramic_vase_0{1+k%4}/1k',(x,8.35,Z0+z),rnd.random()*6,1.0)
    else:
        for j in range(rnd.randint(4,9)): h=.20+rnd.random()*.10; box(x+j*.033,x+j*.033+.027,8.24,8.24+.17,Z0+z,Z0+z+h,plain('bk%d%d'%(k,j),[(.55,.50,.42),(.10,.16,.18),(.45,.16,.08),(.62,.60,.56),(.08,.08,.09)][rnd.randrange(5)],.7),.002)
put('mid_century_lounge_chair/1k',(-7.9,3.4,Z0+.01),2.4); put('mid_century_lounge_chair/1k',(-5.6,3.2,Z0+.01),-2.5); put('modern_coffee_table_01/1k',(-6.8,4.9,Z0+.01),1.4); put('modern_arm_chair_01/1k',(-7.9,6.3,Z0+.01),.6); put('modern_arm_chair_01/1k',(-5.5,6.4,Z0+.01),-.7)
put('potted_plant_01/1k',(-9.9,7.6,Z0+.01),.5,1.9); put('potted_plant_01/1k',(3.55,7.75,Z0+.01),2.5,1.5); put('potted_plant_02/1k',(9.7,1.2,Z0+.01),1,1.5); put('ceramic_vase_02/1k',(4.1,5.8,Z0+1.12),0,1.1)
rug=plain('rug',(.30,.27,.23),.95); pass
TX,TY=-2.6,5.3; put('round_wooden_table_01/1k',(TX,TY,Z0+.01),0,(1.0,1.0,.76))
for a in range(4): put('modern_arm_chair_01/1k',(TX+1.3*math.cos(a*math.pi/2+.5),TY+1.3*math.sin(a*math.pi/2+.5),Z0+.01),a*math.pi/2+.5-math.pi/2+math.pi)
# ---------- outside: steps, deck furniture, sign
for k in range(5): box(.2,4.6,-4.0-k*.42,-3.4-k*.42+.2,Z0-.16-k*.30-.12,Z0-.16-k*.30,slab,.01)
for k in range(5): box(.25,4.55,-3.4-k*.42-.40,-3.4-k*.42-.392,Z0-.16-k*.30-.05,Z0-.16-k*.30-.035,soft,0) if 0 else None
put('outdoor_table_chair_set_01/1k',(-9.2,-1.9,Z0),.3,1.0)
f=D.fonts.load('/home/claude/work/real/sign.ttf'); cu=D.curves.new('sg','FONT'); cu.body='MediaBay'; cu.font=f; cu.size=.50; cu.extrude=.022; so=link(D.objects.new('sg',cu)); so.location=(-13.1,-2.955,Z1+.22); so.rotation_euler=(math.pi/2,0,0); cu.materials.append(emi('sign',(1,.90,.76),3.2))
# ---------- lamps
for x in(-9.3,-6.8,-2,.6,3.2,5.8,8.6):
    for y in(2.2,5.6): area((x,y,Z1-.02),(x,y,0),.22,.22,150,spread=120)
area((-5.1,8.0,Z1-.05),(-5.1,8.7,Z0+1),6.8,.10,330); area((.5,8.1,Z1-.05),(.5,8.55,Z0+2.9),3,.10,90); area((6,8.0,Z1-.05),(6,8.55,Z0+1),4,.10,230)
for x in(-10,-6,-2,2,6,10): area((x,-1.5,Z1),(x,-1.5,0),.16,.16,34,spread=100)
area((-12.4,4,Z1),(-12.4,4,0),.16,4,20,spread=110)
area((0,-3.3,Z0-.46),(0,-4.1,0),24,.05,90,spread=160) # a line of light under the platform
def spot(p,to,w,ang,c=(1,.76,.51)):
    l=D.lights.new('s','SPOT'); l.energy=w; l.spot_size=ang; l.spot_blend=.8; l.color=c; l.shadow_soft_size=.06; o=link(D.objects.new('s',l)); o.location=p; o.rotation_euler=(Vector(to)-Vector(p)).to_track_quat('-Z','Y').to_euler(); LAMPS.append(o)
for k in range(5): area((2.4,-3.62-k*.42+.03,Z0-.16-k*.30-.13),(2.4,-4.4-k*.42,Z0-1.4-k*.3),4.2,.03,7,spread=150)
for p,to,w in(((-15.0,2.6,1.3),(-16.2,5.5,5.5),420),((15.6,2.8,1.3),(16.4,6.5,5.5),420),((-18.5,-.5,1.2),(-20,10,5),380),((13.2,11.6,2),(12,17,7),380),((-12.6,1.5,1.2),(-14.5,7.5,2.6),260),((-9.5,-4.4,.35),(-8,1.5,.5),90),((9.6,-5.2,.35),(9,1.5,.5),90),((-3,-3.9,.3),(-3,2,.6),60)): spot(p,to,w,1.1)
# ---------- land
def H(x,y):
    n=noise.noise(Vector((x*.035,y*.035,1)))*3.2+noise.noise(Vector((x*.11,y*.11,5)))*1.1+noise.noise(Vector((x*.4,y*.4,9)))*.28+noise.noise(Vector((x*1.3,y*1.3,3)))*.08
    shore=-1.5+6*math.sin(x*.07+.6)*max(0,(abs(x)-13)/20); d=y-shore-3
    if not LAND and y>58 and -24<x<28: return min(.9+max(0,y-80)*.16+max(0,abs(x-2)-15)*.25,9)
    if -4.6<x<8.6 and 8<y<82: return min(.9,-1.6+d*.3)
    h=-1.6+ (d*.55 if d<3 else 1.65+(d-3)*.085+max(0,d-30)*.10)+n*min(1,max(.15,(abs(x)-9)/10 if y<12 else (y-10)/12)); return min(h,1.05) if -14<x<14.5 and -3<y<11.6 else h
GX,GY=260,200; V=[]; F_=[]
for j in range(GY):
    for i in range(GX): x=-75+150*i/(GX-1); y=-14+114*(j/(GY-1))**1.5; V.append((x,y,H(x,y)))
for j in range(GY-1):
    for i in range(GX-1): a=j*GX+i; F_.append((a,a+1,a+GX+1,a+GX))
me=D.meshes.new('land'); me.from_pydata(V,[],F_); me.polygons.foreach_set('use_smooth',[True]*len(F_)); me.materials.append(tex('rock_08',.16,(.62,.60,.46),bright=.62,nor=1.6)); link(D.objects.new('land',me))
def rock(k,x,y,s,z=None,r=None,t=0):
    p=[('namaqualand_boulder_03/2k',0),('namaqualand_boulder_04/2k',0),('namaqualand_cliff_01/2k',0),('rock',0)][k][0]; put(p,(x,y,(H(x,y) if z is None else z)),rnd.random()*6.28 if r is None else r,s,tilt=(t,rnd.uniform(-.15,.15)),center=True)
for x,y,r,sc,z in((-17.5,-1.2,.5,.62,-1.7),(-4.5,1.5,3.3,.62,-2.35),(9.5,1.2,.15,.60,-2.3),(18.5,.5,2.9,.66,-1.7),(-29,1,.3,.8,-1.8),(31,1,3.4,.85,-2)): put('namaqualand_cliff_02/2k',(x,y,z),r,sc,center=True)
for x,y,r,sc,z in((-14.6,-3.2,1.2,.55,-.7),(13.9,-3.0,4.1,.6,-.8)): put('namaqualand_cliff_01/2k',(x,y,z),r,sc,center=True)
for x,y,k,s,z in [(-16.6,-5.2,1,1.5,-.9),(-18.9,-4.1,0,1.0,-.6),(-13.1,-5.9,0,.72,-.55),(-11.9,-4.9,1,.50,-.35),(-12.2,-6.9,1,.34,-.25),(-8.1,-4.6,0,.62,-.55),(-7.0,-5.0,1,.30,-.2),(-2.9,-4.3,1,.55,-.6),(6.9,-4.7,1,.72,-.5),(8.3,-5.5,0,.40,-.3),(11.3,-4.9,0,.9,-.55),(14.9,-5.0,1,1.3,-.75),(17.0,-4.0,0,1.25,-.5),(20.9,-3.3,1,2.0,-.7),(22.5,-5.6,0,.55,-.4),(-23,-4.6,0,1.7,-.7),(-26.5,-3,1,2.2,-.6),(26.5,-3.5,0,2.4,-.6),(-21.2,-7.6,1,.5,-.35),(5.4,-6.6,0,.28,-.2)]: rock(k,x,y,s,z)
for i in range(46 if LAND else 0):
    x=rnd.uniform(-60,60); y=rnd.uniform(6,60)
    if -16<x<16 and y<15 or -7<x<11 and y<84: continue
    rock(rnd.randrange(2),x,y,rnd.uniform(.5,1.7),H(x,y)-.35)
for x,y,r in((-34,22,.4),(33,26,2.6)): put('namaqualand_cliff_02/2k',(x,y,H(x,y)-2.2),r,.9,center=True)
# ---------- plants
SH=[('searsia_burchellii/1k',3),('searsia_lucida/1k',5),('wild_rooibos_bush/1k',5)]
def shrub(x,y,s=1,k=None):
    p,m=SH[rnd.choice((0,1,1,2,2)) if k is None else k]; put(p,(x,y,H(x,y)-.05),rnd.random()*6.28,s*(1.6 if 'rooibos' in p else 1),part=rnd.randrange(m))
for i in range(2600 if LAND else 0):
    y=3+85*rnd.random()**1.25; x=rnd.uniform(-22-y,22+y)
    if -15<x<15.5 and y<13.2 or -4.8<x<8.8 and y<82: continue
    if H(x,y)<.55: continue
    shrub(x,y,rnd.uniform(.7,1.5))
for x,y,p,s,r in((-16.2,5.5,'island_tree_01/1k',1.45,1),(16.2,6.5,'island_tree_02/1k',1.75,2.2),(-20.5,12,'island_tree_02/1k',1.7,4),(10.5,14.6,'island_tree_01/1k',1.55,3.6),(-6,15.5,'island_tree_02/1k',1.6,.6),(22.5,11,'island_tree_01/1k',1.5,5.2),(12,17,'island_tree_01/1k',1.6,2),(-31,15,'island_tree_01/1k',1.6,0),(34,15,'island_tree_02/1k',1.9,1)): put(p,(x,y,H(x,y)-.1),r,s,center=True)
for x,y in((-14.3,1.2),(-14.6,8),(15.2,1.0),(15.0,10),(-14.0,-2.2),(14.6,-1.9),(-16,2.5),(17.6,3)): shrub(x,y,rnd.uniform(.7,1.1),rnd.choice((1,2)))
exec(open('/home/claude/work/real/rooms.py').read())
exec(open('/home/claude/work/real/decor.py').read())
# distant coast
for (yy,amp,sd,c) in((520,46,3,(.05,.058,.075)),(1100,95,8,(.10,.11,.14))):
    V=[];F_=[]; N_=300
    for i in range(N_): x=-1400+2800*i/(N_-1); h=max(-4,amp*(.15+noise.noise(Vector((x*.0028,sd,0)))*.9+noise.noise(Vector((x*.011,sd,4)))*.22+noise.noise(Vector((x*.05,sd,7)))*.05)*(1 if sd==8 else min(1,max(0,abs(x-160)/420))));  V+=[(x,yy,-5),(x,yy+h*1.5,h)]
    for i in range(N_-1): F_.append((2*i,2*i+2,2*i+3,2*i+1))
    me=D.meshes.new('far'); me.from_pydata(V,[],F_); me.materials.append(plain('far%d'%sd,c,1)); link(D.objects.new('far',me))
# ---------- sea
m,N,L,b=mat('sea'); b.inputs['Base Color'].default_value=(.006,.022,.030,1); b.inputs['Roughness'].default_value=.035; b.inputs['IOR'].default_value=1.333
co=N.new('ShaderNodeNewGeometry'); last=None
for sc,st,dist,asp in((.22,.55,.16,1.9),(.9,.45,.045,1.6),(3.6,.35,.012,1.3)):
    mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(sc/asp,sc,sc); mp.inputs['Rotation'].default_value=(0,0,.25); L.new(co.outputs['Position'],mp.inputs[0]); q=N.new('ShaderNodeTexNoise'); q.inputs['Detail'].default_value=3; q.inputs['Roughness'].default_value=.45; q.inputs['Scale'].default_value=1; L.new(mp.outputs[0],q.inputs['Vector']); u=N.new('ShaderNodeBump'); u.inputs['Strength'].default_value=st; u.inputs['Distance'].default_value=dist; L.new(q.outputs[0],u.inputs['Height'])
    if last: L.new(last.outputs[0],u.inputs['Normal'])
    last=u
L.new(last.outputs[0],b.inputs['Normal'])
me=D.meshes.new('sea'); me.from_pydata([(-3000,-200,0),(3000,-200,0),(3000,4000,0),(-3000,4000,0)],[],[(0,1,2,3)]); me.materials.append(m); sea=link(D.objects.new('sea',me)); sea.pass_index=1
# ---------- sky
def sky(n,rot,see=.11,fill=.32,top=(.30,.40,.66),sat=1.0):
    w=D.worlds.new('w'); S.world=w; w.use_nodes=True; N=w.node_tree.nodes; L=w.node_tree.links; e=N.new('ShaderNodeTexEnvironment'); e.image=D.images.load(A+'ph-skies/belfast_sunset_puresky/belfast_sunset_puresky_2k.hdr',check_existing=True); e.interpolation='Cubic'; co=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,math.radians(rot)); wn=N.new('ShaderNodeTexWhiteNoise'); wn.noise_dimensions='3D'; wv=N.new('ShaderNodeVectorMath'); wv.operation='SCALE'; wv.inputs['Scale'].default_value=9173.; L.new(co.outputs['Generated'],wv.inputs[0]); L.new(wv.outputs[0],wn.inputs['Vector']); a1=N.new('ShaderNodeVectorMath'); a1.operation='MULTIPLY_ADD'; a1.inputs[1].default_value=(.011,)*3; a1.inputs[2].default_value=(-.0055,)*3; L.new(wn.outputs['Color'],a1.inputs[0]); a2=N.new('ShaderNodeVectorMath'); L.new(co.outputs['Generated'],a2.inputs[0]); L.new(a1.outputs[0],a2.inputs[1]); L.new(a2.outputs[0],mp.inputs[0]); L.new(mp.outputs[0],e.inputs[0]); h=N.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value=sat; L.new(e.outputs[0],h.inputs['Color'])
    z=N.new('ShaderNodeSeparateXYZ'); L.new(co.outputs['Generated'],z.inputs[0]); q=N.new('ShaderNodeMapRange'); q.interpolation_type='SMOOTHSTEP'; q.inputs[1].default_value=.02; q.inputs[2].default_value=.50; L.new(z.outputs[2],q.inputs[0]); g=N.new('ShaderNodeMix'); g.data_type='RGBA'; g.inputs[6].default_value=(1,1,1,1); g.inputs[7].default_value=(*top,1); L.new(q.outputs[0],g.inputs[0]); x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; L.new(h.outputs[0],x.inputs[6]); L.new(g.outputs[2],x.inputs[7])
    b=N['Background']; L.new(x.outputs[2],b.inputs[0]); lp=N.new('ShaderNodeLightPath'); m=N.new('ShaderNodeMix'); m.inputs[2].default_value=see; m.inputs[3].default_value=fill; L.new(lp.outputs['Is Diffuse Ray'],m.inputs[0]); L.new(m.outputs[0],b.inputs[1])
def cam(p,to,fov,shift=0,name='c'):
    c=D.cameras.new(name); o=link(D.objects.new(name,c)); o.location=p; o.rotation_euler=(Vector(to)-Vector(p)).to_track_quat('-Z','Y').to_euler(); c.sensor_fit='VERTICAL'; c.angle_y=math.radians(fov); c.shift_y=shift; c.clip_end=9000; S.camera=o; return o
if LAND: S.render.use_simplify=True; S.cycles.texture_limit_render='1024'; S.render.simplify_subdivision_render=1
def lamps(k):
    for o in LAMPS: o.hide_render=k==0
    for i,v in LAMPM: i.default_value=v*k
def render(f,w,h,spp,exp=0):
    S.render.engine='CYCLES'; c=S.cycles; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.02; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=8; c.diffuse_bounces=3; c.glossy_bounces=4; c.transparent_max_bounces=16; c.sample_clamp_indirect=4; c.caustics_reflective=False; c.caustics_refractive=False; S.render.resolution_x=w; S.render.resolution_y=h; S.render.use_persistent_data=False; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=exp; S.render.filepath=f; bpy.ops.render.render(write_still=True)

def depth(f,w,h,K=16.):
    """distance and water, for the movement in the browser: R = K/distance, G = sea"""
    S.render.engine='CYCLES'; S.view_layers[0].use_pass_z=False; m=D.materials.new('dz'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear(); e=N.new('ShaderNodeEmission'); o=N.new('ShaderNodeOutputMaterial'); c=N.new('ShaderNodeCombineColor'); q=N.new('ShaderNodeCameraData'); d=N.new('ShaderNodeMath'); d.operation='DIVIDE'; d.inputs[0].default_value=K; L.new(q.outputs['View Distance'],d.inputs[1]); L.new(d.outputs[0],c.inputs[0]); i=N.new('ShaderNodeObjectInfo'); z=N.new('ShaderNodeSeparateColor'); L.new(i.outputs['Color'],z.inputs[0]); L.new(z.outputs[1],c.inputs[1]); L.new(c.outputs[0],e.inputs[0]); L.new(e.outputs[0],o.inputs[0])
    for q in S.objects: q.color=(0,1 if q is sea else 0,0,1)
    w0=S.world; S.world=D.worlds.new('k'); S.world.use_nodes=True; S.world.node_tree.nodes['Background'].inputs[1].default_value=0; C.view_layer.material_override=m; c=S.cycles; c.samples=4; c.use_denoising=False; S.view_settings.view_transform='Raw'; S.view_settings.look='None'; S.view_settings.exposure=0; S.render.image_settings.color_depth='16'; S.render.resolution_x=w; S.render.resolution_y=h; S.render.filepath=f; lamps(0); bpy.ops.render.render(write_still=True); C.view_layer.material_override=None; S.world=w0; S.render.image_settings.color_depth='8'
