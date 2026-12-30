exec(open('/home/claude/work/people/person.py').read()); import kit; kit.OUT='/home/claude/work/people/cast/'; os.makedirs(kit.OUT,exist_ok=True)
for n in sys.argv[1:]:
    S=reset(); D=bpy.data; import kit as K; m,a=load(n); print(n,len(m.data.vertices),len(m.data.polygons),m.data.shape_keys and len(m.data.shape_keys.key_blocks),[round(v,2) for v in m.dimensions],[tuple(D.images[i].size) for i in range(len(D.images)) if D.images[i].size[0]])
    bpy.context.view_layer.update(); z=max((m.matrix_world@Vector(c)).z for c in m.bound_box); world((.75,.72,.68),.8); area((1.6,-2.2,z+.6),(0,0,z-.2),1.6,90,(1,.93,.84)); area((-2,-1,z),(0,0,z-.3),1.5,30,(.8,.88,1)); S.view_settings.view_transform='AgX'
    k=m.data.shape_keys.key_blocks if m.data.shape_keys else {}
    for s,v in (('AK_44_MouthSmileLeft',.45),('AK_45_MouthSmileRight',.45)):
        if s in k: k[s].value=v
    camera((.12,-1.15,z-.14),(0,0,z-.17),50); render(n+'_h',300,380,16); camera((.5,-4.6,1.25),(0,0,.92),50); render(n+'_b',240,380,12)
