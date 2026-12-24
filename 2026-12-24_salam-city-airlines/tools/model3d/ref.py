from plane import *
import time
bpy.ops.wm.read_factory_settings(use_empty=True)
D=sys.argv[1]=='d'; sc=setup(w=1152,h=2048,spp=8 if D else 28,transp=False,pct=25 if D else 100); cam=camera()
S9='10000-meters-high-in-the-sky-9_95dc2b5f.exr'; S12='10000-meters-high-in-the-sky-12_413300dd.exr'
L=bpy.data.lights.new('s','SUN'); L.angle=.03; sun=bpy.data.objects.new('sun',L); sc.collection.objects.link(sun)
# livery, gear, camera, target, lens, roll, sky, rot, sun
R={'burst':('base',0,(82,26,7),(14,2,6),40,-.22,S9,.4,(-.5,-.75,-.3)),
'nose':('base',1,(66,7.5,1.3),(20,.6,5.4),58,0,S9,.6,(-.8,-.45,-.3)),
'hero':('base',0,(76,44,-9),(8,1,6.5),46,.50,S9,.4,(-.5,-.75,-.3)),
'takeoff':('base',1,(66,40,-5),(8,2,6),44,.28,S9,.4,(-.5,-.75,-.3)),
'fin':('base',0,(-58,22,9),(-20,1,9.5),46,-.30,S9,1.4,(.4,-.85,-.3)),
'engine':('base',0,(23,19.5,3.0),(6,7.2,3.6),38,-.12,S9,.2,(-.6,-.7,-.3)),
'wing':('base',0,(-30,17,14),(-6,24,6.6),30,.12,S9,2.0,(-.4,-.6,-.5)),
'merah':('merah',0,(60,54,24),(8,1,6),43,-.52,S12,.9,(-.45,-.75,-.4)),
'hitam':('hitam',0,(66,50,-8),(7,1,6.5),43,.52,S12,2.2,(-.45,-.75,-.3)),
'visit':('visit',0,(44,66,24),(4,2,6),40,-.56,S9,3.2,(-.35,-.8,-.4)),
'hajj':('hajj',0,(46,66,-6),(4,2,7),40,.56,S9,3.2,(-.35,-.8,-.35)),
'palestine':('palestine',0,(42,66,18),(4,2,6),40,-.56,S9,1.0,(-.35,-.8,-.4)),
'river':('river',0,(50,64,-7),(5,2,7),40,.56,S9,1.0,(-.4,-.8,-.35)),
'city':('city',0,(42,66,22),(4,2,6),40,-.56,S9,2.4,(-.35,-.8,-.4)),
'auto':('auto',0,(54,62,-7),(5,2,7),40,.56,S12,1.6,(-.4,-.8,-.35))}
last=None
for n in sys.argv[2:]:
    k,g,l,t,f,ro,sky,rot,sd=R[n]
    if last!=(k,g):
        for o in list(sc.collection.objects):
            if o not in (cam,sun): bpy.data.objects.remove(o)
        p=Plane('P'+n,k,gear=bool(g)); tyres(p); last=(k,g)
    world(sky,1.0,rot); L.color=(1,.82,.62); L.energy=3.2; sun.rotation_euler=Vector(sd).to_track_quat('-Z','Y').to_euler()
    a=time.time(); look(cam,l,t,ro,f); sc.render.filepath=B+f"ref/{'d' if D else 's'}_{n}.png"; bpy.ops.render.render(write_still=True); print(n,round(time.time()-a,1),flush=True)
