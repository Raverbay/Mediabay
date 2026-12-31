import sys
RM=8
exec(open('/home/claude/work/hall/isle.py').read())
exec(open('/home/claude/work/hall/dusklight.py').read())
sunset(); LMP=lamps(); split_glow()
for q,n in LEAF:
    me=D.meshes.new('lf'); v=q.reshape(-1,3); me.from_pydata(v.tolist(),[],[(i,i+1,i+2,i+3) for i in range(0,len(v),4)]); me.materials.append(D.materials.get('leafm') or pbr('leafm',(.10,.17,.05),.7)); link(D.objects.new('lf',me))
import time, numpy as np, struct
OUT='/home/claude/work/hall/out6/'
want=['all']; Q=1.0; SPP=24
SIZE={'shell':2048,'ceil':512,'floor':1024,'props':2048,'deck':2048,'sand':2048,'chairwood':1024,'chairseat':512,'packbox':512,'fronts':1024}
cam=D.cameras.new('c'); co=link(D.objects.new('c',cam)); S.camera=co
S.cycles.samples=SPP; S.cycles.use_denoising=True; S.cycles.max_bounces=6; S.cycles.diffuse_bounces=4; S.render.bake.margin=6; S.view_settings.exposure=.1
def join(objs,name):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]; bpy.ops.object.convert(target='MESH'); objs=[o for o in bpy.context.selected_objects]; bpy.context.view_layer.objects.active=objs[0]
    if len(objs)>1: bpy.ops.object.join()
    o=bpy.context.view_layer.objects.active; o.name=name; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); return o
def cull(o,kind):
    bm=bmesh.new(); bm.from_mesh(o.data); bm.normal_update(); kill=[]
    for f in bm.faces:
        c=f.calc_center_median(); n=f.normal
        if n.z<-.9 and c.z<.03 or c.z<-1.0: kill.append(f)
        elif kind=='shell' and c.z>4.1 and n.z<-.9 and -W<c.x<W and c.y>.3: kill.append(f)
        elif kind=='floor' and n.z<.5: kill.append(f)
    bmesh.ops.delete(bm,geom=kill,context='FACES'); bm.to_mesh(o.data); bm.free()
