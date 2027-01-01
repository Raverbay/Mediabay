# the kitchen shown on the screen of the house, in four finishes
import os,sys; os.environ.update(LAND='0',ROOMS='6',NOPPL='1'); exec(open('/home/claude/work/real/scene2.py').read()); sky('b',246,.10,.46,top=(.30,.38,.60),sat=1.25)
y=RY[6]; X=6.6
for o in list(S.objects): # the simple furniture of the room leaves the place to the full kitchen
    if o.type=='MESH' and o.data.materials and (o.data.materials[0]==fr or (o.location.length<.01 and False)): D.objects.remove(o)
def rm(x0,y0,y1):
    for o in list(S.objects):
        if o.type!='MESH' or o.name.startswith(('glass','land','sea','far')): continue
        c=[o.matrix_world@Vector(v) for v in o.bound_box]; a=min(v.x for v in c); b=max(v.x for v in c); q=min(v.y for v in c); r=max(v.y for v in c)
        if a>x0 and q>y0 and r<y1 and b<XR+.05 and max(v.z for v in c)<Z1-.1: D.objects.remove(o)
C.view_layer.update()
for o in list(S.objects):
    v=o.matrix_world.translation
    if o.type=='MESH' and (o.name.startswith(('scr','fr')) or 3.0<v.x<3.9 and y+3.3<v.y<y+4.2): D.objects.remove(o)
rm(4.2,y-.05,y+4.6)
tile=tex('long_white_tiles',.9,(1,.98,.94),(.12,.35),bright=1.25,nor=.5); K0=y+.25; K1=y+4.25
for z0,z1 in((.10,.86),): [box(5.98,6.0,K0+i*.5+.004,K0+i*.5+.496,Z0+z0,Z0+z1,fr,.003) for i in range(6)]; box(6.0,X,K0,K0+3.0,Z0+z0,Z0+z1,black,0); box(6.05,X,K0,K0+3.0,Z0,Z0+.10,black,0)
box(5.95,X,K0,K0+3.0,Z0+.86,Z0+.90,wallc,.004); box(6.585,X,K0,K0+3.0,Z0+.90,Z0+1.50,tile,0)
for i in range(2): box(5.98,X,K0+3.02+i*.55,K0+3.56+i*.55,Z0+.08,Z0+2.45,fr,.004)
box(5.974,5.982,K0+3.55,K0+3.565,Z0+.9,Z0+1.5,brass,.002); [box(6.25,X,K0+i*.75+.003,K0+i*.75+.747,Z0+1.50,Z0+2.45,oak,.004) for i in range(4)]; box(6.27,6.31,K0+.05,K0+2.95,Z0+1.487,Z0+1.498,warm,0)
box(6.1,6.52,K0+1.75,K0+2.35,Z0+.9005,Z0+.904,black,.002) # hob
for a,b in((.25,1.9),(.25,2.2)): lathe([(.07,0),(.085,0)],(6.2,K0+b,Z0+.905),steel,30)
put('vintage_electric_kettle/1k',(6.3,K0+2.05,Z0+.905),.6,.9); lathe([(.013,0),(.013,.30)],(6.46,K0+.75,Z0+.90),brass,20); rbox((6.38,K0+.75,Z0+1.19),(.18,.022,.022),brass,0,.008)
box(6.12,6.44,K0+.5,K0+1.0,Z0+.9003,Z0+.9035,steel,.002)
for i,(m,h) in enumerate(((oil,.27),(green,.30),(amber,.25))): bottle((6.47,K0+1.25+i*.10,Z0+.90),m,h,black,None)
for i in range(3): put(f'ceramic_vase_0{1+i}/1k',(6.46,K0+.10+i*.14,Z0+.90),i,.55)
rbox((6.53,K0+1.60,Z0+.90),(.03,.26,.36),oak,0,.01); put('potted_plant_04/1k',(6.4,K0+2.75,Z0+.90),0,1.2)
# the island
box(4.35,5.15,K0+.45,K0+2.55,Z0+.08,Z0+.86,fr,.004); box(4.40,5.10,K0+.5,K0+2.5,Z0,Z0+.08,black,0); box(4.20,5.20,K0+.38,K0+2.62,Z0+.86,Z0+.91,wallc,.006)
for i in range(3): put('metal_stool_01/1k',(4.05,K0+.85+i*.65,Z0+.012),i,.80)
put('ceramic_vase_04/1k',(4.75,K0+2.25,Z0+.91),0,1.0); lathe([(.001,0),(.06,0),(.15,.06),(.17,.09),(.16,.09),(.06,.012),(.001,.01)],(4.7,K0+1.45,Z0+.91),cer,48)
for i,(a,b) in enumerate(((0,0),(.07,.03),(-.05,.06),(.01,-.07))): bpy.ops.mesh.primitive_uv_sphere_add(radius=.042,location=(4.7+a,K0+1.45+b,Z0+.97)); o=C.object; o.data.materials.append(plain('lem%d'%i,(.80,.45,.03),.45)); bpy.ops.object.shade_smooth()
for i in range(2): pendant(4.7,K0+1.0+i*1.0,Z0+1.95,.17,black,55)
area((5.55,K0+1.5,Z1-.03),(6.4,K0+1.5,Z0+.6),.3,3,150)
lamps(1); cam((2.15,y+4.45,Z0+1.52),(5.75,K0+1.45,Z0+1.10),40); w,h,s=map(int,sys.argv[1:4]); b=fr.node_tree.nodes['Principled BSDF']
for n,c in (('salvia',(.25,.31,.23)),('bianco',(.74,.72,.68)),('blu',(.045,.075,.14)),('rovere',None)):
    if len(sys.argv)>4 and n not in sys.argv[4]: continue
    if c: b.inputs['Base Color'].default_value=(*c,1)
    else:
        for o in S.objects:
            if o.type=='MESH' and len(o.data.materials) and o.data.materials[0]==fr: o.data.materials[0]=walnut
    render(f'/home/claude/work/real/out/kitchen-{n}.png',w,h,s,.15)
print('FINE')
