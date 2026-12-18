import bpy,numpy as np,os,sys,csv
from mathutils.bvhtree import BVHTree
from pathlib import Path
w=Path(os.environ['HLW']);out=Path(os.environ['HL13'])
name=sys.argv[-1]
rows=[]
def tree(v,t):return BVHTree.FromPolygons(v.tolist(),t.tolist(),all_triangles=True)
for sex in 'MF':
 for kind in ('pinch','rod','thick','fist'):
  q=w/sex
  if not (q/(kind+'4.npz')).is_file():continue
  u=None
  for j in range(5):
   m=dict(np.load(q/(kind+str(j)+'.npz')));p=m['v'];t=m['t']
   for part in ([1] if u is None else [.25,.5,.75,1]):
    v=p if u is None else u*(1-part)+p*part
    b=tree(v,t)
    hit=[(i,k) for i,k in b.overlap(b) if i<k and set(t[i]).isdisjoint(t[k])]
    ext=[]
    if 'v1' in m:ext=b.overlap(tree(m['v1'],m['t1']))
    at=v[t[(hit+ext)[0][0]]].mean(0).round(2).tolist() if hit or ext else []
    rows.append((sex,kind,(j-1+part)/4,len(hit),len(ext),at))
    if hit or ext:print(rows[-1],flush=True)
   u=p
with (out/'hand'/(name+'-hits.csv')).open('w',newline='') as f:
 a=csv.writer(f);a.writerow(['sex','kind','amount','self','prop','example_mm']);a.writerows(rows)
print(len(rows),'failed',sum(bool(r[3]+r[4]) for r in rows))
