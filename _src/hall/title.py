"""The title as solid letters: one mesh per glyph (Marcellus, OFL), and where each one goes. Writes site/hall/title.json + title.bin"""
import bpy,json,numpy as np,uharfbuzz as hb,sys
O='/home/claude/mediabay/site/hall/'; T='/home/claude/work/hall/marcellus.ttf'
SET={'it':[['La baia della tua impresa.'],['La baia','della tua','impresa.']],'en':[['A bay for your business.'],['A bay','for your','business.']]}
face=hb.Face(hb.Blob.from_file_path(T)); font=hb.Font(face); U=face.upem
def lay(s):
    b=hb.Buffer(); b.add_str(s); b.guess_segment_properties(); hb.shape(font,b,{'kern':True,'liga':False}); x=0; r=[]
    for i,p in zip(b.glyph_infos,b.glyph_positions):
        c=s[i.cluster]; 
        if c!=' ': r.append([c,round((x+p.x_offset)/U,4)])
        x+=p.x_advance-10
    return {'w':round(x/U,4),'g':r}
L={k:[[lay(s) for s in v] for v in vs] for k,vs in SET.items()}; chars=sorted({c for vs in SET.values() for v in vs for s in v for c in s if c!=' '})
f=bpy.data.fonts.load(T); buf=b''; G={}
for c in chars:
    q=bpy.data.curves.new('t','FONT'); q.body=c; q.font=f; q.size=1; q.resolution_u=3; q.extrude=.085; q.bevel_depth=.0085; q.bevel_resolution=0; q.offset=.0045; o=bpy.data.objects.new('t',q); bpy.context.collection.objects.link(o); bpy.context.view_layer.update()
    me=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); me.calc_loop_triangles()
    P=np.array([v.co for v in me.vertices])/.797; F=np.array([t.vertices[:] for t in me.loop_triangles]); N=np.array([t.normal for t in me.loop_triangles]); A=np.array([t.area for t in me.loop_triangles])
    # smooth along the curves, hard at the edges
    from collections import defaultdict
    K=np.round(P*1e4).astype(int); at=defaultdict(list)
    for i,t in enumerate(F):
        for v in t: at[tuple(K[v])].append(i)
    out={}; V=[]; I=[]
    for i,t in enumerate(F):
        if A[i]<1e-9: continue
        for v in t:
            m=sum((N[j]*A[j] for j in set(at[tuple(K[v])]) if N[j]@N[i]>.80),np.zeros(3)); m/=np.linalg.norm(m)+1e-12; k=(*K[v],*np.round(m*40).astype(int))
            if k not in out: out[k]=len(V); V.append([*P[v],*m])
            I.append(out[k])
    V=np.array(V); I=np.array(I,np.uint16); pb=np.round(V[:,:3]*20000).astype(np.int16).tobytes(); nb=np.concatenate([np.round(V[:,3:]*127).astype(np.int8),np.zeros((len(V),1),np.int8)],1).tobytes(); pb+=b'\0'*(-len(pb)%4); ib=I.tobytes(); ib+=b'\0'*(-len(ib)%4)
    print(c,[round(float(x),3) for x in (*V[:,:3].min(0),*V[:,:3].max(0))],len(I)//3) if c in 'Labe.' else 0
    G[c]=[len(buf),len(V),len(I)]; buf+=pb+nb+ib
import gzip; open(O+'title.bin','wb').write(gzip.compress(buf,9)); json.dump({'g':G,'l':L},open(O+'title.json','w'),separators=(',',':')); print(len(chars),len(buf)//1024,'KB',sum(v[2]//3 for v in G.values()),'tris',{k:[round(max(s['w'] for s in v),2) for v in vs] for k,vs in L.items()})
