exec(open('/home/claude/work/hall/isle.py').read()); import kit
dusk(); kit.OUT='/home/claude/work/hall/out3/'; os.makedirs(kit.OUT,exist_ok=True)
for q,n in LEAF: 
    me=D.meshes.new('lf'); v=q.reshape(-1,3); me.from_pydata(v.tolist(),[],[(i,i+1,i+2,i+3) for i in range(0,len(v),4)]); me.materials.append(terra if 0 else D.materials.get('leafm') or pbr('leafm',(.10,.17,.05),.7)); link(D.objects.new('lf',me))
g=pbr('inside',(.62,.55,.46),.9); box('in',(8.6,93,3.7),(0,46.4,1.95),g,0); box('in2',(8.6,13.6,5),(0,F+7,2.6),g,0); sm=pbr('sea',(.03,.30,.36),.12); box('sea',(4000,4000,.01),(0,0,-.755),sm,0)
S.view_settings.exposure=-.15; S.cycles.samples=24
print('objects',len(D.objects),'leaves',sum(len(q) for q,_ in LEAF))
camera((27,-50,8.2),(.6,3,3.2),30); render('e1',900,560,20)
c=camera((25,-61,10),(1.9,-8,3),24); render('e2',420,900,20)
