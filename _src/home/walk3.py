# python walk3.py <tag> <frame,frame,…>   every frame of one call shares rooms and land
import os,sys,json,time; TR=json.load(open('/home/claude/work/real/out/track.json')); names=sys.argv[2].split(','); fs=[f for f in TR['F']+TR['M']+TR['C'] if f['n'] in names]
os.environ['ROOMS']=os.environ.get('FORCE') or fs[0]['rooms']; os.environ['LAND']=str(fs[0]['land']); t=time.time(); exec(open('/home/claude/work/real/scene2.py').read()); print('SCENE',round(time.time()-t),flush=True)
sky('b',246,.10,.46,top=(.30,.38,.60),sat=1.25); lamps(1); O='/home/claude/work/real/out/'+sys.argv[1]+'/'; os.makedirs(O,exist_ok=True)
import numpy as np
def aim(f):
    c=D.cameras.new('c'); o=link(D.objects.new('c',c)); o.location=f['p']; a,b=math.radians(f['y']),math.radians(f['t']); o.rotation_euler=Vector((math.sin(a)*math.cos(b),math.cos(a)*math.cos(b),math.sin(b))).to_track_quat('-Z','Y').to_euler(); c.sensor_fit='VERTICAL'; c.angle_y=math.radians(f['fov']); c.clip_start=.03; c.clip_end=9000; S.camera=o
def deep(f,w,h):
    """distance along the view, glass left out, as 16 bit disparity"""
    hid=[o for o in S.objects if o.data and getattr(o.data,'materials',None) and len(o.data.materials) and o.data.materials[0] in (glass,clear)]
    for o in hid: o.hide_render=True
    S.render.engine='CYCLES'; c=S.cycles; c.samples=1; c.use_denoising=False; old=S.render.filepath; S.render.resolution_x=w; S.render.resolution_y=h; L0=S.view_layers[0]; L0.use_pass_z=True; L0.material_override=flat_; c.pixel_filter_type='BOX'; c.filter_width=.01
    S.render.image_settings.file_format='OPEN_EXR_MULTILAYER' if 0 else 'OPEN_EXR'; m=D.materials.get('zz'); L0.material_override=m; w0=S.world; S.world=D.worlds.get('kk'); vt=S.view_settings.view_transform; S.view_settings.view_transform='Raw'; S.view_settings.look='None'; ex=S.view_settings.exposure; S.view_settings.exposure=0; S.render.image_settings.color_depth='32'; S.render.filepath=O+f['n']+'-z.exr'; ls=[(o,o.hide_render) for o in LAMPS]
    for o in LAMPS: o.hide_render=True
    a_=f['ar']/(w/h); S.render.pixel_aspect_x,S.render.pixel_aspect_y=max(1,a_),max(1,1/a_)
    bpy.ops.render.render(write_still=True); S.render.pixel_aspect_x=S.render.pixel_aspect_y=1
    for o,h0 in ls: o.hide_render=h0
    for o in hid: o.hide_render=False
    L0.material_override=None; S.world=w0; S.view_settings.view_transform=vt; S.view_settings.exposure=ex; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_depth='8'; c.pixel_filter_type='BLACKMAN_HARRIS'; c.filter_width=1.5
flat_=None
def GRID(ar): n=196000; h=round(math.sqrt(n/ar)/2)*2; return round(h*ar/2)*2,h
m=D.materials.new('zz'); m.use_fake_user=True; m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear(); e=N.new('ShaderNodeEmission'); o=N.new('ShaderNodeOutputMaterial'); q=N.new('ShaderNodeCameraData'); L.new(q.outputs['View Z Depth'],e.inputs[0]); L.new(e.outputs[0],o.inputs[0]); kk=D.worlds.new('kk'); kk.use_fake_user=True; kk.use_nodes=True; kk.node_tree.nodes['Background'].inputs[0].default_value=(5000,5000,5000,1); kk.node_tree.nodes['Background'].inputs[1].default_value=1
for f in fs:
    t=time.time(); aim(f); k=(f.get('set','meet'),f['hi']); w,h,spp={('wide',1):(2200,1375,10),('wide',0):(1280,800,8),('tall',1):(1120,2000,12),('tall',0):(852,1120,8),('meet',1):(2000,1250,12),('meet',0):(64,64,1)}[k]; h=round(w/f['ar']); gw,gh=GRID(f['ar'])
    if not os.path.exists(O+f['n']+'-z.exr'): deep(f,gw,gh)
    if 'img' in f: continue
    if not os.path.exists(O+f['n']+'.png'): render(O+'_tmp%s.png'%os.getpid(),w,h,spp,.15); os.rename(O+'_tmp%s.png'%os.getpid(),O+f['n']+'.png')
    print('FINE',f['n'],round(time.time()-t),flush=True)
