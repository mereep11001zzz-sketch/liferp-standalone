import os,bpy,sys,numpy as np,json
from pathlib import Path
from mathutils.bvhtree import BVHTree
from fractions import Fraction as Fr
w=Path(os.environ['HLW']);out=Path(os.environ['HL13'])
# Exact separation test for the two triangles represented by the actual float32 positions.
def rational(v):
 return np.array([Fr(float(a)) for a in v],dtype=object)
def cross(a,b):
 return a[[1,2,0]]*b[[2,0,1]]-a[[2,0,1]]*b[[1,2,0]]
def sat(A,B):
 a=A-np.roll(A,1,axis=0);b=B-np.roll(B,1,axis=0)
 N=cross(a[0],a[1]);M=cross(b[0],b[1])
 for axis in [N,M]+[cross(u,v) for u in a for v in b]+[cross(N,u) for u in a]+[cross(M,v) for v in b]:
  lo=A@axis;hi=B@axis
  gap=max(min(hi)-max(lo),min(lo)-max(hi))
  if gap>0:return dict(separated=True,axis=list(map(str,axis)),strictGap=str(gap),mm=float(gap)/float(axis@axis)**.5)
 return dict(separated=False)
d=w/'MB'
t=np.load(d/'228000.npz')['t'];v=(np.load(d/'motion/534.npy')+np.load(d/'motion/536.npy'))*.5
tree=BVHTree.FromPolygons(v.tolist(),t.tolist(),all_triangles=True)
pairs=[(i,j) for i,j in tree.overlap(tree) if i<j and set(t[i]).isdisjoint(t[j])]
result=[]
for i,j in pairs:
 q=np.stack([rational(p) for p in v[t[i]]]);p=np.stack([rational(p) for p in v[t[j]]])
 result.append(dict(first=t[i].tolist(),second=t[j].tolist(),**sat(q,p)))
print(result)
(out/'data'/'MB-535.json').write_text(json.dumps(result,indent=1))
