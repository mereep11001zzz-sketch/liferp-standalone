from mathutils.bvhtree import BVHTree as T
import os,numpy as np,csv
from pathlib import Path
w=Path(os.environ['HLW']);t=np.load(w/'rims.npy');rows=[]
for k in ['Mz','Fz']:
 for trial,group in enumerate(np.load(w/(k+'-lids.npy'))):
  for u,sides in enumerate(group):
   for s,states in enumerate(sides):
    path=[0,1,3,4] if not u else [0,2,4,3,1,0];hits=[]
    for i,j in zip(path,path[1:]):
     for h in np.linspace(0,1,11):
      v=states[i]*(1-h)+states[j]*h;b=T.FromPolygons(v,t,all_triangles=True)
      bad=[(i,j) for i,j in b.overlap(b) if i<j and set(t[i]).isdisjoint(t[j])]
      if bad:hits.append([i,j,round(float(h),2),len(bad)])
    rows.append([k,trial,u,s,len(hits),hits[:3]])
    print(rows[-1],flush=True)
with (Path(os.environ['HL13'])/'data/lidSweep.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['key','variant','smile','side','failingSamples','examples']);w.writerows(rows)
