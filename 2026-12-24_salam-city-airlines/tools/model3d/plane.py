import sys; sys.path.insert(0,'/tmp/claude-0/s/000635512905/scratchpad/br/n/bpy'); sys.path.insert(0,'/tmp/claude-0/s/000635512905/scratchpad/br')
import bpy,pickle,numpy as np,math,cv2,os
from mathutils import Vector,Matrix,Euler
import geom
B='/tmp/claude-0/s/000635512905/scratchpad/br/'
WL={'base':(.016,.028,.125),'city':(.004,.075,.045),'merah':(.62,.36,.10),'hitam':(.62,.36,.10),'river':(.01,.18,.07),'hajj':(.62,.36,.10),'visit':(.45,.012,.02),'palestine':(.01,.18,.07),'auto':(.62,.36,.10)}
def img(p,cs='sRGB'):
    i=bpy.data.images.load(B+p,check_existing=True); i.colorspace_settings.name=cs; return i
def newmat(n):
    m=bpy.data.materials.new(n); m.use_nodes=True; return m,m.node_tree,m.node_tree.nodes['Principled BSDF']
def simple(n,col,rough=.4,metal=0,coat=0,em=None,es=0):
    if n in bpy.data.materials: return bpy.data.materials[n]
    m,t,b=newmat(n); b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.04
    if em: b.inputs['Emission Color'].default_value=(*em,1); b.inputs['Emission Strength'].default_value=es
    return m
def math_(t,op,a,b=None,c=None):
    n=t.nodes.new('ShaderNodeMath'); n.operation=op
    for i,v in enumerate((a,b,c)):
        if v is None: continue
        if hasattr(v,'links') or hasattr(v,'is_output'): t.links.new(v,n.inputs[i])
        else: n.inputs[i].default_value=v
    return n.outputs[0]
