"""Check quantisation at the seat reversal on both the .blend and the mm array."""
import os,bpy,numpy as np,json
from pathlib import Path
from mathutils.bvhtree import BVHTree
s=bpy.context.scene;o=s.objects['Skin'];w=Path(os.environ['HLW'])/s['id']
z=np.load(w/'228000.npz');t=z['t'];old=z['v']
def measure(v):
 b=BVHTree.FromPolygons(v.tolist(),t.tolist(),all_triangles=True)
 bad=[(i,j) for i,j in b.overlap(b) if i<j and set(t[i]).isdisjoint(t[j])]
 if bad:print(old[t[np.ravel(bad[:1])]],flush=True)
 return len(bad)
def real(f):
 s.frame_set(int(f),subframe=f%1);m=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
 q=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',q);return q.reshape(-1,3)
a=np.load(w/'motion/674.npy');b=np.load(w/'motion/676.npy')
rows=[]
for h in [0,.125,.25,.375,.5,.625,.75,.875,1]:
 f=674+2*h;v=real(f)
 rows.append(dict(f=f,blender=measure(v),mm=measure(a+(b-a)*h),double=measure(a.astype(float)+(b.astype(float)-a)*h)))
 print(rows[-1],flush=True)
(Path(os.environ['HL13'])/'data'/'precision.json').write_text(json.dumps(rows,indent=2))
