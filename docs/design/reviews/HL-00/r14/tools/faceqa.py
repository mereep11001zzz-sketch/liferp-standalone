import bpy,numpy as np,sys,os
from mathutils.bvhtree import BVHTree as B
from pathlib import Path
w=Path(os.environ['HLW']);o=Path(os.environ['HL13'])/'face'
sys.path.insert(0,str(Path(__file__).parent))
from plates import render
def tree(v,t):return B.FromPolygons(v.tolist(),t.tolist(),all_triangles=True)
def check(k):
 H=1593 if k[0]=='M' else 1503
 for i in range(10):
  d=np.load(w/k/f'{i}.npz');v=d['v'];t=d['t'];b=tree(v,t)
  hits=[(a,c) for a,c in b.overlap(b) if a<c and set(t[a]).isdisjoint(t[c])]
  ext=b.overlap(tree(d['v4'],d['t4']))
  print(k,i,len(hits),len(ext),[tuple(np.round(v[t[a][0]]-[0,0,H],1)) for a,c in (hits+ext)[:2]],flush=True)
 def slots(labels,angles):
  return [[k,i,yaw,0,0,H+3,0] for i in labels for yaw in angles]
 render(o/(k+'-neutral'),slots([0],[0,44,90,146]),244,276,372)
 render(o/(k+'-tests'),slots([0,1,2,3],[29]),224,263,344)
 render(o/(k+'-blink'),[[k,i,0,29,-78,H,0] for i in [0,6,3]],63,46,369)
for k in sys.argv[sys.argv.index('--')+1:]:check(k)
