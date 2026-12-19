from anatomy import *
import fast_simplification as fs
import shutil
def simplify(k,kind):
 r=load(k);g=np.load(r.root/'skin.npz');v,t=g['v'],g['t']
 near=kind=='Near';w=np.load(r.root/'bind.npz')
 low,faces,log=fs.simplify(v,t,target_count=37200 if near else 6650,return_collapses=True)
 parent=np.arange(len(v))
 for i,j in log[::-1]:parent[j]=parent[i]
 root=np.unique(parent);assert len(root)==len(low)
 x,y,z=v.T;d=r.j['wrist.L'][2]-z
 keep=((abs(x)>r.sp+87)&(d>0))|(z<9)|((abs(x)<64)&(y<-51)&(z>r.I-93)&(z<r.I+26))|((abs(x)<18)&(r.H-z>48)&(r.H-z<205))
 zones=base/'data'/(k+kind+'-protect.json')
 if zones.exists() and json.loads(zones.read_text()):
  from scipy.spatial import cKDTree
  keep|=cKDTree(json.loads(zones.read_text())).query(v)[0]<(31 if near else 45)
 if near:keep|=(z>r.I-92)|(abs(z-r.j['knee.L'][2])<44)
 # Reuse the r17 cluster reopening test with the new rig's landmarks.
 pin=np.zeros(len(v),bool);pin[parent[keep]]=True
 # If reopening creates a non-manifold edge, retain both adjacent collapse stars too.
 for step in range(16):
  m=parent.copy();m[pin[parent]]=np.flatnonzero(pin[parent]);f=m[t]
  f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])]
  edges,hits=np.unique(np.sort(np.c_[f.ravel(),np.roll(f,1,1).ravel()],1),axis=0,return_counts=True)
  if hits.max()==2 and (hits==1).sum()==240:break
  flagged=np.unique(edges[hits>2]);trouble=t[np.isin(m[t],flagged).any(1)]
  pin[parent[trouble]]=True
 else:raise ValueError(kind)
 pos=v.copy();pos[root]=low;flag=pin[parent];pos[flag]=v[flag];parent[flag]=np.where(flag)[0]
 remap,rev=np.unique(parent,return_inverse=True)
 f=rev[t];f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])]
 f=f[np.unique(np.sort(f,axis=1),axis=0,return_index=True)[1]]
 j=0;ids=[];aux=[];total=0
 for n,(l,_,_,M,part) in r.m.items():
  if l!=5:continue
  a,b=part.shape[:2];numbers=(16,26) if near and n.startswith('Globe') else (12,20) if n.startswith('Globe') else ((8,10) if near else (6,7))
  aa,bb=numbers;ix=np.arange(a*b).reshape(a,b)[np.rint(np.linspace(0,a-1,aa)).astype(int)][:,np.rint(np.linspace(0,b,bb,endpoint=False)).astype(int)].ravel()
  ids.extend(ix+j);aux.append(tri(aa,bb)+total);total+=len(ix);j+=a*b
 target=work/(k+kind);target.mkdir(exist_ok=True)
 np.savez(target/'skin.npz',v=pos[remap],t=f.astype('i'),v1=g['v1'][ids],t1=np.vstack(aux),bones=g['bones'][ids])
 np.savez(target/'bind.npz',**{n:w[n][remap] for n in w.files})
 shutil.copyfile(r.root/'bones.json',target/'bones.json')
 np.savez(target/'map.npz',idx=remap,rev=rev)
 print(target.name,len(f),len(np.vstack(aux)))
if __name__=='__main__':
 for k in sys.argv[1:]:
  for kind in ['Near','Far']:simplify(k,kind)
