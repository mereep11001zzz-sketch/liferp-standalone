# Run in Object mode on a copy. Preserve the original vertex count and ordering.
import bpy,json,numpy as np,os
from pathlib import Path
s=json.loads(bpy.data.texts['parts.json'].as_string())
p=Path(os.environ['HLW'])/(s['sex']+'-edit')
p.mkdir(parents=True,exist_ok=True);arrays={}
for n,x in s['parts'].items():
 o=bpy.data.objects[n];q=np.empty(3*len(o.data.vertices),'f');o.data.vertices.foreach_get('co',q)
 m=np.array(o.matrix_world);q=(q.reshape(-1,3)@m[:3,:3].T+m[:3,3])*1000
 arrays[n]=q.reshape(o['rings'],-1,3).astype('f')
 x['b']=float(o['blend_mm'])
(p/'parts.json').write_text(json.dumps(s));np.savez(p/'solid.npz',**arrays)
