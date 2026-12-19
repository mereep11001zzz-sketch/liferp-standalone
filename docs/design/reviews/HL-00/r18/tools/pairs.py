from mathutils.bvhtree import BVHTree
from pathlib import Path
import os,numpy as np
for k in ['Mzs','Fzr']:
 d=Path(os.environ['HLW'])/k
 g=np.load(d/'trial111.npz');v=g['v'];t=g['t'];tree=BVHTree.FromPolygons(v.tolist(),t.tolist(),all_triangles=True)
 bad=[(i,j) for i,j in tree.overlap(tree) if i<j and set(t[i]).isdisjoint(t[j])]
 r=np.load(d/'skin.npz')['v']
 if bad:
  idx=t[np.array(bad[0])]
  print(k,'rest',r[idx].round(2),'bent',v[idx].round(2))
