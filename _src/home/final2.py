import sys,os
os.environ.update(LAND='1',ROOMS='-1,0')
exec(open('/home/claude/work/real/scene2.py').read()); import time; t=time.time(); O='/home/claude/work/real/out/'; os.makedirs(O,exist_ok=True); q=float(sys.argv[1]); spp=int(sys.argv[2]); tag=sys.argv[3]
sky('belfast_sunset',246,.10,.46,top=(.30,.38,.60),sat=1.25)
VIEW={'wide':((-22,-35,1.5),(.8,3,5.5),28,2560,1440),'tall':((-20.5,-25,1.4),(-7.2,2,5.0),51,1240,2500)}; n,k=sys.argv[4].split('-'); p,to,f,w,h=VIEW[n]; cam(p,to,f); W,H_=int(w*q),int(h*q)
if k=='z': depth(O+f'{n}-z{tag}.png',W,H_)
else:
    lamps(1 if k=='on' else 0)
    if n=='tall': render(O+f'{n}-{k}{tag}.png',W,H_,spp,.15)
    else: # two halves, joined: the whole frame at once does not fit in memory
        R_=S.render; R_.use_border=True; R_.use_crop_to_border=True; R_.border_min_y,R_.border_max_y=0,1
        for i,(a,b) in enumerate(((0,.53),(.47,1))):
            R_.border_min_x,R_.border_max_x=a,b
            if not os.path.exists(O+f'{n}-{k}{tag}_{i}.png'): render(O+f'tmp_{i}.png',W,H_,spp,.15); os.rename(O+f'tmp_{i}.png',O+f'{n}-{k}{tag}_{i}.png')
print('FINE',n,k,round(time.time()-t),flush=True)
