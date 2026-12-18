import bpy,numpy as np,os,json,hashlib
from pathlib import Path
w=Path(os.environ['HLW']);sc=bpy.context.scene;s=sc['adult'];t=Path(bpy.data.filepath)
assert sc['revision']=='r12' and hashlib.sha256(t.read_bytes()).hexdigest()==json.loads((t.parent/'data'/s/'read.json').read_text())['sha256']
d=w/(s+'12');d.mkdir(exist_ok=True)
for i in [1,10,32,84,90,98,116,147,196,541,564,626,944,*range(69,148,2)]:
 sc.frame_set(i);m=sc.objects['HL | Surface'].evaluated_get(bpy.context.evaluated_depsgraph_get()).data
 v=np.empty(3*len(m.vertices),'f');m.vertices.foreach_get('co',v)
 f=np.empty(len(m.loops),'i');m.loops.foreach_get('vertex_index',f)
 np.savez(d/('outer' if i==1 else str(i)),v=v.reshape(-1,3)*1000,t=f.reshape(-1,3))
print('REFERENCE',s,sc.name)
