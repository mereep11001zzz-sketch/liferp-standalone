"""Narrow phase on marked triangle subsets and their linear midframes, hip opening."""
import numpy as np,json,csv,os,sys
from mathutils.bvhtree import BVHTree
from pathlib import Path

w=Path(os.environ['HLW']);out=Path(__file__).resolve().parent.parent
rows=[]
for k in ['Ma','Mz','Mzdeep','Fa','Fz','Fzdeep']:
 if '--new-only' in sys.argv and k.endswith('a'):continue
 d=w/k;z=json.loads((d/'parts.json').read_text())['joints']['pelvis'][2]
 g=np.load(d/'rest.npz');v,t=g['v'],g['t'];x,y,h=v.T
 use=(abs(x)<214)&(h>z-355)&(h<z+104)
 t=t[use[t].all(1)];t=use.cumsum()[t]-1
 for i in range(32):
  q=np.load(d/'hip'/('%03d.npz'%i))['v'][use]
  for a,b in [(i,q)]+([(i-.5,.5*(q+prev))]if i else []):
   tree=BVHTree.FromPolygons(b,t,all_triangles=True);pairs=[(i,j) for i,j in tree.overlap(tree) if i<j and set(t[i]).isdisjoint(t[j])]
   rows.append([k,a,len(pairs),[v[use][t[i,0]].round(1).tolist() for i,j in pairs[:2]]])
  prev=q
 print(k,max(x[2] for x in rows if x[0]==k),flush=True)
with (out/'data/hipBVH.csv').open('w',newline='') as fp:
 a=csv.writer(fp);a.writerow(['case','frame','intersections','whereRest']);a.writerows(rows)
