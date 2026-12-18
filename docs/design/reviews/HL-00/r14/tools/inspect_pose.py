import sys,os,numpy as np
from pathlib import Path
from mathutils.bvhtree import BVHTree
for k in sys.argv[sys.argv.index('--')+1:]:
 folder=Path(os.environ['HLW'])/k;z=np.load(folder/'228000.npz');v,t=z['v'],z['t']
 for f in [1,90,116,420,492,544]:
  p=np.load(folder/'motion'/f'{f}.npy')
  b=BVHTree.FromPolygons(p.tolist(),t.tolist(),all_triangles=True)
  i=[(i,l) for i,l in b.overlap(b) if i<l and set(t[i]).isdisjoint(t[l])]
  if i:
   q=v[t[np.ravel(i)]].reshape(-1,3)
   print(k,f,len(i),q.min(0).round(),q.max(0).round(),q[:6].round(2).tolist(),flush=True)
