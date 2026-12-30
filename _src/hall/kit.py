import bpy, math, random, os
from mathutils import Vector, Matrix
D=bpy.data; OUT='/home/claude/work/render/out/'; os.makedirs(OUT,exist_ok=True)
FONT='/home/claude/work/render/archivo.ttf'
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.device='CPU'; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.max_bounces=8; c.diffuse_bounces=3; c.glossy_bounces=4; c.transmission_bounces=6; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=6; s.render.use_persistent_data=True; s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'; w=D.worlds.new('w'); s.world=w; return s
def link(o): bpy.context.scene.collection.objects.link(o); return o
def nodes(m): m.use_nodes=True; return m.node_tree
def pbr(name,color,rough=.5,metal=0,**k):
    m=D.materials.new(name); t=nodes(m); b=t.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*color,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m
def lathe(name,prof,mat,seg=160,smooth=True,flute=0,amp=0):
    v=[];f=[];n=len(prof)
    for i in range(seg):
        a=2*math.pi*i/seg; k=1+ (amp*(abs(math.sin(a*flute/2))-.5) if flute else 0)
        for r,z in prof: v.append((math.cos(a)*r*k,math.sin(a)*r*k,z))
    for i in range(seg):
        j=(i+1)%seg
        for q in range(n-1): f.append((i*n+q,j*n+q,j*n+q+1,i*n+q+1))
    me=D.meshes.new(name); me.from_pydata(v,[],f); me.validate(); me.update(); o=link(D.objects.new(name,me)); me.materials.append(mat)
    import bmesh; b=bmesh.new(); b.from_mesh(me); bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-6); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); b.free()
    if smooth:
        for p in me.polygons: p.use_smooth=True
    return o
def arc(cx,cz,r,a0,a1,n=8): return [(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cz+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
def box(name,size,loc,mat,bev=.004,seg=4,rot=(0,0,0)):
    import bmesh; me=D.meshes.new(name); b=bmesh.new(); bmesh.ops.create_cube(b,size=1); bmesh.ops.scale(b,vec=size,verts=b.verts); b.to_mesh(me); b.free(); o=link(D.objects.new(name,me)); o.location=loc; o.rotation_euler=rot; me.materials.append(mat)
    if bev: m=o.modifiers.new('b','BEVEL'); m.width=bev; m.segments=seg; m.limit_method='ANGLE'
    for p in me.polygons: p.use_smooth=True
    return o
def tex(t,kind,**k):
    n=t.nodes.new(kind)
    for a,v in k.items(): n.inputs[a.replace('_',' ')].default_value=v
    return n
def ramp(t,fac,stops):
    r=t.nodes.new('ShaderNodeValToRGB'); e=r.color_ramp.elements
    while len(e)<len(stops): e.new(.5)
    for q,(p,c) in zip(e,stops): q.position=p; q.color=(*c,1) if len(c)==3 else c
    t.links.new(fac,r.inputs[0]); return r
def stone(kind):
    m=D.materials.new(kind); t=nodes(m); b=t.nodes['Principled BSDF']; L=t.links; co=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); L.new(co.outputs['Object'],mp.inputs[0])
    if kind=='travertino':
        mp.inputs['Scale'].default_value=(3,3,34); n=tex(t,'ShaderNodeTexNoise',Scale=3.2,Detail=9,Roughness=.62,Distortion=.5); L.new(mp.outputs[0],n.inputs['Vector']); r=ramp(t,n.outputs['Fac'],[(.28,(.50,.38,.26)),(.45,(.70,.59,.45)),(.58,(.80,.72,.60)),(.78,(.87,.81,.71))]); 
        mp2=t.nodes.new('ShaderNodeMapping'); mp2.inputs['Scale'].default_value=(9,9,42); L.new(co.outputs['Object'],mp2.inputs[0]); v=tex(t,'ShaderNodeTexNoise',Scale=6,Detail=5,Roughness=.7); L.new(mp2.outputs[0],v.inputs['Vector']); h=ramp(t,v.outputs['Fac'],[(.30,(0,0,0)),(.355,(1,1,1))]); mx=t.nodes.new('ShaderNodeMixRGB'); mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.62; L.new(r.outputs[0],mx.inputs[1]); L.new(h.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],b.inputs['Base Color']); bp=tex(t,'ShaderNodeBump',Strength=.55,Distance=.0016); L.new(h.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); b.inputs['Roughness'].default_value=.48
    elif kind=='ardesia':
        mp.inputs['Scale'].default_value=(5,5,16); n=tex(t,'ShaderNodeTexNoise',Scale=6,Detail=12,Roughness=.7,Distortion=.8); L.new(mp.outputs[0],n.inputs['Vector']); r=ramp(t,n.outputs['Fac'],[(.3,(.018,.022,.026)),(.55,(.045,.053,.060)),(.75,(.085,.097,.105))]); L.new(r.outputs[0],b.inputs['Base Color']); bp=tex(t,'ShaderNodeBump',Strength=.5,Distance=.0011); L.new(n.outputs['Fac'],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); b.inputs['Roughness'].default_value=.52
    else:
        n=tex(t,'ShaderNodeTexNoise',Scale=26,Detail=10,Roughness=.65); L.new(co.outputs['Object'],n.inputs['Vector']); r=ramp(t,n.outputs['Fac'],[(.3,(.36,.115,.055)),(.6,(.47,.165,.082)),(.8,(.56,.23,.13))]); L.new(r.outputs[0],b.inputs['Base Color']); n2=tex(t,'ShaderNodeTexNoise',Scale=240,Detail=4); L.new(co.outputs['Object'],n2.inputs['Vector']); bp=tex(t,'ShaderNodeBump',Strength=.25,Distance=.0008); L.new(n2.outputs['Fac'],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); b.inputs['Roughness'].default_value=.78
    return m
