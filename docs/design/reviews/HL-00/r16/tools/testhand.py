from mathutils.bvhtree import BVHTree as B
import numpy as np,os,sys,csv
from pathlib import Path
root=Path(os.environ['HLW']);rows=[]
for s in ['Mz','Fz']:
 z=np.load(root/(s+'hands.npz'));t=z['t']
 for k in z.files:
  if k=='t':continue
  v=z[k];b=B.FromPolygons(v,t,all_triangles=True)
  hits=[(i,j) for i,j in b.overlap(b) if i<j and set(t[i]).isdisjoint(t[j])]
  rows.append([s,*k.split('_'),len(hits)])
with (Path(__file__).resolve().parent.parent/'data'/(sys.argv[-1]+'.csv')).open('w',newline='') as fp:
 a=csv.writer(fp);a.writerow(['key','action','scale','markerGap','self']);a.writerows(rows)
