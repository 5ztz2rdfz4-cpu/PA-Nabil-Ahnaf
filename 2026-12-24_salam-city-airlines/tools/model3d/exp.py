# model -> one npz per part: triangle soup in metres. Axes for Blender: x = nose direction, y = left (port), z = up
import pickle,numpy as np
o=pickle.load(open('tx/a350.pkl','rb')); D={}
for i,p in enumerate(o):
    P=p['P']/1000; N=p['N']; I=np.asarray(p['I']).reshape(-1,3)
    D[f'{i:02d}']=dict(name=p['name'],img=p['img'],col=p['col'],P=np.c_[P[:,2],P[:,0],P[:,1]],N=np.c_[N[:,2],N[:,0],N[:,1]],U=p['U'],I=I)
    print(i,p['name'],p['img'],p['col'],len(P),len(I),P.min(0).round(2),P.max(0).round(2))
pickle.dump(D,open('tx/a350_b.pkl','wb'))
