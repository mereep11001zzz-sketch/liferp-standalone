"""Compare two internal detail levels while exporting the exact same exterior channel set."""
import numpy as np,os,hashlib,bpy,bmesh,json,time
from pathlib import Path
s=bpy.context.scene;key=s['id'];out=Path(os.environ['HL13']);w=Path(os.environ['HLW'])
ids=[1,10,90,116,158,174,188,208,276,308,340,420,444,468,492,544,554,596,768,798]
def capture():
 t0=time.perf_counter();V=[]
 skin=s.objects['Skin']
 for i in ids:
  s.frame_set(i);m=skin.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
  v=np.empty(3*len(m.vertices),'f');m.vertices.foreach_get('co',v);V.append(v.reshape(-1,3)*1000)
 t=np.empty(len(m.loops),'i');m.loops.foreach_get('vertex_index',t)
 g=np.stack(V)
 return g,t.reshape(-1,3),dict(seconds=time.perf_counter()-t0,faces=sum(len(o.data.polygons) for o in s.objects if o.get('uid')),sha=hashlib.sha256(g.tobytes()+t.tobytes()).hexdigest())
vs,t,small=capture()
count=0
for o in s.objects:
 if o.get('uid') and o.name.startswith(('Pectoralis','Cranial','Deltoid','Gluteus','Costal','Rectus','Upper lid','Orbicularis','Scapula','Vastus','Biceps','Thigh','Superficial','Humerus','Soleus')):
  m=bmesh.new();m.from_mesh(o.data)
  bmesh.ops.triangulate(m,faces=list(m.faces))
  bmesh.ops.subdivide_edges(m,edges=list(m.edges),cuts=1,use_grid_fill=True)
  m.to_mesh(o.data);m.free();o.data.update();count+=1
other,f,large=capture()
assert large['faces']>small['faces'] and small['sha']==large['sha']
print(count,small,large,flush=True)
(out/'data'/(key+'-export.json')).write_text(json.dumps(dict(original=small,detailed=large,parts=count),indent=1))
for label,arr in [('normal',vs),('dense',other)]:np.savez(w/key/(label+'.npz'),v=arr,t=t,frames=ids)
