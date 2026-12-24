from plane import *
import time
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=setup(pct=50,spp=12,transp=False); cam=camera(); world('10000-meters-high-in-the-sky-9_95dc2b5f.exr',1.1,float(sys.argv[2]) if len(sys.argv)>2 else 0)
p=Plane('A',sys.argv[1]); tyres(p); print('built',flush=True)
sun=bpy.data.lights.new('s','SUN'); sun.energy=3.2; sun.angle=.02; sun.color=(1,.80,.58); so=bpy.data.objects.new('s',sun); sc.collection.objects.link(so); so.rotation_euler=Vector((-.45,-.75,-.42)).to_track_quat('-Z','Y').to_euler()
V=[((95,70,14),(2,0,6),55),((62,3,6.0),(20,0,5),70),((30,55,26),(-6,0,7),45),((22,17,3.4),(11,9,3.2),40),((-14,26,14),(-26,0,12),50),((48,12,9),(28,0,5.4),60)]
for i,(l,t,f) in enumerate(V):
    if len(sys.argv)>3 and str(i) not in sys.argv[3]: continue
    a=time.time(); look(cam,l,t,0,f); sc.render.filepath=B+f'_v{i}.png'; bpy.ops.render.render(write_still=True); print(i,round(time.time()-a,1),flush=True)