def dump(o,name,uv):
    me=o.data; me.calc_loop_triangles(); n=len(me.loop_triangles); co=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); li=np.empty(n*3,np.int32); me.loop_triangles.foreach_get('loops',li); vi=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',vi); P=co[vi[li]]; P=np.stack([P[:,0],P[:,2],-P[:,1]],1); cols=[P]
    if uv: u=np.empty(len(me.loops)*2,np.float32); me.uv_layers.active.data.foreach_get('uv',u); cols.append(u.reshape(-1,2)[li])
    else: q=np.empty(len(me.loops)*3,np.float32); me.corner_normals.foreach_get('vector',q); q=q.reshape(-1,3)[li]; cols.append(np.stack([q[:,0],q[:,2],-q[:,1]],1))
    A=np.concatenate(cols,1); key=np.round(A*np.array([4000]*3+[8192]*2 if uv else [4000]*3+[60]*3)).astype(np.int64); _,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); V=A[ix]; inv=inv.reshape(-1).astype(np.uint32)
    lo=V[:,:3].min(0); hi=V[:,:3].max(0); pq=np.round((V[:,:3]-lo)/np.maximum(hi-lo,1e-6)*65535).astype(np.uint16); ex=(np.round(np.clip(V[:,3:],0,1)*65535).astype(np.uint16) if uv else np.round(V[:,3:]*127).astype(np.int8)); 
    if not uv: ex=np.concatenate([ex,np.zeros((len(ex),1),np.int8)],1)
    pq=np.concatenate([pq,np.zeros((len(pq),1),np.uint16)],1); wide=len(V)>65535; idx=inv if wide else inv.astype(np.uint16); b=pq.tobytes()+ex.tobytes()+idx.tobytes(); open(OUT+name+'.bin','wb').write(b); json.dump({'v':len(V),'i':len(idx),'lo':lo.tolist(),'hi':hi.tolist(),'uv':uv,'wide':wide},open(OUT+name+'.json','w')); print('MESH',name,len(V),len(idx)//3,len(b)//1024,'KB',flush=True)
EM=[]
def switch(on):
    for o in LMP: o.hide_render=not on
    if not EM:
        for m in D.materials:
            if m.name in('bulb','let','letd','warm','warm2') and m.node_tree:
                for z in m.node_tree.nodes:
                    q=z.inputs[1] if z.type=='EMISSION' else z.inputs['Emission Strength'] if z.type=='BSDF_PRINCIPLED' else None
                    if q: EM.append((q,q.default_value))
    for q,v in EM: q.default_value=v if on else 0
done={}
for (rm,kind),objs in list(G.items()): done[(rm,kind)]=join(objs,f'{rm}-{kind}')
for (rm,kind),o in done.items():
    cull(o,kind)
    if kind=='glass': o.visible_shadow=False; o.hide_render=True
for (rm,kind),o in done.items():
    nm=f'{rm}-{kind}'
    if kind=='dummy' or rm!=RM or os.path.exists(OUT+nm+'.json'): continue
    if nm not in want and 'all' not in want and str(rm) not in want: continue
    if kind in('metal','glass','glowa','glowb'): dump(o,nm,False); continue
    t0=time.time(); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
    for l in list(o.data.uv_layers): o.data.uv_layers.remove(l)
    o.data.uv_layers.new(name='bake'); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(62),island_margin=.0012,area_weight=0,correct_aspect=True,scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT')
    if nm=='1-props' or kind=='props': # small things get more texture than floors and decks
        pass
    sz=int(SIZE[kind]*Q); im=D.images.new(nm,sz,sz,float_buffer=True); im.colorspace_settings.name='Linear Rec.709'
    for m in o.data.materials:
        t=nodes(m); q=t.nodes.new('ShaderNodeTexImage'); q.image=im; q.select=True
        for z in t.nodes: z.select=False
        q.select=True; t.nodes.active=q
    for sf in ('','-n'):
        switch(sf=='')
        bpy.ops.object.bake(type='COMBINED',pass_filter={'EMIT','DIRECT','INDIRECT','DIFFUSE'},margin=6,use_clear=True); 
        a=np.empty(sz*sz*4,np.float32); im.pixels.foreach_get(a); np.save(OUT+nm+sf+'.npy',a.reshape(sz,sz,4).astype(np.float16)); s=S.render.image_settings; s.file_format='PNG'; s.color_mode='RGB'; s.color_depth='8'; im.save_render(OUT+nm+sf+'.png',scene=S); print('BAKE',nm+sf,sz,round(time.time()-t0,1),flush=True)
    switch(True); dump(o,nm,True)

P=np.concatenate([q for q,_ in LEAF]); N=np.concatenate([n for _,n in LEAF]); V=P.reshape(-1,3); V=np.stack([V[:,0],V[:,2],-V[:,1]],1); N=N.reshape(-1,3); N=np.stack([N[:,0],N[:,2],-N[:,1]],1); I=(np.arange(len(P))[:,None]*4+np.array([[0,1,2,0,2,3]])).reshape(-1); lo=V.min(0); hi=V.max(0)
pq=np.concatenate([np.round((V-lo)/(hi-lo)*65535).astype(np.uint16),np.zeros((len(V),1),np.uint16)],1); nn=np.concatenate([np.round(N*127).astype(np.int8),np.zeros((len(V),1),np.int8)],1); wide=len(V)>65535
open(OUT+'8-leaf.bin','wb').write(pq.tobytes()+nn.tobytes()+I.astype(np.uint32 if wide else np.uint16).tobytes()); json.dump({'v':len(V),'i':len(I),'lo':lo.tolist(),'hi':hi.tolist(),'uv':False,'wide':wide},open(OUT+'8-leaf.json','w')); json.dump(HALO,open(OUT+'halo.json','w')); print('LEAF',len(V),'HALO',len(HALO))
