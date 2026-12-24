import json,struct,numpy as np
f='cdeb75'; b=open(f'obj/g/{f}.glb','rb').read(); n=struct.unpack('<I',b[12:16])[0]; J=json.loads(b[20:20+n]); B=b[20+n+8:]
def acc(i):
    a=J['accessors'][i]; v=J['bufferViews'][a['bufferView']]; ct={5126:'f4',5125:'u4',5123:'u2'}[a['componentType']]; k={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]
    o=v.get('byteOffset',0)+a.get('byteOffset',0); st=v.get('byteStride') or k*int(ct[1]); return np.array(np.ndarray((a['count'],k),'<'+ct,B,o,(st,int(ct[1]))))
def mat(nd):
    if 'matrix' in nd: return np.array(nd['matrix'],float).reshape(4,4).T
    M=np.eye(4)
    if 'scale' in nd: M=np.diag(nd['scale']+[1])@M
    if 'rotation' in nd:
        x,y,z,w=nd['rotation']; R=np.eye(4); R[:3,:3]=[[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]]; M=R@M
    if 'translation' in nd: T=np.eye(4); T[:3,3]=nd['translation']; M=T@M
    return M
out=[]
def walk(i,M):
    nd=J['nodes'][i]; M=M@mat(nd)
    if 'mesh' in nd:
        for p in J['meshes'][nd['mesh']]['primitives']:
            A=p['attributes']; P=acc(A['POSITION']); N=acc(A['NORMAL']) if 'NORMAL' in A else np.zeros_like(P); U=acc(A['TEXCOORD_0']) if 'TEXCOORD_0' in A else np.zeros((len(P),2)); I=acc(p['indices']).ravel()
            P=(np.c_[P,np.ones(len(P))]@M.T)[:,:3]; N=N@np.linalg.inv(M[:3,:3]); N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
            if np.linalg.det(M[:3,:3])<0: I=I.reshape(-1,3)[:,::-1].ravel()
            mt=J['materials'][p['material']]; pb=mt.get('pbrMetallicRoughness',{}); t=pb.get('baseColorTexture',{}).get('index'); out.append(dict(name=J['meshes'][nd['mesh']]['name'].replace('-FACES',''),P=P,N=N,U=U,I=I,img=J['textures'][t]['source'] if t is not None else -1,col=pb.get('baseColorFactor',[1,1,1,1])[:3]))
    for c in nd.get('children',[]): walk(c,M)
for r in J['scenes'][0]['nodes']: walk(r,np.eye(4))
al=np.vstack([o['P'] for o in out]); print(al.min(0),al.max(0))
fu=[o for o in out if o['name']=='Cylinder01'][0]['P']; print('fus',fu.min(0),fu.max(0))
import pickle; pickle.dump(out,open('tx/a350.pkl','wb'))
for o in out: print(o['name'],o['img'],len(o['I'])//3,(o['P'].min(0)/1000).round(1),(o['P'].max(0)/1000).round(1))
