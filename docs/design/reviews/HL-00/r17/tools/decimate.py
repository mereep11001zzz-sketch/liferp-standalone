"""Reopen collapse groups containing contact surfaces before transferring the motion samples."""
from cover import *
def envelope(v,t,n,r):
 lo,tr,c=fs.simplify(v,t,target_count=n,return_collapses=True)
 x,y,z=v.T
 important=((z>r.eye-103)&(z<r.eye+31)&(abs(x)<58)&(y<-49))|((abs(x)>r.sp+82)&(z<r.j['wrist.L'][2]+4))|(z<11)|((abs(x)<38)&(z<r.h)&(z>r.h-248))
 from scipy.spatial import cKDTree
 # Reopen entire clusters around a violation on any sampled pose. This affects all frames.
 path=work/(r.sex+('near' if n==51000 else 'far')+'.json')
 if path.exists():
  ids=json.loads(path.read_text())
  important |= cKDTree(v[ids]).query(v)[0]<26
 important|=((abs(z-r.j['knee.L'][2])<123)&(y>6))|(z>r.eye-128)
 parent=np.arange(len(v))
 for keep,dead in c[::-1]:parent[dead]=parent[keep]
 ids,ix=np.unique(parent,return_inverse=True)
 assert len(ids)==len(lo)
 idx=parent.copy()
 protected=np.zeros(len(v),bool);protected[parent[important]]=1
 # Keep full clusters at the seam. Coordinates outside remain the quadric minimizers.
 seam=protected[parent];idx[seam]=np.flatnonzero(seam)
 remap,ix=np.unique(idx,return_inverse=True)
 mesh=v.copy();mesh[ids]=lo;mesh[seam]=v[seam]
 f=ix[t];f=f[(f[:,0]!=f[:,1])&(f[:,0]!=f[:,2])&(f[:,1]!=f[:,2])]
 _,uniq=np.unique(np.sort(f,1),axis=0,return_index=True)
 return mesh[remap],f[uniq].astype('i'),remap,important[remap]
def aperture(r,tag):
 ids=[];faces=[];orig=offset=0
 for name,p in r.parts.items():
  if not (name.startswith('Globe') or p['layer']==5):continue
  n,m=p['v'].shape[:2]
  a,b=([18,32] if tag=='near' else [12,24]) if name.startswith('Globe') else ([10,12] if tag=='near' else [7,8])
  idx=np.arange(n*m).reshape(n,m)[np.round(np.linspace(0,n-1,a)).astype(int)][:,np.round(np.linspace(0,m,b,endpoint=False)).astype(int)]
  ids.append(orig+idx.ravel());faces.append(closed(a,b)+offset)
  offset+=a*b;orig+=n*m
 return np.concatenate(ids),np.vstack(faces)
