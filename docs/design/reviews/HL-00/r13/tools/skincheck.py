import bpy,os,json,sys,numpy as np
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from markings import transient,read,w,out
sc=bpy.context.scene;k=sc['id'];o=sc.objects['Skin'];p=w/k;p.mkdir(exist_ok=True,parents=True);J=json.loads(bpy.data.texts['Internal inputs.json'].as_string())['j']
keys=['pigment','grain','rest_line','scar'];a={};stat={}
for f in (1,90,158,188,226,492,544,768,798):
 sc.frame_set(f);m=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
 v=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',v);v=v.reshape(-1,3)*1000
 if f==1:
  ref=v;t=np.empty(len(m.loops),'i');m.loops.foreach_get('vertex_index',t);t=t.reshape(-1,3)
 for x in keys:
  b=np.empty(len(v),'f');m.attributes[x].data.foreach_get('value',b)
  if f==1:a[x]=b
  assert np.array_equal(a[x],b)
 e=transient(ref,v,t);ix=np.linalg.norm(ref-J['knee.L'],axis=1)<88
 stat[f]=dict(maxAbs=float(abs(e).max()),kneeP95=float(np.percentile(abs(e[ix]),95)),unchanged=keys)
 if f==492:np.savez(p/'strain.npz',e=e,v=v)
np.savez(p/'marks.npz',v=ref,t=t,**a)
(out/'data'/(k+'-skin.json')).write_text(json.dumps(stat,indent=1));print(k,'checked')
# Verify the actual embedded text in a fresh process. Discard the preview on quit.
exec(bpy.data.texts['01 Regenerate.py'].as_string(),{'__name__':'__main__'})
print('preview',len(sc.objects['Generated preview'].data.vertices))
