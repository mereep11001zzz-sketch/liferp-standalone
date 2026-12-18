from pathlib import Path
import bpy,json,numpy as np,os,sys
from mathutils.bvhtree import BVHTree
for key in sys.argv[sys.argv.index('--')+1:]:
 d=Path(os.environ['HLW'])/key
 v=np.load(d/'rest.npz')['v']
 p=json.loads((d/'boundaries.json').read_text())
 def zone(i):
  q=[(x,(int(i)-q['offset'])//80) for x,q in p.items() if 0<=int(i)-q['offset']<800]
  return str(q[0]) if q else 'other'
 import collections
 for n in ['portrait','arm','chair','squat','pinch','fist','blink','jaw','face']:
  f=np.load(d/(n+'.npz'));x,t=f['v'],f['t']
  b=BVHTree.FromPolygons(x,t,all_triangles=True)
  h=[(i,j) for i,j in b.overlap(b) if i<j and set(t[i]).isdisjoint(t[j])]
  if not h:print(key,n,0);continue
  pts=v[t[np.array(h),0]]
  print(key,n,len(h),'at',pts.reshape(-1,3).min(0).round(),pts.reshape(-1,3).max(0).round(),collections.Counter([zone(t[i,0]) for e in h for i in e]).most_common(3))
  if n=='blink':print('first',[(i,j) for i,j in h][:3],flush=True)
