exec(open('/home/claude/work/hall/isle.py').read()); import kit
exec(open('/home/claude/work/hall/dusklight.py').read())
sunset(); LMP=lamps(); kit.OUT='/home/claude/work/hall/out6/'; os.makedirs(kit.OUT,exist_ok=True)
for q,n in LEAF:
    me=D.meshes.new('lf'); v=q.reshape(-1,3); me.from_pydata(v.tolist(),[],[(i,i+1,i+2,i+3) for i in range(0,len(v),4)]); me.materials.append(D.materials.get('leafm') or pbr('leafm',(.10,.17,.05),.7)); link(D.objects.new('lf',me))
g=emi('inside',(1,.80,.58),1.1); box('in',(8.6,93,3.7),(0,46.4,1.95),g,0); box('in2',(8.6,13.6,5),(0,F+7,2.6),g,0); sm=pbr('sea',(.01,.05,.08),.08); box('sea',(4000,4000,.01),(0,0,-.755),sm,0)
S.view_settings.exposure=.1; print('lamps',len(LMP),flush=True)
camera((25.5,-49.5,3.6),(1.2,0,5.4),32); render('d1',900,560,18)
for o in LMP: o.hide_render=True
for n in('bulb','let','letd','warm','warm2','inside'):
    for z in D.materials[n].node_tree.nodes:
        if z.type=='EMISSION': z.inputs[1].default_value=0
        if z.type=='BSDF_PRINCIPLED': z.inputs['Emission Strength'].default_value=0
render('d0',900,560,18)
