# lighter trees for the rooms: whole leaves are removed at random, the trunk stays
import bpy,glob,sys,numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
for n,keep in(('tree_small_02',.48),('island_tree_01',.30),('island_tree_02',.35)):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=glob.glob(f'/home/claude/work/assets/ph-models-nature*/{n}/1k/*.gltf')[0]); o=next(o for o in bpy.data.objects if o.type=='MESH'); me=o.data; nv=len(me.vertices); e=np.empty(len(me.edges)*2,np.int32); me.edges.foreach_get('vertices',e); e=e.reshape(-1,2); 
    co=np.empty(nv*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); q=np.unique(np.round(co*20000).astype(np.int64),axis=0,return_inverse=True)[1].ravel(); m=q.max()+1
    k,lab=connected_components(coo_matrix((np.ones(len(e)),(q[e[:,0]],q[e[:,1]])),shape=(m,m)),directed=False); lab=lab[q]; cnt=np.bincount(lab); r=np.random.RandomState(1).rand(k); kp=(cnt>400)|(r<keep)
    import bmesh
    dv=np.nonzero(~kp[lab])[0]; bm=bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[bm.verts[int(i)] for i in dv],context='VERTS'); bm.to_mesh(me); bm.free(); print('SLIM',n,k,cnt.max(),len(me.polygons)); bpy.ops.object.select_all(action='SELECT'); d=f'/home/claude/work/assets/ph-models-slim/{n}/1k'; import os; os.makedirs(d,exist_ok=True); bpy.ops.export_scene.gltf(filepath=d+f'/{n}.gltf',export_format='GLTF_SEPARATE',export_image_format='AUTO')
