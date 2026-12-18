"""All prior tested subframes for the topology change in the lateral cheek."""
import csv,os,json,sys,numpy as np,bpy
from pathlib import Path
from mathutils.bvhtree import BVHTree as BV
out=Path(os.environ['HL13']);w=Path(os.environ['HLW'])
for key in ['Mbase','MA']:
 p=w/key;z=np.load(p/'228000.npz');v=z['v'];t=z['t']
 H=json.loads((p/'body.json').read_text())['j']['eye.L'][2]
 mask=(v[:,2]>H-134)&(v[:,2]<H+44)&(abs(v[:,0])>32)&(v[:,1]<15)
 tri=t[mask[t].all(1)]
 ix=np.unique(tri);tri=np.searchsorted(ix,tri).tolist()
 keys=np.array(sorted(int(f.stem) for f in (p/'motion').glob('*.npy')))
 rows=list(csv.DictReader((out/'data'/(key+'-contact.csv')).open()))
 cache={}
 def sample(k):
  if k not in cache:cache[k]=np.load(p/'motion'/f'{k}.npy')[ix]
  return cache[k]
 def hits(pts):
  b=BV.FromPolygons(pts.tolist(),tri,all_triangles=True)
  return sum(i<j and set(tri[i]).isdisjoint(tri[j]) for i,j in b.overlap(b))
 for row in rows:
  f=float(row['frame']);a=keys[keys<=f][-1];b=keys[keys>=f][0]
  u=(f-a)/max(1,b-a)
  A=sample(a);B=sample(b)
  row['mm']=hits(A+(B-A)*u);row['m']=hits((A*.001)*(1-u)+B*.001*u)
 with (out/'data'/(key+'-cheek.csv')).open('w',newline='') as fp:
  wr=csv.DictWriter(fp,fieldnames=['frame','kind','mm','m'],extrasaction='ignore');wr.writeheader();wr.writerows(rows)
 print(key,len(rows),sum(q['mm']+q['m'] for q in rows),flush=True)
