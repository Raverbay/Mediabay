import sys; R_=[int(c) for c in sys.argv[1]]; exec(open('/home/claude/work/hall/big.py').read())
world_sun(); import kit; kit.OUT='/home/claude/work/hall/out2/'; S.view_settings.exposure=.35; box('sea',(600,600,.01),(0,50,-.75),pbr('sea',(.02,.05,.065),.12),0)
BUILD[R_[0]](); i=R_[0]; dummies(i); Y=y0(i)
V={1:[((1.3,1.0,1.65),(-2.6,6.0,1.25),24)],2:[((-.6,8.6,1.6),(2.9,12.2,1.0),24)],3:[((-.4,.9,1.6),(3.0,5.0,.8),24)],4:[((.2,3.0,1.6),(3.7,7.2,1.0),24)],6:[((1.2,9.4,1.75),(-1.2,14.6,1.0),19),((.9,1.4,1.7),(-1.4,7,1.1),22)]}[i]
for n,(p,q,l) in enumerate(V): camera((p[0],Y+p[1],p[2]),(q[0],Y+q[1],q[2]),l); render(f'k{i}{n}',720,450,20)
