from pathlib import Path
import sys,os
sys.path.insert(0,str(Path(__file__).parent))
from collide import *
for k in sys.argv[sys.argv.index('--')+1:]:
 d=np.load(w/(k+'.npz'));v,t=d['v'],d['t'];r=np.load(w/k.split('/')[0]/'228000.npz')['v']
 b=BVHTree.FromPolygons(v.tolist(),t.tolist(),all_triangles=True)
 pairs=[(i,j) for i,j in b.overlap(b) if i<j and set(t[i]).isdisjoint(t[j]) and v[t[i,0],0]>0]
 print(k,len(pairs))
 if not pairs:continue
 for i,j in pairs[::max(1,len(pairs)//6)]:
  print(*[np.round(pt).astype(int).tolist() for pt in [v[t[i,0]],r[t[i,0]],r[t[j,0]]]])
