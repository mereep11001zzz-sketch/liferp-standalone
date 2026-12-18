"""Archive measurements of trial meshes. These are not the full-body motion meshes."""
import bpy,sys,numpy as np,os,csv
from pathlib import Path
from mathutils.bvhtree import BVHTree
w=Path(os.environ['HLW']);d=Path(os.environ['HL13'])/'face'
def tree(x,t):return BVHTree.FromPolygons(x.tolist(),t.tolist(),all_triangles=True)
records=[]
for k in sys.argv[sys.argv.index('--')+1:]:
 for i in range(10):
  f=w/k/f'{i}.npz'
  if not f.exists():continue
  z=np.load(f);v=z['v'];t=z['t'];a=tree(v,t);lst=t.tolist()
  hits=[(j,l) for j,l in a.overlap(a) if j<l and set(lst[j]).isdisjoint(lst[l])]
  other=len(a.overlap(tree(z['v4'],z['t4']))) if 'v4' in z else ''
  records.append(dict(id=k,trial=i,vertices=len(v),selfPairs=len(hits),mouthPairs=other,location=v[t[hits[0][0]][0]].round(1).tolist() if hits else []))
 print(k,flush=True)
with (d/(os.environ.get('FACETABLE','trials')+'.csv')).open('w',newline='') as f:
 wr=csv.DictWriter(f,fieldnames=list(records[0]));wr.writeheader();wr.writerows(records)