class Plane:
    """one A350. livery(k) sets the paint; sweep(k2) + self.sw drives a nose-to-tail repaint"""
    def __init__(s,name,k='base',k2=None,gear=True,fan_rpm=0,cabin=0):
        s.name=name; s.root=bpy.data.objects.new(name,None); bpy.context.scene.collection.objects.link(s.root); s.k=k; s.k2=k2 or k; s.sweepers=[]; s.cabin=cabin; s.gear=[]; s.fans=[]; s.lights={}
        D=meshes(); 
        for nm,(me,kind) in D.items():
            if kind=='gear' and not gear: continue
            o=bpy.data.objects.new(name+nm,me); bpy.context.scene.collection.objects.link(o); o.parent=s.root
            m=s.mat(kind); o.material_slots[0].link='OBJECT'; o.material_slots[0].material=m[0]
            for i,x in enumerate(m[1:]): o.material_slots[i+1].link='OBJECT'; o.material_slots[i+1].material=x
            if kind=='gear': s.gear.append(o)
        for sy in (1,-1):
            for nm in ('fan','spin'):
                o=bpy.data.objects.new(name+nm+str(sy),bpy.data.meshes[nm]); bpy.context.scene.collection.objects.link(o); o.parent=s.root; o.location=(geom.FX,sy*10.387,2.853); s.fans.append(o)
    def paint(s,part,fa,fb,uv='UVMap'):
        nm=f'{s.name}|{part}'
        m,t,b=newmat(nm); b.inputs['Roughness'].default_value=.27; b.inputs['Coat Weight'].default_value=1; b.inputs['Coat Roughness'].default_value=.025; b.inputs['Coat IOR'].default_value=1.45
        def tex(f): 
            n=t.nodes.new('ShaderNodeTexImage'); n.image=img(f); n.extension='EXTEND'; n.interpolation='Cubic' if 'skin' in f else 'Linear'; return n.outputs[0]
        a=tex(fa); col=a
        if s.k2!=s.k:
            c2=tex(fb); tc=t.nodes.new('ShaderNodeTexCoord'); sx=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(tc.outputs['Object'],sx.inputs[0])
            v=t.nodes.new('ShaderNodeValue'); v.outputs[0].default_value=40; s.sweepers.append(v.outputs[0]); s._x=sx.outputs[0]
            f=math_(t,'MULTIPLY_ADD',math_(t,'SUBTRACT',sx.outputs[0],v.outputs[0]),2.,.5); f=math_(t,'MINIMUM',math_(t,'MAXIMUM',f,0.),1.)
            mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; t.links.new(f,mx.inputs[0]); t.links.new(a,mx.inputs[6]); t.links.new(c2,mx.inputs[7]); col=mx.outputs[2]
            g=math_(t,'DIVIDE',math_(t,'SUBTRACT',sx.outputs[0],v.outputs[0]),1.1); g=math_(t,'EXPONENT',math_(t,'MULTIPLY',math_(t,'MULTIPLY',g,g),-1.)); b.inputs['Emission Color'].default_value=(1,.62,.22,1); t.links.new(math_(t,'MULTIPLY',g,3.2),b.inputs['Emission Strength'])
        elif part=='skin' and s.cabin:
            e=tex('skin/cabin.png'); b.inputs['Emission Color'].default_value=(1,.68,.34,1); bw=t.nodes.new('ShaderNodeRGBToBW'); t.links.new(e,bw.inputs[0]); t.links.new(math_(t,'MULTIPLY',bw.outputs[0],s.cabin),b.inputs['Emission Strength'])
        t.links.new(col,b.inputs['Base Color']); return m
    def mat(s,kind):
        a,b=s.k,s.k2; body=lambda k:'liv/base_body.png' if k=='base' else f'liv/{k}_fix.png'
        if kind=='skin': return [s.paint('skin',f'skin/{a}.jpg',f'skin/{b}.jpg')]
        if kind=='fair': return [s.paint('fair',body(a),body(b))]
        if kind=='fin': return [s.paint('finL',f'liv/{a}_fin.png',f'liv/{b}_fin.png'),s.paint('finR',f"liv/{'baseR' if a=='base' else a}_fin.png",f"liv/{'baseR' if b=='base' else b}_fin.png")]
        if kind=='cowl': return [s.paint('cowl',f'liv/{a}_nac.png',f'liv/{b}_nac.png')]
        if kind=='wing': return [s.wing(a)]
        if kind=='stab': return [grey('stab','tx/stab.png')]
        return [bpy.data.materials[kind]] if kind in bpy.data.materials else [bpy.data.materials['gear']]
    def wing(s,k):
        nm='wing|'+k
        if nm in bpy.data.materials: return bpy.data.materials[nm]
        m,t,b=newmat(nm); b.inputs['Roughness'].default_value=.33; b.inputs['Coat Weight'].default_value=.6; b.inputs['Coat Roughness'].default_value=.08
        n=t.nodes.new('ShaderNodeTexImage'); n.image=img('tx/wing.png'); tc=t.nodes.new('ShaderNodeTexCoord'); sx=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(tc.outputs['Object'],sx.inputs[0])
        f=math_(t,'MULTIPLY_ADD',math_(t,'SUBTRACT',math_(t,'ABSOLUTE',sx.outputs[1]),30.75),8.,.5); f=math_(t,'MINIMUM',math_(t,'MAXIMUM',f,0.),1.); mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; t.links.new(f,mx.inputs[0]); t.links.new(n.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(*WL[k],1); t.links.new(mx.outputs[2],b.inputs[0]); return m
def grey(nm,f,rough=.36):
    if nm in bpy.data.materials: return bpy.data.materials[nm]
    m,t,b=newmat(nm); b.inputs['Roughness'].default_value=rough; b.inputs['Coat Weight'].default_value=.5; b.inputs['Coat Roughness'].default_value=.08; n=t.nodes.new('ShaderNodeTexImage'); n.image=img(f); t.links.new(n.outputs[0],b.inputs[0]); return m
_M={}
def mesh(nm,P,F,U=None,N=None,mats=1,mi=None,smooth=True):
    me=bpy.data.meshes.new(nm); me.from_pydata(np.asarray(P,float).tolist(),[],np.asarray(F).tolist())
    if U is not None:
        uv=me.uv_layers.new(name='UVMap'); L=np.zeros(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',L); uv.data.foreach_set('uv',np.asarray(U,np.float32)[L].reshape(-1))
    for i in range(mats): me.materials.append(None)
    if mi is not None: me.polygons.foreach_set('material_index',np.asarray(mi,np.int32))
    if smooth: me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool))
    if N is not None: me.normals_split_custom_set_from_vertices(np.asarray(N,float).tolist())
    me.update(); return me
