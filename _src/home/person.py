import bpy,math,glob,os
from mathutils import Vector,Matrix
RB='/home/claude/work/assets/rocketbox/Assets/'
def fbx(p):
    b=set(bpy.data.objects); 
    try: bpy.ops.wm.fbx_import(filepath=p)
    except AttributeError: bpy.ops.import_scene.fbx(filepath=p)
    return [o for o in bpy.data.objects if o not in b]
def skinmat(m,tx,head):
    m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); b=N.new('ShaderNodeBsdfPrincipled'); L.new(b.outputs[0],o.inputs[0])
    def im(k,nc):
        f=glob.glob(tx+f'/*{k}.tga'); 
        if not f: return None
        i=N.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(f[0],check_existing=True); i.interpolation='Cubic'
        if nc: i.image.colorspace_settings.name='Non-Color'
        return i
    return b,im,N,L
def person(path,anim=None,frame=1,loc=(0,0,0),rot=0,facial=True):
    n=os.path.basename(path); d=RB+'Avatars/'+path; ob=fbx(d+f'/Export/{n}'+('_facial' if facial else '')+'.fbx'); arm=next(o for o in ob if o.type=='ARMATURE'); ms=[o for o in ob if o.type=='MESH']
    for o in ms:
        for s in o.material_slots:
            m=s.material
            if not m: continue
            k='head' if 'head' in m.name.lower() else 'opacity' if 'opac' in m.name.lower() else 'body'; b,im,N,L=skinmat(m,d+'/Textures',k=='head'); c=im(k+'_color',0); L.new(c.outputs[0],b.inputs['Base Color'])
            if k=='opacity': L.new(c.outputs[1],b.inputs['Alpha']); b.inputs['Roughness'].default_value=.45; continue
            sp=im(k+'_specular',1); nm=im(k+'_normal',1)
            if nm: x=N.new('ShaderNodeNormalMap'); x.inputs[0].default_value=1.0; L.new(nm.outputs[0],x.inputs['Color']); L.new(x.outputs[0],b.inputs['Normal'])
            b.inputs['Roughness'].default_value=.52 if k=='head' else .72; b.inputs['Specular IOR Level'].default_value=.4
            if k=='head': b.inputs['Subsurface Weight'].default_value=.22; b.inputs['Subsurface Radius'].default_value=(1,.35,.2); b.inputs['Subsurface Scale'].default_value=.008
        for p in o.data.polygons: p.use_smooth=True
    if anim:
        ao=fbx(RB+f'Animations/all_animations_max_motextr_static/{anim}.max.fbx'); aa=next(o for o in ao if o.type=='ARMATURE'); bpy.context.scene.frame_set(frame); bpy.context.view_layer.update()
        # same skeleton, different rest pose: take the direction of every bone in space, keep the lengths of this body
        R={q.name:(aa.matrix_world@q.matrix).to_quaternion() for q in aa.pose.bones}; W=arm.matrix_world.to_quaternion().inverted()
        for pb in arm.pose.bones:
            if pb.name in R and not any(k in pb.name for k in('Eye','Jaw','Lip','Mouth','Mass','Canin','Cheek','brow','Nose','Tongue','lip')):
                m=pb.matrix.copy(); t=m.to_translation(); pb.matrix=Matrix.Translation(t)@(W@R[pb.name]).to_matrix().to_4x4(); bpy.context.view_layer.update()
        for o in ao: bpy.data.objects.remove(o)
    if arm.animation_data: arm.animation_data_clear()
    return arm,ms

def freeze(arm,ms,M=None,face={},look=None,sub=1,name='who'):
    """pose, expression and position become one still mesh; the rig goes away"""
    if M is not None: arm.matrix_world=M@arm.matrix_world
    if look: look(arm)
    out=[]
    for o in ms:
        k=o.data.shape_keys.key_blocks if o.data.shape_keys else {}
        for q in k: q.value=0
        for q,v in face.items():
            if q in k: k[q].value=v
        if sub: s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=sub
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
    for o in ms:
        e=o.evaluated_get(dg); me=bpy.data.meshes.new_from_object(e,preserve_all_data_layers=True,depsgraph=dg); n=bpy.data.objects.new(name,me); n.matrix_world=o.matrix_world.copy(); bpy.context.scene.collection.objects.link(n); out.append(n)
    for o in [*ms,arm]:
        d=o.data; bpy.data.objects.remove(o)
        if isinstance(d,bpy.types.Mesh): bpy.data.meshes.remove(d)
    for c in (bpy.data.shape_keys,bpy.data.actions,bpy.data.armatures): 
        pass
    return out
