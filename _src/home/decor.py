# what makes the rooms lived in: plants, prints, rugs, lamps, curtains, small things. Runs after rooms.py
RD=random.Random(77)
def pic(n,rough=.6,bump=0):
    k='pic'+n; m=D.materials.get(k)
    if m: return m
    m,N,L,b=mat(k); i=N.new('ShaderNodeTexImage'); i.image=D.images.load(f'/home/claude/work/real/art/{n}.png',check_existing=True); i.interpolation='Cubic'; L.new(i.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough
    if bump: q=N.new('ShaderNodeBump'); q.inputs['Strength'].default_value=bump; q.inputs['Distance'].default_value=.004; L.new(i.outputs[0],q.inputs['Height']); L.new(q.outputs[0],b.inputs['Normal'])
    return m
def quad(M,w,h,m):
    me=D.meshes.new('q'); me.from_pydata([(-w/2,-h/2,0),(w/2,-h/2,0),(w/2,h/2,0),(-w/2,h/2,0)],[],[(0,1,2,3)]); u=me.uv_layers.new(); 
    for i,c in enumerate(((0,0),(1,0),(1,1),(0,1))): u.data[i].uv=c
    me.materials.append(m); o=link(D.objects.new('q',me)); o.matrix_world=M; return o
def art(n,c,w,nrm,fm=None,mount=.05):
    """a framed print: wood frame, white mount, image"""
    h=w*1.325; a=math.atan2(nrm[0],-nrm[1]); ex=Vector((math.cos(a),math.sin(a),0)); z=Vector((math.sin(a),-math.cos(a),0)); M=Matrix((ex,Vector((0,0,1)),z)).transposed().to_4x4(); M.translation=Vector(c); fm=fm or oak; t=.022
    for q in((-w/2-t,-w/2,-h/2-t,h/2+t),(w/2,w/2+t,-h/2-t,h/2+t),(-w/2,w/2,-h/2-t,-h/2),(-w/2,w/2,h/2,h/2+t)): o=box(*q,0,.032,fm,.002,'af'); o.matrix_world=M
    o=box(-w/2,w/2,-h/2,h/2,.002,.012,paper,0,'am'); o.matrix_world=M; quad(M@Matrix.Translation((0,0,.0135)),w-2*mount,h-2*mount*1.1,pic(n))
def carpet(n,cx,cy,w,d,rot=0,z=None):
    z=Z0+.013 if z is None else z; M=Matrix.Translation((cx,cy,z))@Matrix.Rotation(rot,4,'Z'); o=box(-w/2,w/2,-d/2,d/2,0,.010,cream_,.004,'ca'); o.matrix_world=M; quad(M@Matrix.Translation((0,0,.0104)),w-.01,d-.01,pic(n,.95,.9))
    for s in(-1,1): # fringe
        for i in range(int(d/.022)): q=box(s*w/2,s*(w/2+.05),-d/2+i*.022,-d/2+i*.022+.008,0,.004,cream_,0,'fr_') if i%1==0 and w<2.3 else None; q and setattr(q,'matrix_world',M)
cream_=plain('creamy',(.62,.56,.46),.9); soil=plain('soil',(.030,.020,.013),.95); potw=plain('potw',(.66,.63,.58),.5); potd=plain('potd',(.045,.05,.05),.45); terr=plain('terr',(.42,.17,.09),.75); pots=[potw,potd,terr,cream_]
def pot(loc,r,h,m,taper=.78):
    lathe([(.001,0),(r*taper,0),(r*taper+.008,.01),(r,h-.02),(r+.006,h),(r-.014,h),(r-.02,h-.05)],loc,m,48); lathe([(.001,h-.045),(r-.018,h-.05)],loc,soil,32)
def leafm(n,c,t):
    m=D.materials.new(n); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=N['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=.38; tr=N.new('ShaderNodeBsdfTranslucent'); tr.inputs[0].default_value=(*t,1); x=N.new('ShaderNodeMixShader'); x.inputs[0].default_value=.28; L.new(b.outputs[0],x.inputs[1]); L.new(tr.outputs[0],x.inputs[2]); L.new(x.outputs[0],N['Material Output'].inputs[0]); return m
LV=[leafm('lv0',(.045,.130,.030),(.16,.34,.05)),leafm('lv1',(.070,.170,.045),(.20,.40,.07)),leafm('lv2',(.110,.215,.070),(.28,.46,.10))]; stem=plain('stem',(.07,.11,.035),.6)
HEART=[(0,0),(.30,.10),(.47,.34),(.44,.62),(.24,.86),(0,1.08),(-.24,.86),(-.44,.62),(-.47,.34),(-.30,.10)]
def vines(loc,n=6,ln=.8,out=(0,-1),seed=0,spread=.30,leaf=.075,reach=.10):
    """trailing stems: out over the edge, then down, heart-shaped leaves"""
    r=random.Random(seed); V=[];F=[];MI=[]; o=Vector((out[0],out[1],0)).normalized(); s_=Vector((-o.y,o.x,0))
    def quadstrip(p,q,w):
        i=len(V); d=(q-p).normalized(); a=d.cross(Vector((.3,.5,.8))).normalized()*w; b=d.cross(a).normalized()*w
        for e in(p,q):
            for v in(a,b,-a,-b): V.append(e+v)
        for k in range(4): F.append((i+k,i+(k+1)%4,i+4+(k+1)%4,i+4+k)); MI.append(3)
    for j in range(n):
        p=Vector(loc)+s_*r.uniform(-spread,spread)+o*r.uniform(-.06,.02)+Vector((0,0,.03)); L_=ln*r.uniform(.45,1.1); w1,w2=r.uniform(0,6),r.uniform(0,6); t=0; k=0; re=reach*r.uniform(.6,1.5)
        while t<L_:
            f=min(1,t/max(.03,re*1.6)); d=o*(1-f)*.9+Vector((0,0,-1))*(f+.05)+s_*.35*math.sin(w1+t*7)+o*.18*math.sin(w2+t*9)*f; q=p+d.normalized()*.032; quadstrip(p,q,.0016); p=q; t+=.032; k+=1
            if r.random()<.86:
                sd=1 if k%2 else -1; z=leaf*r.uniform(.55,1.2)*(1-.35*t/L_); dr=(s_*sd*r.uniform(.4,1)+o*r.uniform(.25,.9)+Vector((0,0,-r.uniform(.3,1.0)))).normalized(); nr=(o*r.uniform(.5,1)+Vector((0,0,r.uniform(.2,.9)))+s_*r.uniform(-.4,.4)).normalized(); sx=dr.cross(nr).normalized(); nr=sx.cross(dr); i=len(V); b0=p+dr*.012
                V.append(b0+dr*z*.5-nr*z*.05)
                for x,y in HEART: V.append(b0+sx*x*z+dr*y*z+nr*(abs(x)*.26-.10*y*y)*z)
                for h in range(10): F.append((i,i+1+h,i+1+(h+1)%10)); MI.append(r.choice((0,0,1,1,2)))
    me=D.meshes.new('vi'); me.from_pydata(V,[],F)
    for m in(*LV,stem): me.materials.append(m)
    me.polygons.foreach_set('material_index',MI); me.shade_smooth(); link(D.objects.new('vi',me))
def part(path,k,loc,rot,s,tilt=(0,0)): put(path,loc,rot,s,part=k,tilt=tilt)
def tree(x,y,kind=0,H=2.2,m=None,r=.25,seed=0):
    m=m or pots[seed%4]; ph=.46; pot((x,y,Z0+.012),r,ph,m); z=Z0+ph-.04
    if kind==0:
        for a in range(3): part('pachira_aquatica_01/1k',(7,6,5)[a],(x+.07*math.cos(a*2.1+seed),y+.07*math.sin(a*2.1+seed),z),seed*1.7+a*2.1,(H-ph)/1.89*(1,.86,.72)[a])
    elif kind==1: put('tree_small_02/1k',(x,y,z),seed*1.3,(H-ph)/4.53,center=True)
    elif kind==2:
        for a in range(7): part('anthurium_botany_01/1k',a%6,(x+.09*math.cos(a*.9),y+.09*math.sin(a*.9),z),seed+a*.9,(H-ph)/.49*(.62+.38*((a*5)%7)/7),(.16*math.sin(a),.16*math.cos(a)))
    else:
        for a in range(8): part('calathea_orbifolia_01/1k',a%5,(x+.07*math.cos(a*.8),y+.07*math.sin(a*.8),z),seed+a*.8,(H-ph)/.42*(.6+.4*((a*3)%8)/8),(.2*math.sin(a),.2*math.cos(a)))
def fern(x,y,z,s=1,seed=0,cord=True,m=None,vine=True):
    """hanging basket"""
    m=m or [cloth('hessian_380',3,(1,.86,.66)),potw,terr][seed%3]; lathe([(.001,0),(.07*s,.005),(.13*s,.06*s),(.165*s,.15*s),(.17*s,.17*s),(.158*s,.17*s),(.15*s,.14*s)],(x,y,z),m,40); lathe([(.001,.145*s),(.155*s,.145*s)],(x,y,z),soil,30)
    if cord:
        top=Vector((x,y,Z1+.02)); bar=Vector((x,y,z+.62*s+.17)); 
        for a in range(3): p=Vector((x+.165*s*math.cos(a*2.09),y+.165*s*math.sin(a*2.09),z+.165*s)); rod(p,bar,.0022,cream_)
        rod(bar,top,.0026,cream_)
    for a in range(5): part('fern_02/1k',a%4,(x+.05*math.cos(a*1.25),y+.05*math.sin(a*1.25),z+.12*s),seed+a*1.25,s*(1.15 if a%2 else 1.35),(.28*math.sin(a*1.25),.28*math.cos(a*1.25)))
    if vine:
        for a in range(3): vines((x+.15*s*math.cos(a*2.1+seed),y+.15*s*math.sin(a*2.1+seed),z+.15*s),2,.75*s,(math.cos(a*2.1+seed),math.sin(a*2.1+seed)),seed*7+a,.07,.06,.05)
def rod(p,q,r,m):
    d=q-p; o=box(-r,r,-r,r,0,d.length,m,0,'rod'); o.matrix_world=Matrix.Translation(p)@d.to_track_quat('Z','Y').to_matrix().to_4x4()
def small(x,y,z,seed=0,s=1):
    """a table plant"""
    k=seed%4
    if k==0: put('potted_plant_04/1k',(x,y,z),seed,1.1*s); return
    pot((x,y,z),.075*s,.12*s,pots[seed%4],.8)
    if k==1:
        for a in range(4): part('fern_02/1k',a,(x,y,z+.10*s),seed+a*1.6,.62*s,(.25*math.sin(a),.25*math.cos(a)))
    elif k==2:
        for a in range(5): part('calathea_orbifolia_01/1k',a,(x,y,z+.10*s),seed+a*1.3,.72*s,(.3*math.sin(a),.3*math.cos(a)))
    else: [vines((x+.05*s*math.cos(a*1.6),y+.05*s*math.sin(a*1.6),z+.11*s),2,.30*s,(math.cos(a*1.6),math.sin(a*1.6)),seed+a,.04,.055,.07) for a in range(4)]
def bunch(x,y,z,path='ceramic_vase_03/1k',s=.8,seed=0,h=.41,fl='periwinkle_plant/1k',k=1.0):
    put(path,(x,y,z),seed,s); n=6 if 'peri' in fl else 1
    for a in range(5): part(fl,a%n,(x,y,z+h*s-.10),seed+a*1.3,k*(.9+.1*a),(.16*math.sin(a*1.3),.16*math.cos(a*1.3)))
def sconce(x,y,z,n,w=16):
    lathe([(.001,0),(.045,0),(.045,.012),(.001,.012)],(x,y,z),brass,24).rotation_euler=(0,math.pi/2*n[0],0) if n[0] else (math.pi/2,0,0); c=(x+n[0]*.10,y+n[1]*.10,z); rod(Vector((x,y,z)),Vector(c),.006,brass); lathe([(.045,-.09),(.062,.09),(.060,.09),(.043,-.09)],c,emi('shade2',(1,.74,.48),2.6) if not D.materials.get('shade2') else D.materials['shade2'],28); area((c[0],c[1],z+.11),(c[0],c[1],z+2),.08,.08,w); area((c[0],c[1],z-.11),(c[0],c[1],z-2),.08,.08,w*.8)
def curtain(x0,y0,x1,y1,z0,z1,m,f=9,amp=.045,seed=0):
    n=f*14; d=Vector((x1-x0,y1-y0,0)); nr=Vector((-d.y,d.x,0)).normalized(); V=[];F=[]
    for j in range(10):
        t=j/9
        for i in range(n+1): u=i/n; a=amp*(.75+.4*t)*math.sin(u*f*2*math.pi+.5*math.sin(u*9+seed)+.25*t*math.sin(u*23)); p=Vector((x0,y0,0))+d*u+nr*a; V.append((p.x,p.y,z1+(z0-z1)*t))
    for j in range(9):
        for i in range(n): k=j*(n+1)+i; F.append((k,k+1,k+n+2,k+n+1))
    me=D.meshes.new('cu'); me.from_pydata(V,[],F); me.materials.append(m); me.shade_smooth(); link(D.objects.new('cu',me)); rod(Vector((x0,y0,z1+.02)),Vector((x1,y1,z1+.02)),.012,brass)
def books(x,y,z,n=3,rot=0,seed=0):
    r=random.Random(seed)
    for i in range(n): h=r.uniform(.022,.042); rbox((x,y,z),(r.uniform(.22,.28),r.uniform(.16,.20),h-.001),plain(f'bo{seed}{i}',[(.55,.50,.42),(.10,.16,.18),(.45,.16,.08),(.20,.28,.20),(.70,.52,.25)][r.randrange(5)],.6),rot+r.uniform(-.2,.2),.002); z+=h
    return z
def candle(x,y,z,h=.10): lathe([(.001,0),(.032,0),(.034,.004),(.034,h*.8),(.030,h*.8),(.030,.01),(.001,.01)],(x,y,z),clear,24); lathe([(.001,.011),(.028,.011),(.028,h*.45),(.001,h*.45)],(x,y,z),plain('wax2',(.85,.80,.68),.5),20); lathe([(.001,h*.5),(.005,h*.55),(.001,h*.72)],(x,y,z),emi('flame2',(1,.55,.18),40),10)
def floorlamp(x,y,w=40): lathe([(.14,0),(.15,.012),(.012,.022),(.012,1.45)],(x,y,Z0+.012),brass,32); lathe([(.20,0),(.15,.30),(.149,.30),(.199,0)],(x,y,Z0+1.36),emi('shade3',(1,.72,.45),2.0) if not D.materials.get('shade3') else D.materials['shade3'],40); area((x,y,Z0+1.5),(x,y,0),.2,.2,w)
def beams(k,m,xs=(-2.0,-.4,1.2,2.8,4.4,6.0)):
    for x in xs: box(x-.06,x+.06,RY[k],RY[k]+7.2,Z1-.16,Z1+.03,m,.008)
W6=lambda i:['a0','a1','a2','a3','a4','a5'][i%6]
# ---- the same care at every doorway
for k in range(6):
    y=RY[k]; near_=k in ONLY
    if not near_ and k<min([q for q in ONLY if q>=0] or [0]): continue
    tree(-2.05,y+6.55,(0,1,0,2,1,0)[k],(2.35,2.5,2.3,1.7,2.55,2.35)[k],seed=k); fern(-1.75,y+(2.6,3.4,2.2,2.5,3.2,2.4)[k],Z0+2.05,1.0,seed=k,vine=near_)
if 6 not in ONLY and os.path.exists('/home/claude/work/real/art/garden.png'):
    gm=pic('garden'); gb=gm.node_tree.nodes['Principled BSDF']; gi=next(n for n in gm.node_tree.nodes if n.type=='TEX_IMAGE'); gm.node_tree.links.new(gi.outputs[0],gb.inputs['Emission Color']); gb.inputs['Emission Strength'].default_value=.55; M=Matrix(((1,0,0),(0,0,-1),(0,1,0))).to_4x4(); M.translation=Vector(((XL+XR)/2,RY[6]+7.1,Z0+1.6)); quad(M,9.4,3.2,gm)
def mould(x,ys,z0=.30,z1=2.85,n=(1,0),m=None):
    '''wall panels: a thin raised frame around each field'''
    s=n[0]*.014
    for a,b in ys:
        for q in((a,b,z0,z0+.028),(a,b,z1-.028,z1),(a,a+.028,z0,z1),(b-.028,b,z0,z1)): box(min(x,x+s),max(x,x+s),q[0],q[1],Z0+q[2],Z0+q[3],m,.004)
if -1 in ONLY:
    carpet('r0',-6.7,4.75,3.9,2.7); carpet('r3',1.3,5.2,2.3,3.2,.0); tree(-3.35,7.6,0,2.5,potw,.27,1); tree(-1.75,7.85,1,2.7,potw,.28,3); fern(3.5,6.7,Z0+2.25,1.0,5); fern(4.9,7.9,Z0+2.3,.9,1); tree(4.45,7.85,2,1.5,potd,.22,2); tree(-10.0,2.0,1,2.9,potd,.34,2); tree(9.6,7.6,0,2.6,potw,.28,4); tree(8.9,4.6,2,1.7,terr,.25,5); tree(.55,.75,3,1.25,potw,.22,6) if 0 else None
    fern(-8.6,4.2,Z0+2.1,1.1,1); fern(-4.9,2.6,Z0+2.25,1.0,2); fern(-.2,6.6,Z0+2.3,1.0,0) if 0 else None; fern(8.9,2.6,Z0+2.1,1.1,4)
    for i,x in enumerate((-8.1,-6.3,-4.4,-2.3)): vines((x,8.17,Z0+2.02 if i%2 else Z0+1.5),7,.85,(0,-1),30+i,.28)
    small(7.6,5.75,Z0+1.10,2,1.5); z=books(4.75,5.72,Z0+1.10,3,.2,4); bunch(4.1,5.8,Z0+1.45-.03,'brass_vase_03/1k',.01,2) if 0 else None; bunch(6.9,5.95,Z0+1.10,'ceramic_vase_04/1k',.8,3,.34); vines((8.0,5.40,Z0+1.12),5,.6,(0,-1),51,.16)
    art('a3',(10.58,4.2,Z0+1.75),.85,(-1,0)); art('a1',(10.58,5.5,Z0+1.75),.85,(-1,0)); put('throw_pillows_01/1k',(-7.9,3.45,Z0+.48),2.4,.55) if 0 else None; candle(-6.9,4.7,Z0+.41); books(-6.6,5.15,Z0+.41,3,1.3,7); small(-2.6,5.3,Z0+.775,1,1.2); floorlamp(-9.0,6.0,55); put('marble_bust_01/1k',(-8.9,8.35,Z0+.03),.2,1) if 0 else None
# ---- 0 restaurant
if 0 in ONLY:
    y=RY[0]; vel=cloth('polar_fleece',2.6,(.30,.46,.36),bright=.9); 
    rbox((-2.52,y+3.6,Z0+.012),(.52,5.0,.40),walnut,0,.006); [soft_box((-2.50,y+1.6+i*1.0,Z0+.40),(.54,.97,.13),vel,0,.05) for i in range(5)]; [soft_box((-2.72,y+1.6+i*1.0,Z0+.52),(.15,.97,.46),vel,0,.06) for i in range(5)]
    for i,(yy,n) in enumerate(((1.7,'a5'),(2.75,'a1'),(3.8,'a0'),(4.85,'a4'))): art(n,(XL+.004,y+yy,Z0+1.75),.62,(1,0),[walnut,metal,brass,oak][i])
    sconce(XL,y+2.22,Z0+1.8,(1,0)); sconce(XL,y+4.32,Z0+1.8,(1,0)); table(-1.75,y+2.35,(1.57,),9) if 0 else None
    for i,x in enumerate((3.5,4.7,5.9)): vines((x,y+6.84,Z0+1.89),8,.55,(0,-1),60+i,.30,.07)
    for x,yy,s in((4.9,3.0,1),(5.3,5.35,2)): bunch(x+.16,y+yy+.02,Z0+.765,'brass_vase_03/1k',1.0,s,.2,k=.62)
    carpet('r0',4.75,y+3.9,3.2,4.4,0); tree(2.68,y+6.72,1,2.6,potw,.25,8); [art(n,(XR-.004,y+yy,Z0+1.85),.72,(-1,0),brass) for n,yy in(('a4',2.5),('a3',3.9),('a1',5.3))]; [sconce(XR,y+yy,Z0+1.9,(-1,0),22) for yy in(3.2,4.6,6.0)]; small(4.35,y+6.88,Z0+.90,2,1.3); small(5.3,y+6.88,Z0+.90,1,1.3); tree(6.1,y+2.0,0,2.3,terr,.25,3); fern(3.9,y+1.9,Z0+2.25,1,3); fern(6.0,y+6.0,Z0+2.2,1,4)
    for z in(.35,): [lathe([(.001,0),(.034,0),(.034,.003),(.005,.006),(.004,.075),(.036,.13),(.037,.16),(.031,.205)],(3.25+i*.085,y+6.95,Z0+.90),clear,24) for i in range(1)] if 0 else None
# ---- 1 bar
if 1 in ONLY:
    y=RY[1]
    for j,z in enumerate((1.45,1.90,2.35)):
        for a,b in((2.25,3.15),(5.62,6.52)): box(a,b,y+6.93,y+7.15,Z0+z,Z0+z+.032,oak,.003); box(a,b,y+7.10,y+7.115,Z0+z-.018,Z0+z-.004,warm,0)
        for i in range(7): bottle((5.70+i*.12,y+7.03,Z0+z+.032),(green,amber,clear,oil)[(i+j)%4],.26+.03*(i%3),(black,brass)[i%2],paper if i%2 else None) if j!=1 else lathe([(.001,0),(.030,0),(.034,.10),(.036,.125),(.033,.125),(.029,.006),(.001,.006)],(5.70+i*.12,y+7.03,Z0+z+.032),clear,24)
        small(2.55,y+7.03,Z0+z+.032,(1,3,2)[j],1.15); z_=books(2.95,y+7.03,Z0+z+.032,2+j,1.57,20+j)
    mould(XR,[(y+.5+i*1.55,y+1.95+i*1.55) for i in range(4)],n=(-1,0),m=WL[1]); [art(n,(XR-.016,y+yy,Z0+1.75),w_,(-1,0),f_) for n,yy,w_,f_ in(('a0',4.33,.85,walnut),('a5',5.88,.72,brass),('a2',2.78,.85,walnut))]; [sconce(XR,y+yy,Z0+1.95,(-1,0),20) for yy in(3.55,5.1)]; carpet('r1',-1.7,y+3.4,1.9,4.8,0) if 0 else None; vines((6.0,y+6.90,Z0+2.39),8,.8,(0,-1),71,.34); vines((2.6,y+6.90,Z0+2.39),7,.7,(0,-1),72,.30)
    small(2.75,y+5.35,Z0+1.09,2,1.6); bunch(5.85,y+5.2,Z0+1.09,'ceramic_vase_01/1k',.75,2,.4); [candle(3.4+i*.55,y+5.0,Z0+1.09,.09) for i in range(3)]
    lathe([(.001,0),(.06,0),(.15,.06),(.17,.09),(.16,.09),(.06,.012),(.001,.01)],(3.75,y+5.35,Z0+1.09),cer,48); [ (bpy.ops.mesh.primitive_uv_sphere_add(radius=.038,location=(3.75+a,y+5.35+b,Z0+1.145)),C.object.data.materials.append(D.materials.get('lemo') or plain('lemo',(.78,.55,.04),.45)),bpy.ops.object.shade_smooth()) for a,b in((0,0),(.07,.03),(-.06,.05),(.01,-.07),(-.05,-.04))]
    for i,yy in enumerate((1.3,2.5,4.9)): art(W6(i+2),(XL+.004,y+yy,Z0+1.7),.70,(1,0),[brass,oak,metal][i])
    sconce(XL,y+1.9,Z0+1.8,(1,0)); sconce(XL,y+4.1,Z0+1.8,(1,0)); [small(-1.7,y+yy,Z0+.765,s,1) for yy,s in((1.9,1),(4.9,3))]; tree(6.1,y+2.3,1,2.5,potw,.27,2); fern(5.9,y+3.6,Z0+2.15,1,2); fern(2.5,y+1.9,Z0+2.35,1,5)
# ---- 2 shop
if 2 in ONLY:
    y=RY[2]; carpet('r1',4.5,y+4.3,3.0,2.1,0); carpet('r2',-1.75,y+4.5,1.7,2.3,0); lin=cloth('rough_linen',1.6,(1,.93,.82),bright=1.1)
    vines((3.0,y+6.76,Z0+1.99),7,.6,(0,-1),80,.3); vines((5.1,y+6.76,Z0+1.99),7,.6,(0,-1),81,.3); small(4.0,y+6.95,Z0+1.985,2,1.3); small(3.4,y+6.95,Z0+1.985,1,1.2)
    bunch(5.0,y+4.45,Z0+.775,'ceramic_vase_02/1k',.9,1,.31); put('throw_pillows_01/1k',(-1.72,y+4.95,Z0+.50),2.0,.5) if 0 else None
    # the tall mirror and a fitting corner
    rbox((XL+.03,y+2.6,Z0+.05),(.05,.95,2.05),oak,0,.008); mr=plain('mirr',(.92,.92,.92),.01,1); rbox((XL+.057,y+2.6,Z0+.11),(.006,.83,1.93),mr,0,0); [art(W6(i),(XL+.004,y+yy,Z0+1.75),.6,(1,0),walnut) for i,yy in((4,4.1),(0,5.0))]; sconce(XL,y+1.75,Z0+1.8,(1,0)); sconce(XL,y+3.4,Z0+1.8,(1,0))
    mould(XR,[(y+.5,y+1.8),(y+1.9,y+3.1)],n=(-1,0),m=WL[2]); curtain(4.6,y+.25,6.45,y+.25,Z0+.03,Z0+2.5,lin,10,.05,1); tree(6.1,y+2.2,0,2.35,potw,.26,2); fern(3.2,y+3.2,Z0+2.3,1,1); fern(5.7,y+5.9,Z0+2.35,.9,4); floorlamp(-2.45,y+5.4,35)
# ---- 3 food store
if 3 in ONLY:
    y=RY[3]; kr=cloth('hessian_380',3,(1,.90,.72)) 
    for i in range(3): soft_box((2.55+i*.02,y+5.55+i*.42,Z0+.012),(.40,.40,.42+.05*i),kr,.2*i,.10)
    put('CashRegister_01/1k',(4.72,y+4.55,Z0+.962),.0,.72); [small(3.72+i*.22,y+4.72,Z0+.962,(2,1,2)[i],.95) for i in range(0)]; 
    for i in range(4): pot((3.72+i*.19,y+4.74,Z0+.962),.07,.11,terr,.8); [part('shrub_04/1k',0,(3.72+i*.19+.02*math.cos(a*1.57),y+4.74+.02*math.sin(a*1.57),Z0+1.05),i+a*1.57,.9+.2*(i%2),(.22*math.sin(a*1.57),.22*math.cos(a*1.57))) for a in range(4)]
    # a basket of bread and one of lemons at the foot of the counter
    bas=cloth('hessian_380',4,(1,.74,.46),nor=2); bread=plain('bread',(.46,.24,.09),.8)
    for j,x in enumerate((3.95,4.75,5.5)):
        lathe([(.001,0),(.17,0),(.22,.18),(.235,.20),(.215,.20),(.16,.02),(.001,.02)],(x,y+3.85,Z0+.012),bas,40)
        for i in range(12):
            a=i*2.4; r=.03+.045*math.sqrt(i); zz=Z0+.19+.03*(i%3)
            if j==1: soft_box((x+r*math.cos(a),y+3.85+r*math.sin(a),zz-.02),(.20,.085,.075),bread,a,.035) if i<7 else None
            else: bpy.ops.mesh.primitive_uv_sphere_add(radius=.042,location=(x+r*math.cos(a),y+3.85+r*math.sin(a),zz)); C.object.scale=(1,1,1.15 if j==0 else .95); C.object.data.materials.append(D.materials.get(f'fr{j}') or plain(f'fr{j}',(.80,.58,.05) if j==0 else (.62,.07,.03),.42)); bpy.ops.object.shade_smooth()
    for i,x in enumerate((2.9,4.4,5.9)): vines((x,y+6.70,Z0+2.10),7,.55,(0,-1),90+i,.3)
    for i,x in enumerate((3.5,5.2)): fern(x,y+5.7,Z0+2.25,1,i+1)
    fern(2.6,y+2.2,Z0+2.3,1,2); tree(6.05,y+3.3,0,2.2,terr,.24,6); [art(W6(i+1),(XL+.004,y+yy,Z0+1.9),.55,(1,0),oak) for i,yy in((0,1.4),(3,2.25),(1,5.4))]; put('wooden_bench' and 'painted_wooden_bench/1k',(-2.45,y+5.35,Z0+.012),1.57,1.05); [small(-2.45,y+5.05+i*.3,Z0+.51,1+i,1.1) for i in range(3)]; sconce(XL,y+1.83,Z0+1.9,(1,0))
# ---- 4 design studio
if 4 in ONLY:
    y=RY[4]; carpet('r2',4.5,y+4.5,3.3,2.2,0); carpet('r0',-1.6,y+4.9,1.8,2.4,0)
    # the wall of samples
    cols=[(.55,.13,.05),(.05,.16,.12),(.03,.06,.16),(.72,.55,.32),(.60,.30,.18),(.74,.70,.62),(.30,.38,.25),(.66,.45,.36)]
    rbox((XL+.012,y+3.0,Z0+1.0),(.02,2.6,1.35),cloth('hessian_380',2.4,(1,.92,.80)),0,.003)
    for i in range(26): yy=1.85+(i%9)*.285+RD.uniform(-.03,.03); z=1.12+(i//9)*.42+RD.uniform(-.03,.03); w_=RD.uniform(.13,.22); rbox((XL+.026,y+yy,Z0+z),(.004,w_,RD.uniform(.16,.28)),plain(f'sm{i}',cols[RD.randrange(8)],.7),0,0)
    small(3.55,y+5.02,Z0+.765,1,1.2); bunch(5.62,y+4.55,Z0+.765,'ceramic_vase_03/1k',.7,3,.41); z=books(4.55,y+5.05,Z0+.766,4,.1,31); vines((6.26,y+2.4,Z0+1.55),7,.75,(-1,0),95,.3); vines((6.26,y+4.6,Z0+1.55),7,.65,(-1,0),96,.3); small(6.42,y+3.5,Z0+1.53,2,1.2)
    fern(3.0,y+5.9,Z0+2.3,1,1); fern(6.0,y+6.4,Z0+2.2,1,4); tree(6.05,y+6.55,0,2.3,potw,.26,3) ; floorlamp(-2.4,y+4.1,35); put('side_table_tall_01/1k',(-2.35,y+5.7,Z0+.012),0,.8); small(-2.35,y+5.7,Z0+.625,2,1)
# ---- 5 workshop
if 5 in ONLY:
    y=RY[5]; carpet('r1',-1.7,y+1.8,1.5,2.0,0) if 0 else None
    for a,b in((2.25,3.25),): 
        for z in(1.35,1.85,2.3): box(a,b,y+6.88,y+7.15,Z0+z,Z0+z+.035,walnut,.003)
    for i in range(5): lathe([(.001,0),(.05,0),(.05,.12),(.001,.12)],(2.38+i*.18,y+7.0,Z0+1.385),plain(f'tin{i}',[(.55,.13,.05),(.05,.16,.12),(.72,.55,.32),(.5,.5,.5),(.05,.09,.16)][i],.35,.2),28)
    small(2.5,y+7.0,Z0+1.885,2,1.2); books(2.95,y+7.0,Z0+1.885,4,1.57,41); vines((2.7,y+6.86,Z0+2.35),8,.8,(0,-1),98,.32); small(5.72,y+6.85,Z0+.87,1,1) if 0 else None; vines((5.9,y+6.95,Z0+2.5),6,.5,(0,-1),99,.3) if 0 else None
    put('metal_tool_chest/1k',(-2.35,y+2.6,Z0+.012),1.57,1.1); put('watering_can_metal_01/1k',(-1.95,y+5.9,Z0+.012),1,1); put('wooden_broom/1k',(XL+.10,y+1.3,Z0+.14),1.57,1,tilt=(-.06,0)); [art(W6(i+3),(XL+.004,y+yy,Z0+1.8),.6,(1,0),oak) for i,yy in((0,3.0),(2,3.85))]; sconce(XL,y+3.42,Z0+1.8,(1,0))
    fern(5.9,y+3.0,Z0+2.25,1,3); fern(3.1,y+2.9,Z0+2.4,1,0); tree(6.1,y+1.9,1,2.5,terr,.27,5); small(2.5,y+6.2,Z0+.545,1,1.3)
# ---- 6 home
if 6 in ONLY:
    y=RY[6]; e=y+7.2; lin=cloth('rough_linen',1.6,(1,.95,.88),bright=1.25); curtain(XL+.1,e-.16,XL+.95,e-.16,Z0+.02,Z1-.05,lin,7,.05,2); curtain(5.75,e-.16,XR-.05,e-.16,Z0+.02,Z1-.05,lin,7,.05,3)
    mould(XR,[(y+2.9,y+4.3),(y+4.45,y+5.75),(y+5.9,y+6.95)],n=(-1,0),m=WL[6]); mould(XL,[(y+.5+i*1.6,y+2.0+i*1.6) for i in range(4)],n=(1,0),m=WL[6]); TXX,TYY=-1.75,y+3.0; put('round_wooden_table_02/1k',(TXX,TYY,Z0+.012),0,(1.25,1.25,1)); [put('dining_chair_02/1k',(TXX+.80*math.cos(a),TYY+.80*math.sin(a),Z0+.012),a-math.pi/2,1) for a in(1.3,3.2,4.9)]; bunch(TXX,TYY,Z0+.765,'ceramic_vase_02/1k',.85,2,.31); pendant(TXX,TYY,Z0+1.9,.24,cloth('hessian_380',3,(1,.86,.66)),50)
    art('a2',(XR-.004,y+5.1,Z0+1.95),1.05,(-1,0)); art('a3',(XL+.004,y+5.0,Z0+1.8),.8,(1,0)); books(4.45,y+5.0,Z0+.465,2,.4,61) ; candle(4.25,y+4.55,Z0+.465); small(2.95,y+5.9,Z0+.02,0,1) if 0 else None
    th=cloth('knitted_fleece',2.4,(1,.72,.52)); soft_box((5.0,y+5.72,Z0+.405),(.55,.85,.035),th,.06,.016); tree(2.55,y+6.0,0,2.5,potw,.27,2); tree(6.05,y+5.75,1,2.5,terr,.27,3); tree(-2.2,y+5.4,2,1.7,potd,.24,1); fern(5.9,y+2.9,Z0+2.25,1,1); fern(2.9,y+2.3,Z0+2.45,1,4); small(6.25,y+.6,Z0+.92,1,1.3); small(6.25,y+1.2,Z0+.92,2,1.2); vines((6.27,y+1.9,Z0+2.33),7,.6,(-1,0),88,.35)

for k in(3,6):
    if k in ONLY: beams(k,walnut if k==3 else oak)

if 6 in ONLY: # evening on the terrace: strings of small lights, a table, pots
    e=RY[6]+7.2
    for a,b,c in((XL-1,XR+1,1.6),(XL-1,XR+1,3.1),(XR+1,XL-1,4.6)):
        pr=None
        for i in range(25):
            t=i/24; p=Vector((a+(b-a)*t,e+c+(.5-t)*.8,Z0+2.95-1.1*(1-(2*t-1)**2)*.45))
            if pr: rod(pr,p,.004,black)
            if i%2: lathe([(.001,-.075),(.02,-.065),(.03,-.04),(.022,-.012),(.012,0)],p,bulb,12)
            pr=p
    put('outdoor_table_chair_set_01/1k',(2.6,e+2.5,Z0-.02),1.2,1.0); [pot((x,e+1.0,Z0-.02),.26,.44,terr) or (tree(x,e+1.0,kk,hh,terr,.26,int(x*3)%7)) for x,kk,hh in((-1.9,0,2.0),(6.0,3,1.3))]; area((2,e+2.4,Z0+2.7),(2,e+2.4,0),6,2,120,(1,.72,.45))