def meshes():
    if _M: return _M
    D=pickle.load(open(B+'tx/a350_b.pkl','rb')); G=(.36,.37,.38)
    simple('gear',(.42,.43,.44),.45,.2); simple('tyre',(.012,.012,.013),.75); simple('chrome',(.82,.83,.85),.13,1); simple('duct',(.30,.31,.33),.45); simple('nozzle',(.30,.29,.28),.35,1); simple('hot',(.20,.17,.15),.4,1); simple('pylon',(.78,.79,.80),.3,0,.6); simple('flapf',(.50,.52,.54),.35,0,.4); simple('hub',(.7,.71,.73),.3,.6); simple('fanb',(.10,.105,.12),.26,.85,.3)
    if not os.path.exists(B+'tx/wing.png'):
        def clean(i,o,box):
            a=cv2.imread(B+f'tx/cdeb75_{i}.jpeg'); h=a.shape[0]
            for x0,y0,x1,y1 in box: a[int(y0*h):int(y1*h),int(x0*h):int(x1*h)]=a[2,2]
            a=cv2.resize(a,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC).astype(np.float32); bg=a[4,4]; k=np.clip((bg.mean()-a.mean(2))/110,0,1)[...,None]; k=np.where(k<.12,0,k); cv2.imwrite(B+o,np.clip(np.float32([196,190,186])*(1-.55*k),0,255))
        clean(4,'tx/wing.png',[(.585,.335,.70,.415),(.78,.02,1,.33)]); clean(2,'tx/stab.png',[])
    V,F,U=geom.fuselage(); _M['fus']=(mesh('fus',V,F,U),'skin')
    p=D['73']; U=np.c_[(geom.XN-p['P'][:,0])/(geom.XN-geom.XT),1-np.clip((8.61-p['P'][:,2])/5.99,0,1)]; _M['fair']=(mesh('fair',p['P'],p['I'],U,p['N']),'fair')
    p=D['75']; P=p['P']; le=lambda z:-20.32-1.0039*(z-9.2); te=lambda z:-27.44-.4786*(z-8.8); U=np.c_[(le(P[:,2])-P[:,0])/(le(P[:,2])-te(P[:,2])),1-(17.18-P[:,2])/(17.18-7.75)]; fy=P[p['I'],1].mean(1); _M['fin']=(mesh('fin',P,p['I'],U,p['N'],2,(fy<0).astype(int)),'fin')
    for cy,t in ((10.387,'L'),(-10.387,'R')):
        for q,(V,F,U) in geom.nacelle(cy).items(): _M[q+t]=(mesh(q+t,V,F,U),{'lip':'chrome'}.get(q,q))
    V,F=geom.fan(); me=mesh('fan',V,F); me.materials[0]=bpy.data.materials['fanb']
    V,F,U=geom.spinner(); me=mesh('spin',V,F,U)
    # spinner with the usual white swirl
    a=np.full((256,1024,3),18,np.uint8); 
    for i in range(1024):
        for w in range(26): j=(int(256*(i/1024*1.0))+w)%256; a[j,i]=235 if .25<i/1024<.92 else 18
    cv2.imwrite(B+'tx/spin.png',a)
    m,t,b=newmat('spinm'); b.inputs['Roughness'].default_value=.3; ge=t.nodes.new('ShaderNodeTexCoord'); sx=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(ge.outputs['Object'],sx.inputs[0]); ang=math_(t,'MULTIPLY_ADD',math_(t,'ARCTAN2',sx.outputs[1],sx.outputs[2]),1/(2*math.pi),.5); ph=math_(t,'FRACT',math_(t,'ADD',ang,math_(t,'MULTIPLY',sx.outputs[0],1.1))); w=math_(t,'MULTIPLY',math_(t,'LESS_THAN',ph,.13),math_(t,'MULTIPLY',math_(t,'GREATER_THAN',sx.outputs[0],.12),math_(t,'LESS_THAN',sx.outputs[0],.76))); mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; t.links.new(w,mx.inputs[0]); mx.inputs[6].default_value=(.014,.015,.018,1); mx.inputs[7].default_value=(.85,.85,.85,1); t.links.new(mx.outputs[2],b.inputs[0]); me.materials[0]=m
    skip={'76','73','75','01','59','05','46','04','45','03','44'}
    kd={'72':'wing','52':'wing','74':'stab','53':'stab','00':'pylon','41':'pylon','50':'flapf','51':'flapf','06':'hot','47':'hot','07':'nozzle','48':'nozzle','54':'pylon','55':'pylon','56':'pylon','57':'pylon','58':'pylon','02':'pylon','43':'pylon'}
    for k,p in D.items():
        if k in skip: continue
        U=p['U'].copy(); U[:,1]=1-U[:,1]; kind=kd.get(k,'gear'); P=p['P']
        me=mesh('p'+k,P,p['I'],U,p['N']); _M['p'+k]=(me,kind if kind in('wing','stab') or kind in bpy.data.materials else 'gear')
        if kind=='gear' and p['name'].startswith('Torus'): _M['p'+k]=(me,'gear'); 
    # right wing texture shares one sheet
    return _M
