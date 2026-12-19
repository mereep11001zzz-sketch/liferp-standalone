from mathutils.bvhtree import BVHTree
import os,sys,numpy as np,json
from pathlib import Path
for k in sys.argv[sys.argv.index('--')+1:]:
 d=Path(os.environ['HLW'])/k
 info=json.loads((d/'boundaries.json').read_text());print(k,[(n,p['offset'])for n,p in info.items()])
 f=np.load(d/'rest.npz');t=f['t'];x=f['v'];b=BVHTree.FromPolygons(x,t,all_triangles=True)
 hits=[(i,j) for i,j in b.overlap(b) if i<j and set(t[i]).isdisjoint(t[j])]
 print(len(hits))
 for i,j in hits[:2]:print(t[i],x[t[i]].round(2),t[j],x[t[j]].round(2))
