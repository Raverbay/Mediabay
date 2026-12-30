import sys; sys.path.insert(0,'/home/claude/work/render')
from kit import *
import glob
RB='/home/claude/work/people/rb/Assets/'
def load(name):
    d=glob.glob(RB+f'Avatars/*/{name}')[0]; before=set(D.objects); bpy.ops.import_scene.fbx(filepath=glob.glob(d+'/Export/*_facial.fbx')[0]); new=[o for o in D.objects if o not in before]
    mesh=next(o for o in new if o.type=='MESH' and len(o.data.vertices)>800); arm=next((o for o in new if o.type=='ARMATURE'),None)
    for m in mesh.data.materials:
        k='opacity' if 'opacity' in m.name.lower() else 'head' if 'head' in m.name.lower() else 'body'; f=glob.glob(d+f'/Textures/*_{k}_color.tga'); t=nodes(m); t.nodes.clear(); b=t.nodes.new('ShaderNodeBsdfPrincipled'); o=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(b.outputs[0],o.inputs[0]); b.inputs['Roughness'].default_value=.62
        if f: i=t.nodes.new('ShaderNodeTexImage'); i.image=D.images.load(f[0],check_existing=True); t.links.new(i.outputs[0],b.inputs['Base Color']); k=='opacity' and t.links.new(i.outputs[1],b.inputs['Alpha'])
        n=glob.glob(d+f'/Textures/*_{k}_normal.tga')
        if n: i=t.nodes.new('ShaderNodeTexImage'); i.image=D.images.load(n[0],check_existing=True); i.image.colorspace_settings.name='Non-Color'; q=t.nodes.new('ShaderNodeNormalMap'); t.links.new(i.outputs[0],q.inputs[1]); t.links.new(q.outputs[0],b.inputs['Normal'])
    return mesh,arm