def metal(kind):
    c,r={'ottone':((.78,.53,.22),.23),'acciaio':((.74,.75,.76),.2),'nero':((.012,.013,.015),.38)}[kind]; m=pbr(kind,c,r,1 if kind!='nero' else .0); b=m.node_tree.nodes['Principled BSDF']; t=m.node_tree
    if kind!='nero':
        co=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(4,4,900); t.links.new(co.outputs['Object'],mp.inputs[0]); n=tex(t,'ShaderNodeTexNoise',Scale=3,Detail=3); t.links.new(mp.outputs[0],n.inputs['Vector']); bp=tex(t,'ShaderNodeBump',Strength=.05,Distance=.0004); t.links.new(n.outputs['Fac'],bp.inputs['Height']); t.links.new(bp.outputs[0],b.inputs['Normal'])
    else: b.inputs['Coat Weight'].default_value=.25
    return m
def lamp(st='travertino',me='ottone',on=1.0,apart=0.0,parent=None,cable=True,cap=True):
    """metres; 0.42 tall"""
    g=link(D.objects.new('lamp',None)); S,M=stone(st),metal(me); P=[]
    def part(name,lift,*os):
        e=link(D.objects.new(name,None)); e.parent=g; e.location.z=lift*apart
        for o in os: o.parent=e
        P.append(e); return e
    base=lathe('base',[(0,.0)]+[(.104,.0)]+arc(.108,.004,.004,-90,0,4)+[(.112,.03)]+[(.1085,.080)]+arc(.1045,.082,.004,0,90,5)+[(0,.086)],S,200)
    letters=[]
    cu=D.curves.new('t','FONT'); cu.body='FARO'; cu.font=D.fonts.load(FONT); cu.size=.0215; cu.extrude=.0007; cu.align_x='CENTER'; cu.space_character=1.12; cu.resolution_u=6; tmp=link(D.objects.new('t',cu)); dg=bpy.context.evaluated_depsgraph_get(); tm=D.meshes.new_from_object(tmp.evaluated_get(dg)); D.objects.remove(tmp)
    for v in tm.vertices:
        z=.032+v.co.y; r=.112-(z-.03)/.05*.0035+v.co.z*.5+.0001; a=-math.pi/2+v.co.x/.1105; v.co=(math.cos(a)*r,math.sin(a)*r,z)
    tm.materials.clear(); tm.materials.append(M); to=link(D.objects.new('sign',tm))
    part('base',0,base,to)
    part('collare',.055,lathe('collar',[(0,.086)]+[(.086,.086)]+arc(.0875,.0895,.0035,-90,0,4)+arc(.0875,.0965,.0035,0,90,4)+[(.079,.1)]+[(.079,.108),(0,.108)],M,160))
    em=D.materials.new('bulb'); t=nodes(em); b=t.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.95,.93,.88,1); b.inputs['Emission Color'].default_value=(1,.70,.40,1); b.inputs['Emission Strength'].default_value=11*on; b.inputs['Roughness'].default_value=.4
    part('luce',.125,lathe('bulb',[(0,.125),(.022,.125)]+arc(.022,.128,.003,-90,0,3)+arc(.022,.262,.003,0,90,3)+[(0,.265)],em,64),lathe('stem',[(0,.1),(.011,.1),(.011,.13),(0,.13)],M,40))
    gl=D.materials.new('opal'); t=nodes(gl); b=t.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.93,.90,.85,1); b.inputs['Roughness'].default_value=.24; b.inputs['Subsurface Weight'].default_value=0; b.inputs['Coat Weight'].default_value=.4; b.inputs['Coat Roughness'].default_value=.12; tr=t.nodes.new('ShaderNodeBsdfTranslucent'); tr.inputs[0].default_value=(1,.93,.84,1); mx=t.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value=.52; o=t.nodes['Material Output']; t.links.new(b.outputs[0],mx.inputs[1]); t.links.new(tr.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],o.inputs[0])
    part('vetro',.225,lathe('glass',[(.0760,.101)]+[(.0785,.101)]+[(.0800,.103)]+[(.0795,.2)]+[(.0775,.3285)]+[(.0765,.330),(.0745,.330)]+[(.0750,.3)]+[(.0760,.101)],gl,640,flute=36,amp=.042))
    if cap:
        dome=[(.0985*math.cos(math.radians(a))**.86 if a<90 else 0,.338+.046*math.sin(math.radians(a))) for a in range(0,91,4)]
        part('cappello',.345,lathe('cap',[(0,.322),(.072,.322),(.072,.331),(.0945,.331)]+arc(.0955,.3345,.0035,-90,0,4)[1:]+dome[1:],M,200),lathe('knob',[(0,.381)]+[(.0045,.381),(.0045,.387)]+arc(0,.3955,.0095,-60,90,14),M,64))
    if cable:
        cu=D.curves.new('c','CURVE'); cu.dimensions='3D'; sp=cu.splines.new('BEZIER'); pts=[(.02,.1,.007),(.06,.20,.004),(.30,.26,.004),(.62,.17,.004),(1.4,.36,.004)]; sp.bezier_points.add(len(pts)-1)
        for q,p in zip(sp.bezier_points,pts): q.co=p; q.handle_left_type=q.handle_right_type='AUTO'
        cu.bevel_depth=.0032; cu.bevel_resolution=4; co=link(D.objects.new('cable',cu)); cu.materials.append(pbr('cable',(.03,.03,.032),.6)); co.parent=g
    if on:
        for z in (.16,.23):
            l=D.lights.new('p','POINT'); l.energy=1.0*on; l.color=(1,.70,.42); l.shadow_soft_size=.024; lo=link(D.objects.new('p',l)); lo.location=(0,0,z); lo.parent=P[2]
    if parent: g.parent=parent
    return g
