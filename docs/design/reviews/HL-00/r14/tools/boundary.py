"""Compare bidirectional surface distances to distinguish tessellation changes from genuine migration."""
import os,sys,bpy,json,numpy as np
from pathlib import Path
from mathutils.bvhtree import BVHTree
w=Path(os.environ['HLW']);out=Path(os.environ['HL13'])
def inspect(a,b,J):
 v=a['v'];u=b['v']
 x,y,z=v.T
 limit=(x<-42)|(z<J-322)|(z>J+98)
 # Measure distances to actual triangles, including all vertices in the remote region.
 tree=BVHTree.FromPolygons(u.tolist(),b['t'].tolist(),all_triangles=True)
 d=np.array([tree.find_nearest(vv)[3] for vv in v[limit].tolist()])
 return dict(maximum=float(d.max()),at=v[limit][d.argmax()].tolist(),over=int((d>.05).sum()),samples=len(d))
for k in ['Mbase','Fbase']:
 d=w/k;J=json.loads((d/'body.json').read_text())['j']['ac.L'][2]
 a=dict(np.load(d/'outer.npz'));r={}
 for test in ['edit','belly']:
  b=dict(np.load(d/(test+'.npz')))
  r[test]=[inspect(a,b,J),inspect(b,a,J)]
  print(k,test,r[test],flush=True)
 (out/'data'/(k+'-boundary.json')).write_text(json.dumps(r,indent=1))
