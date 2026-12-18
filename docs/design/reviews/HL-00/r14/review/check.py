"""Blender -b one_received_file.blend -P check.py. No saving. Needs PYTHONPATH for external python only."""
import bpy,sys,os,json,hashlib
import numpy as np
from pathlib import Path
scene=bpy.context.scene
base=Path(bpy.data.filepath).resolve().parent
pack=base/'tools'
def coords(o):
 m=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
 a=np.empty(len(m.vertices)*3,'f')
 m.vertices.foreach_get('co',a)
 assert np.isfinite(a).all()
 return a
def digest(a):return hashlib.sha256(a.tobytes()).hexdigest()
if 'id' in scene:
 k=scene['id']
 o=scene.objects['Skin']
 parts=[x for x in scene.objects if x.get('uid')]
 pivots=[x for x in scene.objects if x.name.startswith('Pivot ')]
 frames={}
 for f in [1,90,116,158,174,188,208,226,276,308,420,492,544,596,698,768,798,1,116,1]:
  scene.frame_set(f)
  v=coords(o)
  if f in frames:assert frames[f]==digest(v)
  frames[f]=digest(v)
 ref=next(r for r in __import__('csv').DictReader((base/'data'/'measures.csv').open(encoding='utf8')) if r['id']==k)
 assert bpy.data.texts.get('Internal inputs.json') and len(parts)>300
 exec(bpy.data.texts['01 Regenerate.py'].as_string(),{'__name__':'__main__'})
 preview=scene.objects['Generated preview']
 a=coords(preview)
 assert len(a)==int(ref['vertices'])*3 and len(preview.data.polygons)==int(ref['tri'])
 result=dict(k=k,parts=len(parts),anchors=len(pivots),skin=len(v)//3,frames=frames,rebuilt=len(a)//3,rebuiltSHA=digest(a))
else:
 items=json.loads(bpy.data.texts['inputs.json'].as_string())
 assert len(items) in [25,28]
 checks={}
 for k in items:
  o=scene.objects[k];v=coords(o)
  if k[1:] in ('A','B'):
   keys=o.data.shape_keys.key_blocks
   for f in (116,208,276,492,544):
    key=keys['F '+str(f)];key.value=1;b=coords(o)
    assert np.max(abs(b-v))>0;key.value=0
    assert digest(coords(o))==digest(v)
   checks[k]=len(keys)-1
 result=dict(count=len(items),keys=checks)
print('R14_VALIDATED',Path(bpy.data.filepath).stem,json.dumps(result),flush=True)
