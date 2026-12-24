# 3D words + closing logo. usage: txt3d.py d|f  salam|faith|logo  first last step
from plane import *
import json,math,random
from svgpathtools import parse_path
from shapely.geometry import Polygon
D,which=sys.argv[1],sys.argv[2]; a0,a1,st=[int(x) for x in sys.argv[3:6]]
bpy.ops.wm.read_factory_settings(use_empty=True); sc=setup(1080,1920,spp=8 if D=='d' else 10,transp=True,pct=30 if D=='d' else 100); cam=camera(50); DIST=9.6/math.tan(math.atan(18/50)); look(cam,(0,-DIST,0),(0,0,0),0,50)
sc.render.use_motion_blur=True; sc.render.motion_blur_shutter=.55; sc.cycles.use_adaptive_sampling=True
world('10000-meters-high-in-the-sky-9_95dc2b5f.exr',1.15,2.6)
def light(kind,loc,e,col,size=3,tgt=(0,0,0)):
    L=bpy.data.lights.new('l',kind); L.energy=e; L.color=col; o=bpy.data.objects.new('l',L); sc.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    if kind=='AREA': L.size=size
    else: L.angle=.05
    return o
light('SUN',(-10,-9,7),2.6,(1,.80,.55)); light('AREA',(3,-16,9),1500,(1,.97,.92),7); light('AREA',(9,-6,-6),700,(.55,.72,1),6)
def mat(n,col,met,ro,coat=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; p=m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=(*col,1); p.inputs['Metallic'].default_value=met; p.inputs['Roughness'].default_value=ro
    if 'Coat Weight' in p.inputs: p.inputs['Coat Weight'].default_value=coat
    return m
GOLD=mat('g',(1.0,.56,.12),1,.17); IV=mat('i',(.96,.97,1.0),.78,.20,.5); NAVY=mat('n',(.012,.03,.10),.2,.25,.8)
# studio card behind the camera, seen only in reflections: gives the metal a moving gradient
def card():
    me=bpy.data.meshes.new('card'); w,h,y=46,34,-34; me.from_pydata([(-w,y,-h),(w,y,-h),(w,y,h),(-w,y,h)],[],[(0,1,2,3)]); u=me.uv_layers.new(); 
    for l,c in zip(u.data,((0,0),(1,0),(1,1),(0,1))): l.uv=c
    o=bpy.data.objects.new('card',me); sc.collection.objects.link(o); m=bpy.data.materials.new('card'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); N=t.nodes.new
    tc=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,.95); g=N('ShaderNodeTexGradient'); r=N('ShaderNodeValToRGB'); e=N('ShaderNodeEmission'); q=N('ShaderNodeOutputMaterial'); cr=r.color_ramp
    st=[(.0,(.10,.16,.34)),(.30,(.55,.62,.78)),(.43,(1.0,.93,.80)),(.50,(1.9,1.75,1.5)),(.56,(1.0,.88,.70)),(.70,(.62,.58,.62)),(1,(.16,.22,.42))]
    while len(cr.elements)<len(st): cr.elements.new(.5)
    for el,(k,c) in zip(cr.elements,st): el.position=k; el.color=(*c,1)
    L=t.links.new; L(tc.outputs['UV'],mp.inputs[0]); mp.inputs['Scale'].default_value=(1.0,.9,1); mp.inputs['Location'].default_value=(.52,-.10,0); L(mp.outputs[0],g.inputs[0]); L(g.outputs[0],r.inputs[0]); L(r.outputs[0],e.inputs[0]); e.inputs[1].default_value=1.0; L(e.outputs[0],q.inputs[0]); me.materials.append(m)
    o.visible_camera=False; o.visible_diffuse=False; o.visible_shadow=False; return mp
CARD=card()
def solid(cu,face,side,name):
    o=bpy.data.objects.new(name,cu); sc.collection.objects.link(o); dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o)
    me.materials.clear(); me.materials.append(face); me.materials.append(side)
    for p in me.polygons: p.material_index=0 if abs(p.normal.z)>.95 else 1; p.use_smooth=False
    xs=[v.co.x for v in me.vertices]; ys=[v.co.y for v in me.vertices]; c=Vector(((min(xs)+max(xs))/2,(min(ys)+max(ys))/2,0)); me.transform(Matrix.Translation(-c)); m=bpy.data.objects.new(name,me); sc.collection.objects.link(m); m.rotation_mode='XYZ'; return m,c
