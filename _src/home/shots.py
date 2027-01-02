# photographs shown on the screens: the rail of the shop, the jars of the food store
import os,sys; R=sys.argv[1]; os.environ.update(LAND='0',ROOMS=R,NOPPL='1'); exec(open('/home/claude/work/real/scene2.py').read()); sky('b',246,.10,.46,top=(.30,.38,.60),sat=1.25); lamps(1); y=RY[int(R)]
if R=='2':
    for o in list(S.objects):
        if o.type=='MESH' and 3.0<o.matrix_world.translation.x<4.1 and y+4.6<o.matrix_world.translation.y<y+5.7: D.objects.remove(o)
    cam((3.7,y+5.3,Z0+1.25),(6.05,y+4.9,Z0+1.12),42); n='coat'
else:
    cam((4.02,y+3.72,Z0+1.20),(4.05,y+4.5,Z0+1.0),42); n='honey'
    for o in list(S.objects):
        if o.type=='MESH' and o.matrix_world.translation.y<y+4.15 and 3.0<o.matrix_world.translation.x<4.0 and o.matrix_world.translation.y>y+3.9: D.objects.remove(o)
render(f'/home/claude/work/real/out/{n}.png',1100,900,24,.15); print('FINE')
