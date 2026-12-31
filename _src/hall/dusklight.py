"""The island at sunset: a low sun behind the building, and lamps that can be switched off as a group (LAMPS)."""
def bollard(x,y,z): La('props',[(0,0),(.05,0),(.05,.52),(0,.52)],dark,(x,y,z),12); La('props',[(0,.50),(.044,.50),(.044,.60),(0,.60)],bulb,(x,y,z),12); La('props',[(0,.60),(.062,.60),(.062,.64),(0,.64)],dark,(x,y,z),12); point(x,y,z+.55,9,(1,.70,.40),.05)
_n0=set(o.name for o in D.objects if o.type=='LIGHT')
for k in range(0,34,5):
    y=F-9.2-k*.40; cx=.6+.9*math.sin(k*.11)
    for s in (-1,1): bollard(cx+s*1.62,y,max(ground(cx+s*1.62,y),-.7))
for y in range(-20,108,9): x=11.3+.5*math.sin(y); bollard(x,y+3.5,ground(x,y+3.5))
def sunset(k=1.0):
    t=nodes(S.world); t.nodes.clear(); bg=t.nodes.new('ShaderNodeBackground'); ou=t.nodes.new('ShaderNodeOutputWorld'); t.links.new(bg.outputs[0],ou.inputs[0]); co=t.nodes.new('ShaderNodeTexCoord'); sp=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(co.outputs['Generated'],sp.inputs[0]); r=ramp(t,sp.outputs[2],[(0,(.70,.36,.22)),(.10,(.46,.31,.30)),(.33,(.15,.20,.31)),(1,(.045,.085,.16))]); t.links.new(r.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=.95*k
    su=D.lights.new('s','SUN'); su.energy=3.6*k; su.angle=.03; su.color=(1,.47,.22); so=link(D.objects.new('sunset',su)); so.rotation_euler=Vector((.60,-.79,-.115)).to_track_quat('-Z','Y').to_euler()
def lamps():
    n=set(o.name for o in D.objects)
    for i in range(7): y=Y0[i]+LEN[i]/2; area((W+.25,y,2.2),(W+5,y,.6),3.2,LEN[i]*24,(1,.70,.42),LEN[i]-.6)
    area((.6,F-.5,2.0),(.6,F-5,.6),2.4,230,(1,.70,.42),3); area((1,F-1.9,RH-.06),(1,F-1.9,0),1.6,230,(1,.72,.44),9); area((W+.25,F+7,2.8),(W+5,F+7,.6),4.6,430,(1,.70,.42),13)
    for q in range(-5,7,2): spot((q,F-2.9,RH+.3),(q*.9,F-3.3,RH+2.4),25,1.6,(1,.8,.55))
    for x,y,h,l,a,z_ in PALMS: # from the ground, up the trunk
        c=Vector((x+math.cos(a)*l*.8,y+math.sin(a)*l*.8,ground(x,y)+h)); b=Vector((x+.9,y-1.0,ground(x+.9,y-1.0)+.12)); spot(tuple(b),tuple(c),950,.55,(1,.72,.42))
    return [o for o in D.objects if o.name not in n]+[o for o in D.objects if o.type=='LIGHT' and o.name in n and o.name!='sunset']