from mathutils import Matrix
def curve(ds,s,ox,oy,ext,bev):
    cu=bpy.data.curves.new('c','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=ext; cu.bevel_depth=bev; cu.bevel_resolution=2
    for d in ds:
        for sp in parse_path(d).continuous_subpaths():
            pts=[]
            for g in sp:
                n=1 if type(g).__name__=='Line' else 10
                pts+=[g.point(k/n) for k in range(n)]
            q=Polygon([(p.real,p.imag) for p in pts]).buffer(0)
            for P in ([q] if q.geom_type=='Polygon' else list(q.geoms)):
                for r in [P.exterior,*P.interiors]:
                    c=list(r.simplify(.12).coords)[:-1]
                    if len(c)<3: continue
                    s_=cu.splines.new('POLY'); s_.points.add(len(c)-1); s_.use_cyclic_u=True
                    for i,(x,y) in enumerate(c): s_.points[i].co=((x-ox)*s,-(y-oy)*s,0,1)
    return cu
def text(t,font,width,ext,bev):
    cu=bpy.data.curves.new('t','FONT'); cu.font=bpy.data.fonts.load(font,check_existing=True); cu.body=t; cu.size=1; cu.space_character=.98
    o=bpy.data.objects.new('t',cu); sc.collection.objects.link(o); bpy.context.view_layer.update(); w=o.dimensions.x; bpy.data.objects.remove(o); cu.size=width/w; cu.extrude=ext; cu.bevel_depth=bev; cu.bevel_resolution=2; cu.align_x='CENTER'; return cu
root=bpy.data.objects.new('root',None); sc.collection.objects.link(root)
s_=open(B+'../hf/film/assets/data.js').read(); LG=json.JSONDecoder().raw_decode(s_[s_.index('window.LOGO=')+12:])[0]
eo=lambda x:1-(1-min(max(x,0),1))**4
def back(x): x=min(max(x,0),1); c=1.35; return 1+(c+1)*(x-1)**3+c*(x-1)**2
FR=30.; items=[]   # (obj, home(x,z), anim(t)->(dx,dy,dz,rx,ry,rz,scale))
def place(o,x,z,fn): o.parent=root; items.append((o,x,z,fn))
def drift(t): return 0,0
if which=='salam':
    S=9.7/1007; y=4.75
    for i,w in enumerate(LG['W']):
        o,c=solid(curve([w['d']],S,520,500,.55,.06),IV,GOLD,'L%d'%i); t0=i*.05
        place(o,c.x,y+c.y,lambda t,t0=t0,x=c.x,i=i:((1-eo((t-t0)/.62))*x*1.1,-(1-eo((t-t0)/.62))*23.5,(1-eo((t-t0)/.62))*(1.6-.8*(i%2)),(1-back((t-t0)/.70))*-.5,0,(1-back((t-t0)/.70))*(1.5 if i%2 else -1.5),1))
    yaw=lambda t:-.42+.34*eo(t/1.2)+.05*t; pitch=lambda t:-.24+.05*t
elif which=='faith':
    F=B+'../fonts/'; f=F+('Montserrat-Black.ttf' if os.path.exists(F+'Montserrat-Black.ttf') else 'Montserrat-ExtraBold.ttf')
    for i,(w,wd,z,m) in enumerate((('FLY',6.4,3.75,IV),('WITH',7.3,1.05,IV),('FAITH',9.2,-2.0,GOLD))):
        o,c=solid(text(w,f,wd,.42,.06),m,GOLD,w); t0=i*60/129.95-.05
        place(o,0,z+0*c.y,lambda t,t0=t0,i=i:((1-eo((t-t0)/.34))*(-3 if i%2 else 3),-(1-eo((t-t0)/.30))*25,0,(1-back((t-t0)/.55))*-1.0,0,(1-back((t-t0)/.6))*(.9 if i%2 else -.9),.001 if t<t0+.012 else 1))
    yaw=lambda t:-.26+.17*t; pitch=lambda t:-.10+.04*t
else:
    S=8.6/1007; oy=300; Z=1.0; H=.42      # hit at t=H
    b=[parse_path(d).bbox() for d in LG['gold']+LG['A']]; EX=(min(x[0] for x in b)+max(x[1] for x in b))/2; EY=(min(x[2] for x in b)+max(x[3] for x in b))/2; print('emblem',min(x[0] for x in b),max(x[1] for x in b),min(x[2] for x in b),max(x[3] for x in b))
    R=((-9,-6,7),(10,-8,3),(-6,-14,-8),(7,-12,9),(-11,-5,-2),(9,-10,-9))
    P=[(d,GOLD,NAVY) for d in LG['gold']]+[(d,IV,GOLD) for d in LG['A']]
    for i,(d,m,sd) in enumerate(P):
        o,c=solid(curve([d],S*1.02,EX,EY,.30,.045),m,GOLD if m is IV else GOLD,'E%d'%i); r=R[i%6]
        place(o,c.x,1.95+c.y,lambda t,r=r,i=i:(*[(1-min(max((t-.02*i)/(H-.02*i),0),1)**2.2)*v for v in r],*[(1-min(max((t-.02*i)/(H-.02*i),0),1)**1.6)*v for v in (1.8,-2.2*(1 if i%2 else -1),2.6)],1))
    for i,w in enumerate(LG['W']):
        o,c=solid(curve([w['d']],S,520,500,.20,.03),IV,GOLD,'L%d'%i); t0=H+.10+i*.07
        place(o,c.x,-2.75+c.y,lambda t,t0=t0:(0,-(1-eo((t-t0)/.5))*3.2,-(1-eo((t-t0)/.5))*1.4,(1-back((t-t0)/.6))*1.7,0,0,0.001 if t<t0 else 1))
    for k,(d,z0,dl) in enumerate(((LG['bars'],0,.5),(LG['air'],0,.55))):
        o,c=solid(curve([d],S,520,500,.05,.008),GOLD if k==0 else IV,GOLD,'S%d'%k); place(o,c.x,-2.75+c.y,lambda t,dl=dl:(0,0,0,0,0,0,(0.001 if t<H+dl else 1)*max(eo((t-H-dl)/.4),.001)))
    yaw=lambda t:(-.32*(1-eo((t-H)/2.0)) if t>H else -.32)+.02*(t-H); pitch=lambda t:.0
    sw=light('AREA',(0,-5,2),900,(1,.93,.8),1.4,(0,0,0))
def pose(f):
    t=f/FR
    for o,x,z,fn in items:
        dx,dy,dz,rx,ry,rz,s=fn(t); o.location=(x+dx,dy,z+dz); o.rotation_euler=(math.pi/2+rx,ry,rz); o.scale=(s,)*3
        for p in ('location','rotation_euler','scale'): o.keyframe_insert(p,frame=f)
    root.rotation_euler=(pitch(t),0,yaw(t)); root.keyframe_insert('rotation_euler',frame=f)
    CARD.inputs['Location'].default_value=(.70-.22*t if which!='logo' else .80-.10*t,-.10,0); CARD.inputs['Location'].keyframe_insert('default_value',frame=f)
    if which=='logo': sw.location=(-9+18*min(max((t-.95)/1.0,0),1),-4.5,2.5); sw.keyframe_insert('location',frame=f)
for f in range(a0-1,a1+2): pose(f)
import time
for f in range(a0,a1+1,st):
    p=B+f"tx3/{'d_' if D=='d' else ''}{which}_{f:03d}.png"
    if D=='f' and os.path.exists(p) and os.path.getsize(p)>0: continue
    a=time.time(); lo=[1,1]; hi=[0,0]
    from bpy_extras.object_utils import world_to_camera_view as W2C
    for g in (f-1,f+1,f):
        sc.frame_set(g); bpy.context.view_layer.update()
        for o,*_ in items:
            if o.scale[0]<.01: continue
            q=[W2C(sc,cam,o.matrix_world@Vector(c)) for c in o.bound_box]
            if any(v.z<1 for v in q): lo=[0,0]; hi=[1,1]; break
            for k in (0,1): lo[k]=min(lo[k],*[v[k] for v in q]); hi[k]=max(hi[k],*[v[k] for v in q])
    r=sc.render; r.use_border=True; r.use_crop_to_border=False; r.border_min_x,r.border_min_y=[min(max(v-.012,0),.98) for v in lo]; r.border_max_x,r.border_max_y=[max(min(v+.012,1),.02) for v in hi]
    if r.border_max_x<=r.border_min_x or r.border_max_y<=r.border_min_y: r.border_min_x=r.border_min_y=0; r.border_max_x=r.border_max_y=.03
    sc.render.filepath=p; bpy.ops.render.render(write_still=True); print(which,f,round(time.time()-a,1),flush=True)
