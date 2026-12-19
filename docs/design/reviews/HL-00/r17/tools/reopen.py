"""Run this in an isolated Blender on each downloaded master. No cached Python model needed."""
from pathlib import Path
import numpy as np,json,bpy,os
p=Path(bpy.data.filepath);s=bpy.context.scene;k=p.stem[-1]+'z'
ref=json.loads((p.parent/'data'/(k+'-reference.json')).read_text())
def coords(n):
 ob=bpy.data.objects[n].evaluated_get(bpy.context.evaluated_depsgraph_get())
 a=np.empty(3*len(ob.data.vertices),'f');ob.data.vertices.foreach_get('co',a)
 return a.reshape(-1,3)*1000
def delta(a,b):return np.linalg.norm(a-b,axis=1).max()
maxDev=0
for i in range(172):
 s.frame_set(i)
 maxDev=max(maxDev,delta(coords('Envelope')[::113],ref[str(i)]['landmarks']),delta(coords('Globe and mouth')[::103],ref[str(i)]['mouth']))
s.frame_set(0);base=coords('Envelope')
keys=bpy.data.objects['Envelope'].data.shape_keys.key_blocks
def change(x):
 for n in ['008 arm','090 pinch','116 face']:keys[n].value=x
 bpy.context.view_layer.update();return delta(base,coords('Envelope'))
moved=change(.68);restored=change(0.)
parts=json.loads(bpy.data.texts['parts.json'].as_string())['parts'];assert all(n in bpy.data.objects for n in parts)
summary=dict(master=p.name,version=bpy.app.version_string,internal=len(parts),trials=len(bpy.data.collections['09 | Variants'].objects),vertices=len(base),frames=172,maxDev_mm=float(maxDev),moved_mm=float(moved),restore_mm=float(restored),dependencies=len(bpy.data.libraries))
print('REOPEN',json.dumps(summary));assert maxDev<.05 and moved>10 and restored<.05 and not bpy.data.libraries
if 'REPORT' in os.environ:(Path(os.environ['REPORT'])/(k+'-reload.json')).write_text(json.dumps(summary,indent=1))
