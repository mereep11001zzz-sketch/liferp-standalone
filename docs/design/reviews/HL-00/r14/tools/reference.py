"""Only extract the previous boundary as a comparison, never as generation input."""
import os,sys,json,bpy,numpy as np
from pathlib import Path
s=bpy.context.scene;k=s['id'][0];folder=Path(os.environ['HLW'])/(k+'13')
folder.mkdir(exist_ok=True)
for f in [1,90,116,158,174,188,214,492,544]:
 s.frame_set(f);m=s.objects['Skin'].evaluated_get(bpy.context.evaluated_depsgraph_get()).data
 v=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',v)
 t=np.empty(len(m.loops),'i');m.loops.foreach_get('vertex_index',t)
 extra={}
 for name,i in [('Chair','2'),('Oral arcs','4')]:
  if name not in s.objects or s.objects[name].hide_render:continue
  mm=s.objects[name].evaluated_get(bpy.context.evaluated_depsgraph_get()).data
  coords=np.empty(3*len(mm.vertices),'f');mm.vertices.foreach_get('co',coords)
  tri=np.empty(len(mm.loops),'i');mm.loops.foreach_get('vertex_index',tri)
  extra['v'+i]=coords.reshape(-1,3)*1000;extra['t'+i]=tri.reshape(-1,3)
 np.savez(folder/f'{f}.npz',v=v.reshape(-1,3)*1000,t=t.reshape(-1,3),**extra)
print('ref',k,len(m.polygons))
