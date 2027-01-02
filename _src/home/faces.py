# the mouth shapes and the blink of one consultant, as small crops of the two pictures where they are seen
import os,sys,json
NAME_=sys.argv[1]; TAG_=sys.argv[2]; WH_=int(sys.argv[3]); SPP_=int(sys.argv[4]); J=json.load(open('/home/claude/work/real/out/track.json')); FS_=[f for f in J['F']+J['M'] if f['n'] in('t-a-'+NAME_,'w-a-'+NAME_,'m-'+NAME_)]
os.environ.update(ROOMS=FS_[-1]['rooms'],LAND='0',FACES='1'); exec(open('/home/claude/work/real/walk.py').read().split("for f in fs:")[0].replace("TR=json.load","TR=json.load").replace("names=sys.argv[6].split(',')","names=[q['n'] for q in fs]").replace("FS_=[f for","FS_=[f for")) if 0 else None
_s=open("/home/claude/work/real/walk.py").read(); AIM_SRC_=_s[_s.index("def aim"):_s.index("def deep")]
import time; t=time.time(); exec(open('/home/claude/work/real/scene2.py').read()); sky('b',246,.10,.46,top=(.30,.38,.60),sat=1.25); lamps(1); O='/home/claude/work/real/out/'+TAG_+'/'
exec(AIM_SRC_)
from bpy_extras.object_utils import world_to_camera_view as W2
h=Vector(PEOPLE[NAME_]['head']); R_={}
for f in FS_:
    aim(f); w={'tall':1120,'wide':2200}.get(f.get('set'),2000); H_=round(w/f['ar']); S.render.resolution_x=w; S.render.resolution_y=H_; C.view_layer.update(); c=S.camera; d=(h-c.location).length; u=W2(S,c,h); rx=.17/(d*math.tan(math.radians(f['fov']/2))*2*f['ar']); ry=.19/(d*math.tan(math.radians(f['fov']/2))*2)
    x0,x1=round((u.x-rx)*w)/w,round((u.x+rx)*w)/w; y0,y1=round((u.y-ry)*H_)/H_,round((u.y+ry)*H_)/H_; S.render.use_border=True; S.render.use_crop_to_border=True; S.render.border_min_x,S.render.border_max_x,S.render.border_min_y,S.render.border_max_y=x0,x1,y0,y1; R_[f['n']]=[x0,y0,x1-x0,y1-y0]
    for st in VAR:
        for q in VAR:
            for o in VAR[q]: o.hide_render=q!=st
        render(O+f"{f['n']}-face-{st}.png",w,H_,SPP_,.15)
json.dump(R_,open(O+f'face-{NAME_}.json','w')); print('FINE',NAME_,round(time.time()-t))
