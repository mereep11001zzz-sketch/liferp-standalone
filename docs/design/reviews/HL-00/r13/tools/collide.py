import os,json,sys,bpy,numpy as np
from pathlib import Path
from mathutils.bvhtree import BVHTree
w=Path(os.environ['HLW'])
def test(v,t):
 b=BVHTree.FromPolygons(v.tolist(),t.tolist(),all_triangles=True)
 p=[(i,j) for i,j in b.overlap(b) if i<j and set(t[i]).isdisjoint(t[j])]
 return len(p),np.round(v[t[[i for i,j in p[:4]],0]]).tolist()
if __name__=='__main__':
 for k in sys.argv[sys.argv.index('--')+1:]:
  a=np.load(w/(k+'.npz'));print(k,*test(a['v'],a['t']),flush=True)
