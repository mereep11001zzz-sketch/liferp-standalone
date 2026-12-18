import bpy,os,numpy as np,json
from pathlib import Path
s=bpy.context.scene;k=s['id'][0]+'14';d=Path(os.environ['HLW'])/k;d.mkdir(exist_ok=True)
cfg=json.loads(bpy.data.texts['Internal inputs.json'].as_string());T=[];V=[];a=b=0;meta={}
for o in s.objects:
 if 'uid' not in o:continue
 layer=cfg['parts'][o['uid']]['layer']
 if layer=='socket':continue
 v=np.empty(len(o.data.vertices)*3,'f');o.data.vertices.foreach_get('co',v);v=v.reshape(-1,3)*1000
 t=np.empty(len(o.data.loop_triangles)*3,'i');o.data.loop_triangles.foreach_get('vertices',t);t=t.reshape(-1,3)
 meta[o['uid']]=[dict(bone=1,muscle=3,tendon=2,soft=5,fat=4,oral=1)[layer],a,len(v),b,len(t)]
 T.append(t+a);V.append(v);a+=len(v);b+=len(t)
np.savez(d/'1.npz',vertices=np.vstack(V),triangles=np.vstack(T),spec=json.dumps(meta),meta='{}')
print(k,a,b)
