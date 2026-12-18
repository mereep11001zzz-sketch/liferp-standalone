from pathlib import Path
import bpy,sys,os,numpy as np
from mathutils.bvhtree import BVHTree
w=Path(os.environ['HLW']);d=w/'MB'
rest=np.load(d/'228000.npz');v,t=rest['v'],rest['t']
for f in [1,214,535]:
 p=(np.load(d/'motion'/f'{f if f==1 else f//2*2}.npy')+np.load(d/'motion'/f'{f if f==1 else (f+1)//2*2}.npy'))*.5
 for mult in (1,.001,100):
  tree=BVHTree.FromPolygons((p*mult).tolist(),t.tolist(),all_triangles=True)
  pairs=[(i,j) for i,j in tree.overlap(tree) if i<j and set(t[i]).isdisjoint(t[j])]
  print(f,mult,len(pairs))
  if pairs and mult==1:
   for tri in pairs[:1]:
    for i in tri:print(v[t[i]].round(3),'->',p[t[i]].round(3))