def tyres(pl):
    for o in pl.gear:
        n=o.data.name; 
        if o.data.polygons and len(o.data.vertices)==364: o.material_slots[0].material=bpy.data.materials['tyre']
        elif len(o.data.vertices)==80: o.material_slots[0].material=bpy.data.materials['hub']
def world(exr,strength=1,rot=0):
    sc=bpy.context.scene; w=sc.world or bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; t=w.node_tree; t.nodes.clear(); o=t.nodes.new('ShaderNodeOutputWorld'); b=t.nodes.new('ShaderNodeBackground'); e=t.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(B+'hd/e/'+exr,check_existing=True); m=t.nodes.new('ShaderNodeMapping'); c=t.nodes.new('ShaderNodeTexCoord'); m.inputs['Rotation'].default_value=(0,0,rot)
    t.links.new(c.outputs['Generated'],m.inputs[0]); t.links.new(m.outputs[0],e.inputs[0]); t.links.new(e.outputs[0],b.inputs[0]); t.links.new(b.outputs[0],o.inputs[0]); b.inputs[1].default_value=strength; return m,b
def setup(w=1080,h=1920,spp=12,transp=True,pct=100):
    sc=bpy.context.scene; sc.render.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=spp; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_prefilter='FAST'; c.denoising_quality='BALANCED'; c.max_bounces=4; c.diffuse_bounces=2; c.glossy_bounces=3; c.transmission_bounces=0; c.use_adaptive_sampling=True; c.adaptive_threshold=.04; c.adaptive_min_samples=6; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4; c.sample_clamp_direct=12
    r=sc.render; r.resolution_x,r.resolution_y,r.resolution_percentage=w,h,pct; r.film_transparent=transp; r.use_persistent_data=True; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA' if transp else 'RGB'; r.image_settings.compression=15; r.fps=30; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; return sc
def camera(lens=50):
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('cam',c); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera=o; c.lens=lens; c.sensor_fit='VERTICAL'; c.sensor_height=36; c.clip_end=5000; c.clip_start=.05; return o
def look(o,loc,tgt,roll=0,lens=None):
    o.location=loc; d=Vector(tgt)-Vector(loc); q=d.to_track_quat('-Z','Y'); o.rotation_mode='QUATERNION'; o.rotation_quaternion=q@Euler((0,0,roll)).to_quaternion()
    if lens: o.data.lens=lens
