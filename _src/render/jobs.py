import sys; sys.path.insert(0,'/home/claude/work/render'); from kit import *
import json
from bpy_extras.object_utils import world_to_camera_view as wcv
Q=float(sys.argv[2]) if len(sys.argv)>2 else 1.0   # scale for proofs
def go(n,w,h,spp,alpha=False): render(n+('_p' if Q<1 else ''),int(w*Q),int(h*Q),int(spp if Q==1 else 20),alpha)
def img(path,rough=.5,emit=0):
    m=D.materials.new('img'); t=nodes(m); b=t.nodes['Principled BSDF']; i=t.nodes.new('ShaderNodeTexImage'); i.image=D.images.load(path); t.links.new(i.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough
    if emit: t.links.new(i.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=emit
    return m
def plane(name,w,h,loc,rot,mat):
    me=D.meshes.new(name); me.from_pydata([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[],[(0,1,2,3)]); uv=me.uv_layers.new(); 
    for l,c in zip(uv.data,[(0,0),(1,0),(1,1),(0,1)]): l.uv=c
    o=link(D.objects.new(name,me)); o.location=loc; o.rotation_euler=rot; me.materials.append(mat); return o
def wood(c1=(.30,.17,.085),c2=(.50,.32,.18),scale=(1.1,16,16)):
    m=D.materials.new('wood'); t=nodes(m); b=t.nodes['Principled BSDF']; co=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=scale; t.links.new(co.outputs['Object'],mp.inputs[0]); n=tex(t,'ShaderNodeTexNoise',Scale=2.4,Detail=11,Roughness=.62,Distortion=.7); t.links.new(mp.outputs[0],n.inputs['Vector']); r=ramp(t,n.outputs['Fac'],[(.3,c1),(.52,tuple((a+b)/2 for a,b in zip(c1,c2))),(.72,c2)]); t.links.new(r.outputs[0],b.inputs['Base Color']); bp=tex(t,'ShaderNodeBump',Strength=.18,Distance=.001); t.links.new(n.outputs['Fac'],bp.inputs['Height']); t.links.new(bp.outputs[0],b.inputs['Normal']); b.inputs['Roughness'].default_value=.46; return m
def plaster(c=(.72,.69,.64)):
    m=pbr('plaster',c,.9); t=m.node_tree; b=t.nodes['Principled BSDF']; co=t.nodes.new('ShaderNodeTexCoord'); n=tex(t,'ShaderNodeTexNoise',Scale=2.2,Detail=10,Roughness=.62); t.links.new(co.outputs['Object'],n.inputs['Vector']); r=ramp(t,n.outputs['Fac'],[(.3,tuple(v*.9 for v in c)),(.7,tuple(min(1,v*1.05) for v in c))]); t.links.new(r.outputs[0],b.inputs['Base Color']); n2=tex(t,'ShaderNodeTexNoise',Scale=30,Detail=8,Roughness=.7); t.links.new(co.outputs['Object'],n2.inputs['Vector']); bp=tex(t,'ShaderNodeBump',Strength=.12,Distance=.004); t.links.new(n2.outputs['Fac'],bp.inputs['Height']); t.links.new(bp.outputs[0],b.inputs['Normal']); return m
def studio(shadow=True):
    world((.60,.66,.70),.22); area((-1.1,-.9,1.3),(0,0,.2),.8,17,(1,.97,.93)); area((1.3,.3,.8),(0,0,.2),.35,13,(.88,.94,1),1.5); area((.2,1.5,1.3),(0,0,.25),1.1,13)
    if shadow: p=box('floor',(8,8,.02),(0,0,-.0102),pbr('f',(.80,.80,.785),.6),0); p.is_shadow_catcher=True
def orbit(a,d=2.45,h=.42,t=.2,lens=100): return camera((math.sin(a)*d,-math.cos(a)*d,h),(0,0,t),lens)

def seq(i0=0,i1=28,N=28):
    for i in range(i0,i1):
        f=f'{OUT}seq{i:02d}'+('_p' if Q<1 else '')+'.png'
        if os.path.exists(f): continue
        s=reset(); k=i/(N-1); e=k*k*(3-2*k); studio(); g=lamp(apart=e,cable=False); g.location.z=0; orbit(math.radians(-16+30*k),2.95,.56+.06*e,.30,100); go(f'seq{i:02d}',800,1120,40,True)
def variants():
    for st in ('travertino','ardesia','terracotta'):
        for me in ('ottone','acciaio','nero'):
            if Q==1 and os.path.exists(f'{OUT}v-{st}-{me}.png'): continue
            reset(); studio(); lamp(st,me); orbit(math.radians(-16),2.3,.44,.2,100); go(f'v-{st}-{me}',960,1120,56,True)
def hero(portrait=False):
    s=reset(); t=nodes(s.world); b=t.nodes.get('Background') or t.nodes.new('ShaderNodeBackground'); o=t.nodes.get('World Output') or t.nodes.new('ShaderNodeOutputWorld'); t.links.new(b.outputs[0],o.inputs[0])
    co=t.nodes.new('ShaderNodeTexCoord'); sp=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(co.outputs['Generated'],sp.inputs[0]); r=ramp(t,sp.outputs[2],[(0,(.62,.33,.20)),(.035,(.52,.32,.25)),(.12,(.20,.24,.30)),(.32,(.045,.095,.16)),(1,(.010,.028,.060))])
    gx=t.nodes.new('ShaderNodeMapping'); gx.inputs['Scale'].default_value=(1.6,1.6,13); t.links.new(co.outputs['Generated'],gx.inputs[0]); n=tex(t,'ShaderNodeTexNoise',Scale=2.1,Detail=8,Roughness=.56,Distortion=.3); t.links.new(gx.outputs[0],n.inputs['Vector']); cr=ramp(t,n.outputs['Fac'],[(.48,(0,0,0)),(.74,(.55,.55,.55))]); mx=t.nodes.new('ShaderNodeMixRGB'); t.links.new(cr.outputs[0],mx.inputs[0]); t.links.new(r.outputs[0],mx.inputs[1]); r2=ramp(t,sp.outputs[2],[(0,(.80,.42,.26)),(.1,(.42,.27,.27)),(.4,(.07,.10,.15))]); t.links.new(r2.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],b.inputs[0]); b.inputs[1].default_value=.85
    # sea
    me=D.meshes.new('sea'); me.from_pydata([(-1,-1,0),(1,-1,0),(1,1,0),(-1,1,0)],[],[(0,1,2,3)]); sea=link(D.objects.new('sea',me)); m=sea.modifiers.new('o','OCEAN'); m.geometry_mode='GENERATE'; m.resolution=14; m.viewport_resolution=14; m.spatial_size=60; m.repeat_x=7; m.repeat_y=9; m.wave_scale=.13; m.wave_scale_min=.02; m.choppiness=.5; m.wind_velocity=5; m.time=3; m.wave_alignment=.3; sea.location=(-200,8,-1.35)
    w=pbr('water',(.004,.017,.022),.055); wb=w.node_tree.nodes['Principled BSDF']; wb.inputs['IOR'].default_value=1.33; sea.data.materials.append(w)
    # headlands with haze baked in
    def ridge(y,x0,x1,hh,seed,haze):
        random.seed(seed); N=260; ph=[(random.uniform(1,9),random.uniform(0,6.28),random.uniform(.3,1)) for _ in range(7)]; v=[];f=[]
        for i in range(N+1):
            u=i/N; x=x0+(x1-x0)*u; env=math.sin(math.pi*min(1,max(0,u)))**.7; h=hh*env*(.62+.16*sum(a*math.sin(fq*u*6.28+p)/fq**.7 for fq,p,a in ph)/2)+random.uniform(0,hh*.006); v+= [(x,y,-3),(x,y,max(-3,h))]
        for i in range(N): f.append((i*2,i*2+2,i*2+3,i*2+1))
        me=D.meshes.new('r'); me.from_pydata(v,[],f); mt=D.materials.new('r'); t=nodes(mt); e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*haze,1); e.inputs[1].default_value=1; t.links.new(e.outputs[0],t.nodes['Material Output'].inputs[0]); me.materials.append(mt); link(D.objects.new('r',me))
    ridge(900,-900,60,96,3,(.125,.105,.115)); ridge(1300,-120,1500,150,8,(.20,.150,.142)); ridge(520,130,900,70,5,(.040,.045,.056)); ridge(460,-900,-150,62,12,(.034,.040,.050))
    le=D.materials.new('le'); t2=nodes(le); e=t2.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(1,.62,.28,1); e.inputs[1].default_value=26; t2.links.new(e.outputs[0],t2.nodes['Material Output'].inputs[0]); random.seed(4)
    import bmesh; bm=bmesh.new()
    for i in range(26):
        l=random.random()<.5; x=random.uniform(150,420) if l else random.uniform(-460,-165); bmesh.ops.create_icosphere(bm,subdivisions=1,radius=random.uniform(.08,.17),matrix=Matrix.Translation((x,515 if l else 455,random.uniform(1,16)**.9)))
    lm=D.meshes.new('l'); bm.to_mesh(lm); lm.materials.append(le); link(D.objects.new('l',lm))
    # quay
    st=stone('travertino'); mp=[n for n in st.node_tree.nodes if n.type=='MAPPING']; mp[0].inputs['Scale'].default_value=(1.3,1.3,9); mp[1].inputs['Scale'].default_value=(5,5,16); st.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.62
    for i,x in enumerate((-3.16,-1.72,-.28,1.16,2.6)): box('q%d'%i,(1.43,1.15,.5),(x,.12,-.25),st,.012,3)
    lamp('travertino','ottone',2.1,cable=False); area((-3,-3,3.4),(0,0,.1),3,26,(.55,.68,.9)); area((2.4,2.6,.9),(0,0,.25),1.2,34,(1,.56,.34))
    if portrait: camera((.0,-2.35,.50),(0,0,.33),46,4,(0,0,.2),(0,.10)); go('hero-tall',1080,1800,72)
    else: camera((-.26,-2.35,.50),(-.26,0,.335),50,4,(0,0,.2),(-.135,.02)); go('hero',2000,1180,72)
def room(withlamp):
    s=reset(); world((.55,.63,.72),.32); box('wall',(6,.1,3.4),(0,1.02,1.1),plaster((.70,.665,.61)),0); box('table',(3.4,1.75,.045),(0,.0,-.0225),wood(),.006); 
    # window light with mullions
    su=D.lights.new('s','SUN'); su.energy=4.6; su.angle=.012; su.color=(1,.88,.72); so=link(D.objects.new('s',su)); so.rotation_euler=(Vector((1.0,.62,-.62))).to_track_quat('-Z','Y').to_euler()
    bl=pbr('b',(.1,.1,.1),1); 
    for n,(sz,l) in enumerate([((.02,3,1.6),(-2.2,-.6,-.35)),((.02,3,1.6),(-2.2,-.6,2.95)),((.02,1.6,4),(-2.2,-2.35,1.2)),((.02,2.4,4),(-2.2,1.05,1.2)),((.03,.05,2.4),(-2.2,-.82,1.2)),((.03,2,.05),(-2.2,-.8,1.42))]): box('g%d'%n,sz,l,bl,0)
    area((-1.9,-1.4,1.5),(0,.2,.2),1.4,20,(.85,.92,1)); 
    import bmesh
    ce=pbr('ceramic',(.62,.58,.52),.62); lathe('vase',[(0,0)]+[(.045,0),(.062,.03),(.078,.09),(.074,.15),(.045,.205),(.030,.235),(.034,.26),(.031,.262),(.026,.235),(.0,.2)],ce,96).location=(-.60,.42,0)
    random.seed(3)
    for b in range(5):
        cu=D.curves.new('br','CURVE'); cu.dimensions='3D'; sp=cu.splines.new('BEZIER'); sp.bezier_points.add(3); a=random.uniform(-.5,.5); 
        for q,p in zip(sp.bezier_points,[(0,0,.2),(a*.10,.01,.36),(a*.26,random.uniform(-.05,.05),.50),(a*.5,random.uniform(-.08,.08),.60+random.uniform(0,.12))]): q.co=p; q.handle_left_type=q.handle_right_type='AUTO'
        cu.bevel_depth=.0016; cu.materials.append(pbr('tw',(.16,.10,.06),.8)); o=link(D.objects.new('br',cu)); o.location=(-.60,.42,0); bm=bmesh.new()
        for k in range(26):
            u=.45+.55*k/25; x=a*(.10+.4*(u-.3)*1.0); z=.30+.36*u; bmesh.ops.create_icosphere(bm,subdivisions=2,radius=random.uniform(.004,.009),matrix=Matrix.Translation((x+random.uniform(-.02,.02),random.uniform(-.03,.03),z+random.uniform(-.02,.02))))
        me=D.meshes.new('bud'); bm.to_mesh(me); me.materials.append(pbr('bud',(.55,.42,.27),.9)); link(D.objects.new('bud',me)).location=(-.60,.42,0)
    for i,(w,d,h,c,r) in enumerate([(.25,.18,.026,(.13,.17,.18),.05),(.235,.168,.02,(.55,.33,.2),-.04),(.21,.15,.017,(.78,.74,.66),.10)]):
        z=[0,.0265,.047][i]; box('bk%d'%i,(w,d,h),(.62,.28,z+h/2),pbr('bk',c,.7),.002,2,(0,0,r)); box('pg%d'%i,(w-.008,d-.004,h-.006),(.626,.278,z+h/2),pbr('pg',(.85,.81,.73),.9),.0,1,(0,0,r))
    if withlamp: lamp('travertino','ottone',1.3).location=(0,.22,0)
    camera((0,-2.05,.55),(0,.3,.285),50,5.6,(0,.22,.2)); go('room-b' if withlamp else 'room-a',1920,1240,80)
def line():
    s=reset(); world((.60,.66,.72),.45); box('wall',(8,.1,3),(0,1.6,1),pbr('w',(.20,.23,.245),.85),0); belt=pbr('belt',(.035,.037,.04),.62); box('belt',(6,.42,.03),(0,0,-.015),belt,.004); al=pbr('al',(.62,.64,.66),.34,1)
    for y in (-.235,.235): box('rail',(6,.045,.075),(0,y,-.02),al,.006)
    for x in (-1.6,0,1.6): box('leg',(.05,.05,.9),(x,-.235,-.5),al,.004)
    for i,x in enumerate((-.92,-.46,0,.46,.92)): 
        g=lamp('travertino','ottone',.0,cable=False,cap=(i!=3)); g.location.x=x; g.rotation_euler.z=math.radians((-6,4,-3,5,-4)[i])
    area((0,-.5,1.7),(0,0,.1),2.6,42,(1,.98,.95),.35); area((-2.2,-1.2,1),(0,0,.2),.8,16,(.85,.92,1)); area((2.2,1,1.1),(0,0,.2),.5,18,(1,.9,.8),1)
    c=camera((0,-3.0,.62),(0,0,.215),66,5.6,(0,0,.2)); bpy.context.view_layer.update(); r=s.render; r.resolution_x,r.resolution_y=1920,1080; bx=[]
    for i,x in enumerate((-.92,-.46,0,.46,.92)):
        p=[wcv(s,c,Vector((x+a,b,z))) for a in (-.115,.115) for b in (-.1,.1) for z in (0,.335 if i==3 else .407)]; X=[q.x for q in p]; Y=[1-q.y for q in p]; bx.append([round(v*100,2) for v in (min(X),min(Y),max(X)-min(X),max(Y)-min(Y))])
    json.dump(bx,open(OUT+'line.json','w')); go('line',1920,1080,72)
def phone():
    s=reset(); studio(False); body=pbr('b',(.028,.030,.033),.28,1); gl=pbr('g',(.002,.002,.003),.05); box('body',(.0745,.0082,.158),(0,0,0),body,.0040,6); 
    import bmesh
    def slab(w,h,d,r,y,mat):
        c=D.curves.new('s','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; sp=c.splines.new('POLY'); P=[]
        for cx,cz,a in ((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)): P+= [(cx+r*math.cos(math.radians(a+t*9)),cz+r*math.sin(math.radians(a+t*9)),0) for t in range(11)]
        sp.points.add(len(P)-1)
        for q,p in zip(sp.points,P): q.co=(*p,1)
        sp.use_cyclic_u=True; c.extrude=d/2; c.bevel_depth=.0009; c.bevel_resolution=4; o=link(D.objects.new('s',c)); o.rotation_euler=(math.radians(90),0,0); o.location=(0,y,0); c.materials.append(mat); return o
    D.objects.remove(D.objects['body']); slab(.0742,.1572,.0066,.0118,0,body); slab(.0718,.1548,.0004,.0106,-.0041,gl)
    for z,h in ((.030,.016),(.008,.011),(-.006,.011)): box('k',(.0012,.003,h),(.0381 if h>.012 else -.0381,0,z),body,.0005,3)
    c=camera((0,-1.6,0),(0,0,0),300); go('phone',760,1560,64,True)
def laptop():
    s=reset(); studio(True); al=pbr('al',(.60,.615,.625),.30,1); bk=pbr('k',(.018,.019,.02),.5); gl=pbr('g',(.003,.003,.004),.08)
    box('base',(.312,.221,.0085),(0,-.1105,.0075),al,.0036,5); box('lid',(.312,.0052,.212),(0,.0035,.1215),al,.0024,5); box('scr',(.3055,.0006,.2050),(0,.0008,.1222),gl,.0002,2); box('well',(.274,.104,.0004),(0,-.072,.0118),bk,.002,2)
    kb=pbr('kk',(.030,.031,.033),.55)
    for r in range(6):
        n=14 if r<5 else 0
        for i in range(n): box('k',(.0166,.0150,.0011),(-.1268+i*.0195,-.030-r*.0182,.01245),kb,.0009,2)
    for x,w in ((-.1172,.0355),(-.0790,.0355),(0,.108),(.079,.0355),(.1172,.0355)): box('k',(w,.0150,.0011),(x,-.121,.01245),kb,.0009,2)
    box('pad',(.118,.072,.0004),(0,-.1755,.0118),pbr('pad',(.57,.585,.595),.36,1),.002,3)
    c=camera((0,-1.25,.235),(0,-1,.235),105,None,None,(0,-.32)); bpy.context.view_layer.update(); s.render.resolution_x,s.render.resolution_y=1800,1300; a=wcv(s,c,Vector((-.1500,.0005,.2215))); b=wcv(s,c,Vector((.1500,.0005,.0265))); json.dump([a.x*100,(1-a.y)*100,(b.x-a.x)*100,(a.y-b.y)*100],open(OUT+'laptop.json','w')); go('laptop',1800,1300,64,True)
def brand():
    s=reset(); world((.60,.65,.70),.30); wall=plaster((.74,.72,.68)); box('wall',(6,.1,3.4),(0,.86,1.1),wall,0); box('table',(4,1.3,.05),(0,.2,-.025),stone('ardesia'),.006)
    T='/home/claude/work/render/'; 
    fr=pbr('fr',(.02,.02,.022),.4); box('frame',(.545,.022,.765),(-.08,.795,.655),fr,.002,2); plane('poster',.52,.74,(-.08,.783,.655),(math.radians(90),0,0),img(T+'poster.png',.42))
    pk=pbr('pk',(.045,.13,.155),.62); box('pack',(.25,.25,.45),(.64,.36,.225),pk,.003,3,(0,0,math.radians(-17))); R=Matrix.Rotation(math.radians(-17),4,'Z'); p=R@Vector((0,-.1256,0)); plane('front',.25,.45,(.64+p.x,.36+p.y,.225),(math.radians(90),0,math.radians(-17)),img(T+'pack.png',.6)); q=R@Vector((-.1256,0,0)); plane('side',.25,.45,(.64+q.x,.36+q.y,.225),(math.radians(90),0,math.radians(-107)),img(T+'pack-side.png',.6))
    lamp('travertino','ottone',1.0).location=(.27,.26,0); 
    for i,(x,y,r) in enumerate(((-.02,.0,8),(.02,.045,-14))): box('cd%d'%i,(.085,.055,.0007),(x,y,.0006+i*.0009),pbr('cd',(.85,.84,.80),.7),0,1,(0,0,math.radians(r))); plane('cf%d'%i,.085,.055,(x,y,.0011+i*.0009),(0,0,math.radians(r)),img(T+('card.png' if i else 'card-b.png'),.6))
    area((-1.9,-1.2,1.9),(0,.3,.3),.8,84,(1,.94,.86)); area((1.9,-.6,1.2),(0,.3,.3),.7,30,(.82,.9,1),1.2)
    camera((.06,-2.15,.60),(.06,.3,.36),50,5.6,(0,.3,.25)); go('brand',1920,1240,80)
J=sys.argv[1]; eval(J)
