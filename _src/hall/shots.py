exec(open('/home/claude/work/hall/build.py').read())
import kit; kit.OUT='/home/claude/work/hall/out/'
sea=box('sea',(900,900,.01),(0,20,-.75),pbr('sea',(.02,.05,.065),.12),0); S.view_settings.exposure=.45; Y=y0(1)
area((1.6,Y+3.2,2.2),(2.8,Y+4.7,.8),.8,26,(1,.95,.88))
for i,(y,) in enumerate(((4.0,),(4.75,),(5.45,))): camera((1.15,Y+y-.9,1.12),(2.78,Y+y,.83),62,2.2,(2.75,Y+y,.83)); render('bag-%d'%i,520,640,40)
camera((-2.3,Y+.75,1.5),(-4.05,Y+2.5,1.22),40,2.8,(-4.0,Y+2.0,1.3)); render('coat',900,1100,44)
Y=y0(3); camera((-1.2,Y+3.6,1.5),(3.6,Y+6.6,1.0),20); render('visit',1900,820,44)