def area(loc,target,size,energy,color=(1,1,1),sy=None):
    l=D.lights.new('a','AREA'); l.energy=energy; l.color=color; l.size=size; l.shape='RECTANGLE' if sy else 'SQUARE'
    if sy: l.size_y=sy
    o=link(D.objects.new('a',l)); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def camera(loc,target,lens=70,fstop=None,focus=None,shift=(0,0)):
    c=D.cameras.new('c'); c.lens=lens; c.clip_start=.01; c.clip_end=4000; c.shift_x,c.shift_y=shift; o=link(D.objects.new('c',c)); o.location=loc; o.rotation_euler=(Vector(target)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o
    if fstop: c.dof.use_dof=True; c.dof.aperture_fstop=fstop; c.dof.focus_distance=(Vector(focus or target)-Vector(loc)).length
    return o
def world(color=(.5,.55,.6),k=.4):
    t=nodes(bpy.context.scene.world); b=t.nodes.get('Background') or t.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=(*color,1); b.inputs[1].default_value=k; o=t.nodes.get('World Output') or t.nodes.new('ShaderNodeOutputWorld'); t.links.new(b.outputs[0],o.inputs[0])
def render(name,w,h,spp=64,alpha=False):
    s=bpy.context.scene; s.render.resolution_x=w; s.render.resolution_y=h; s.cycles.samples=spp; s.render.film_transparent=alpha; f=s.render.image_settings; f.file_format='PNG'; f.color_mode='RGBA' if alpha else 'RGB'; f.color_depth='8'; s.render.filepath=OUT+name; import time; t=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',name,round(time.time()-t,1),flush=True)
