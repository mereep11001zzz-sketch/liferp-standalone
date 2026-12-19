"""Continuous-sample audit of final animated eye patches and underarm variants."""
from pathlib import Path
from mathutils.bvhtree import BVHTree as Tree
import os,json,numpy as np,csv
base=Path(os.environ['HLW']);out=Path(os.environ['HL13']);rows=[]
def inspect(v,t):
 b=Tree.FromPolygons(v,t,all_triangles=True)
 return sum(i<j and set(t[i]).isdisjoint(t[j]) for i,j in b.overlap(b)),b
for k in ['Mz','Fz']:
 d=base/k;info=json.loads((d/'parts.json').read_text());eyes=[info['joints']['eye'+n] for n in ['.L','.R']]
 g=np.load(d/'rest.npz');x,y,z=g['v'].T;T=g['t']
 use=(z>eyes[0][2]-28)&(z<eyes[0][2]+27)&(abs(x)<65)&(y<-42)
 T=T[use[T].all(1)];t=use.cumsum()[T]-1
 for f in range(100,123):
  v=np.load(d/'pose'/('%03d.npz'%f))['v'][use]
  for h in (range(1,11) if f>100 else [10]):
   a=v if h==10 else prev*(1-.1*h)+v*(.1*h)
   n,b=inspect(a,t);c=min(b.find_nearest(e)[3] for e in eyes)-12.05
   rows.append([k,'lids',f-1+h*.1,n,c])
  prev=v
 print(k,'lids',max(a[3] for a in rows),flush=True)
for k in ['Fzsmall','Fz','Fzlarge']:
 d=base/k;r=json.loads((d/'parts.json').read_text());J=r['joints']['shoulder.L'][2];g=np.load(d/'rest.npz');v=g['v'];t=g['t']
 flag=(v[:,2]>J-341)&(v[:,2]<J+88)
 t=t[flag[t].all(1)];t=flag.cumsum()[t]-1
 for f in [0,4,8,19]:
  p=np.load(d/'pose'/('%03d.npz'%f))['v'][flag]
  n,b=inspect(p,t);rows.append([k,'support',f,n,''])
 print(k,'axilla',max(a[3] for a in rows if a[0]==k),flush=True)
with (out/'data/subframes.csv').open('w',newline='') as fp:
 wr=csv.writer(fp);wr.writerow(['case','ROI','frame','self','eyeClearance']);wr.writerows(rows)
