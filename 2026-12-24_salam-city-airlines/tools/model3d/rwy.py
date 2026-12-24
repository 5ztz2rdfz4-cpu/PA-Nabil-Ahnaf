from plane import *
import time
from mathutils import Matrix
bpy.ops.wm.read_factory_settings(use_empty=True)
D=sys.argv[1]=='d'; sc=setup(w=1152,h=2048,spp=8 if D else 28,transp=False,pct=25 if D else 100); cam=camera()
L=bpy.data.lights.new('s','SUN'); L.angle=.02; L.color=(1,.78,.55); L.energy=3.0; sun=bpy.data.objects.new('sun',L); sc.collection.objects.link(sun)
def mat(n,c,r=.8):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; return m
def quad(x0,x1,y0,y1,z,m):
    me=bpy.data.meshes.new('q'); me.from_pydata([(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[],[(0,1,2,3)]); o=bpy.data.objects.new('q',me); me.materials.append(m); sc.collection.objects.link(o); return o
p=Plane('P','base',gear=True); tyres(p); bpy.context.view_layer.update()
pts=[(o.matrix_world@Vector(c),o) for o in sc.collection.all_objects if o.type=='MESH' for c in o.bound_box]
zmin=min(v.z for v,o in pts); near=[v.x for v,o in pts if v.z<zmin+.05]; print('zmin',zmin,'x',min(near),max(near)); xm=min(near)+1.6
asp=mat('a',(.055,.057,.062),.55); wh=mat('w',(.8,.8,.78),.6); gr=mat('g',(.055,.085,.03),.95); sh=mat('sh',(.10,.10,.10),.8)
G=zmin
quad(-3000,3000,-1500,1500,G-.03,gr); quad(-3000,3000,-38,38,G-.02,sh); quad(-3000,3000,-30,30,G-.01,asp)
for s in (-1,1): quad(-3000,3000,s*28.6-.45,s*28.6+.45,G,wh)
for i in range(-60,60): quad(i*50,i*50+30,-.45,.45,G,wh)
for x in (120,270): 
    for s in (-1,1): quad(x,x+45,s*9,s*18,G,wh) if x==120 else [quad(x,x+22,s*(9+3*j),s*(9+3*j)+1.8,G,wh) for j in range(3)]
em=bpy.data.materials.new('l'); em.use_nodes=True; em.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,.85,.6,1); em.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=30
for i in range(-50,50):
    for s in (-1,1):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.22,segments=8,ring_count=6,location=(i*60,s*31,G+.3)); bpy.context.object.data.materials.append(em)
plane=[o for _,o in pts]; roots={o for o in plane}; 
for o in list(roots):
    while o.parent: o=o.parent
    roots.add(o)
roots=[o for o in roots if o.parent is None]; M0={o:o.matrix_world.copy() for o in roots}
def pose(pitch,dz,roll=0):
    T=Matrix.Translation((xm,0,G+dz))@Matrix.Rotation(-pitch,4,'Y')@Matrix.Rotation(roll,4,'X')@Matrix.Translation((-xm,0,-G))
    for o in roots: o.matrix_world=T@M0[o]
h=G
# pitch, lift, cam, target, lens, roll, hdr, rot, sun
R={'lineup':(0,0,(96,0,h+1.3),(20,0,h+8.6),58,0,(-.75,-.5,-.22)),
'rotate':(.17,.05,(80,28,h+1.5),(11,1,h+9.8),47,.0,(-.5,-.75,-.28)),
'liftoff':(.22,9,(96,20,h+1.2),(14,0,h+15),50,.0,(-.5,-.75,-.28)),
'touch':(.095,.0,(-104,12,h+10.5),(-2,1,h+7.0),50,0,(.35,-.8,-.25)),
'touch2':(.085,.0,(58,30,h+1.5),(0,2,h+6.5),42,0,(-.5,-.75,-.28))}
for n in sys.argv[2:]:
    pi,dz,l,t,f,ro,sd=R[n]; pose(pi,dz); world('qwantani_dusk_2_puresky.exr',1.1,1.2); sun.rotation_euler=Vector(sd).to_track_quat('-Z','Y').to_euler()
    a=time.time(); look(cam,l,t,ro,f); sc.render.filepath=B+f"ref/{'d' if D else 's'}_{n}.png"; bpy.ops.render.render(write_still=True); print(n,round(time.time()-a,1),flush=True)
