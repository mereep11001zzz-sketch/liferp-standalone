from pathlib import Path
from mathutils.bvhtree import BVHTree
import os,json,numpy as np
work=Path(os.environ['HLW']);p=Path(os.environ['HL13'])/'data'
for k in ['Mz','Fz']:
 for tier in ['Near','Far']:
  n=k+tier;d=work/n;idx=np.load(d/'map.npz')['idx']
  h=set();v0=np.load(d/'skin.npz')['v']
  for path in (d/'poses').glob('*.npz'):
   s=np.load(path);v=s['v'];t=s['t']
   tree=BVHTree.FromPolygons(v.tolist(),t.tolist(),all_triangles=True)
   for i,j in tree.overlap(tree):
    if i<j and set(t[i]).isdisjoint(t[j]):h.update(t[[i,j]].ravel())
  points=v0[sorted(h)].round(2)
  print(k,tier,len(points),points[::max(len(points)//5,1)],flush=True)
  target=p/(n+'-protect.json')
  existing=json.loads(target.read_text()) if target.exists() else []
  target.write_text(json.dumps(existing+points.tolist()))
