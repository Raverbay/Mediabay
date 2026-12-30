"""Rocketbox people (MIT, Microsoft) -> small files for the site. Skinned mesh, 7 face shapes, one atlas, one hair texture."""
exec(open('/home/claude/work/people/person.py').read()); import json,gzip,numpy as np
OUT='/home/claude/work/people/out/'
def planes(x,n,bits):
    x=np.asarray(x).reshape(-1,n); mod=1<<bits; dl=np.diff(x.astype(np.int64),axis=0,prepend=np.zeros((1,n),np.int64))%mod; dl=np.where(dl>=mod//2,dl-mod,dl); z=np.where(dl<0,-2*dl-1,2*dl).astype(np.uint32); return b''.join(((z[:,c]>>s)&255).astype(np.uint8).tobytes() for c in range(n) for s in range(0,bits,8))
C=Matrix(((1,0,0,0),(0,0,1,0),(0,-1,0,0),(0,0,0,1)))   # blender -> three
def rigid(M): t,q,s=M.decompose(); return Matrix.Translation(t)@q.to_matrix().to_4x4()
def world_rest(a,b): return rigid(a.matrix_world@b.matrix_local)
FACE=lambda n: any(k in n for k in('Jaw','Lip','Tongue','Mouth','Masseter','Caninus','Blink','Cheek','brow','MNose','Nub'))
def bones(a): return [b for b in a.data.bones if not FACE(b.name)]
MORPH={'blink':['AK_09_EyeBlinkLeft','AK_10_EyeBlinkRight'],'smile':['AK_44_MouthSmileLeft','AK_45_MouthSmileRight'],'pp':['AA_VI_01_PP'],'aa':['AA_VI_10_aa'],'oo':['AA_VI_13_O'],'ee':['AA_VI_11_E'],'brow':['AK_03_BrowInnerUp']}
def character(name,key):
    global S; S=reset(); m,a=load(name); d=glob.glob(RB+f'Avatars/*/{name}')[0]; B=bones(a); idx={b.name:i for i,b in enumerate(B)}
    def home(b):
        while b and b.name not in idx: b=b.parent
        return idx[b.name] if b else 0
    me=m.data; MW=np.array(C@m.matrix_world); kb=me.shape_keys.key_blocks; nv=len(me.vertices)
    def co(k): v=np.empty(nv*3,np.float32); kb[k].data.foreach_get('co',v); v=np.c_[v.reshape(-1,3),np.ones(nv)]; return (v@MW.T)[:,:3]
    base=co('Basis'); mor=[sum(co(k)-base for k in ks) for ks in MORPH.values()]
    W=np.zeros((nv,len(B))); vg=[home(a.data.bones.get(g.name)) if a.data.bones.get(g.name) else 0 for g in m.vertex_groups]
    for v in me.vertices:
        for g in v.groups: W[v.index,vg[g.group]]+=g.weight
    J=np.argsort(-W,1)[:,:4]; w=np.take_along_axis(W,J,1); w/=w.sum(1,keepdims=True)
    me.calc_loop_triangles(); uv=np.empty(len(me.loops)*2,np.float32); me.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,2).copy(); nr=np.empty(len(me.loops)*3,np.float32); me.corner_normals.foreach_get('vector',nr); R3=np.array((C@m.matrix_world).to_3x3().normalized()); nr=nr.reshape(-1,3)@R3.T; nr/=np.linalg.norm(nr,axis=1,keepdims=True)+1e-9
    kind=[('hair' if 'opacity' in x.name.lower() else 'head' if 'head' in x.name.lower() else 'body') for x in me.materials]; tri={'skin':[],'hair':[]}
    for t in me.loop_triangles:
        k=kind[t.material_index]; tri['hair' if k=='hair' else 'skin'].append(t.loops[:])
    lm=np.empty(len(me.loops),int)
    for p in me.polygons: lm[list(p.loop_indices)]=p.material_index
    uvw=uv-np.floor(uv.min(0)) if uv.min()<-.01 else uv
    for i in range(len(uvw)):
        k=kind[lm[i]]; u,v=uvw[i]; u%=1.00001; v%=1.00001
        if k!='hair': u=u*.5+(0 if k=='head' else .5)
        uvw[i]=(u,v)
    vi=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',vi); order=np.array(tri['skin']+tri['hair']).reshape(-1); A=np.c_[vi[order],np.round(uvw[order]*4096),np.round(nr[order]*40)].astype(np.int64); _,ix,inv=np.unique(A,axis=0,return_index=True,return_inverse=True); inv=inv.reshape(-1)
    # keep first-use order: neighbours stay close, files get smaller
    first=np.full(len(ix),1<<30); np.minimum.at(first,inv,np.arange(len(inv))); rk=np.argsort(first); re=np.empty(len(rk),int); re[rk]=np.arange(len(rk)); inv=re[inv]; ix=ix[rk]; src=order[ix]; V=vi[src]
    P=base[V]; lo=P.min(0); hi=P.max(0); s=planes(np.round((P-lo)/(hi-lo)*65535),3,16)+planes(np.round(uvw[src]*65535),2,16)+planes(np.round(nr[src]*127).astype(int)%256,3,8)+planes(J[V],4,8); wq=np.round(w[V]*255).astype(int); wq[:,0]+=255-wq.sum(1); s+=planes(wq,4,8)
    ms=[]
    for x in mor: k=float(np.abs(x[V]).max())+1e-9; ms.append(k); s+=planes(np.round(x[V]/k*127).astype(int)%256,3,8)
    s+=planes(inv,1,16); assert len(V)<65536
    par=[]; loc=[]; Q=[]
    for b in B:
        p=b.parent
        while p and p.name not in idx: p=p.parent
        Wb=C@world_rest(a,b); M=(C@world_rest(a,p)).inverted()@Wb if p else Wb; par.append(idx[p.name] if p else -1); t,q,_=M.decompose(); loc.append([round(x,5) for x in t]); Q.append([round(x,5) for x in (q.x,q.y,q.z,q.w)])
    open(OUT+key+'.bin','wb').write(gzip.compress(s,9,mtime=0)); info={'v':len(V),'i':len(inv),'skin':len(tri['skin'])*3,'lo':lo.tolist(),'hi':hi.tolist(),'morph':ms,'bones':[b.name.replace('Bip01 ','') for b in B],'par':par,'pos':loc,'rot':Q}
    from PIL import Image
    T=lambda k:(glob.glob(d+f'/Textures/*_{k}_color.tga') or [None])[0]
    for sz,sf in ((1024,''),(512,'-s')):
        im=Image.new('RGB',(sz*2,sz)); im.paste(Image.open(T('head')).convert('RGB').resize((sz,sz),Image.LANCZOS),(0,0)); im.paste(Image.open(T('body')).convert('RGB').resize((sz,sz),Image.LANCZOS),(sz,0)); im.save(OUT+key+sf+'.webp',quality=84,method=6)
        if tri['hair'] and T('opacity'): h=Image.open(T('opacity')).convert('RGBA'); h.thumbnail((sz,sz)); h.save(OUT+key+'-h'+sf+'.webp',quality=82,method=6)
    info['hair']=bool(tri['hair'] and T('opacity')); print(key,name,len(V),len(inv)//3,'bones',len(B),os.path.getsize(OUT+key+'.bin')//1024,'KB',os.path.getsize(OUT+key+'-s.webp')//1024,'KB'); return info
def clip(fbx,names,fps=15,a0=0,maxs=99):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=RB+'Animations/all_animations_max_motextr_static/'+fbx+'.max.fbx'); a=next(o for o in bpy.data.objects if o.type=='ARMATURE'); sc=bpy.context.scene; act=a.animation_data.action; f0,f1=act.frame_range; rate=sc.render.fps; n=int((f1-f0)/rate*fps); n=min(n,int(maxs*fps)); q=[]; pos=[]; B={b.name.replace('Bip01 ',''):b for b in a.pose.bones}; miss=[x for x in names if x not in B]
    for k in range(n+1):
        f=f0+k*rate/fps; sc.frame_set(int(f),subframe=f-int(f)); W={x:C@rigid(a.matrix_world@B[x].matrix) for x in names if x in B}; row=[]
        for i,x in enumerate(names):
            if x not in B: row.append((0,0,0,1)); continue
            p=B[x].parent
            while p and p.name.replace('Bip01 ','') not in names: p=p.parent
            M=W[p.name.replace('Bip01 ','')].inverted()@W[x] if p else W[x]; r=M.to_quaternion(); r=(r.x,r.y,r.z,r.w)
            if q and sum(u*v for u,v in zip(q[-1][i],r))<0: r=tuple(-u for u in r)
            row.append(r)
        q.append(row); pos.append(list(W[names[0]].translation))
    q=np.array(q); print(fbx,'frames',len(q),'of',round((f1-f0)/rate,1),'s rate',rate,'missing',miss,'pelvis',[round(x,2) for x in pos[0]],flush=True); return q,np.array(pos)
