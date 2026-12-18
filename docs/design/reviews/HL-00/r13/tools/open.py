import bpy,sys,os,numpy as np,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from native import export,w,out
sc=bpy.context.scene;k=sc['id'];stage=sc['stage'];folder=w/k
def get(o):
 bpy.context.view_layer.update()
 v=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.vertices
 a=np.empty(len(v)*3,'f');v.foreach_get('co',a)
 return a.reshape(-1,3)*1e3
info={};skin=sc.objects['Skin'];sc.frame_set(1);base=get(skin)
for i in sorted((folder/'motion').glob('*.npy')):
 sc.frame_set(int(i.stem));v=get(skin)
 info[i.stem]=float(np.linalg.norm(v-np.load(i),axis=1).max())
assert max(info.values())<.05,max(info.values())
sc.frame_set(1);export(folder/'clean')
o=sc.objects['Pectoralis.L'];a=np.zeros(len(o.data.vertices)*3,'f');o.data.vertices.foreach_get('co',a)
p=a.reshape((*o['grid'],3)).copy();p[:,:,1]+=.51*(p[:,:,1]-p[:,:,1].mean(1)[:,None])
o.data.vertices.foreach_set('co',p.ravel());o.data.update();export(folder/'changed')
o.data.vertices.foreach_set('co',a);o.data.update();export(folder/'return')
e=float(np.linalg.norm(get(skin)-base,axis=1).max());assert e<.05
(out/'data'/(stage+k+'-open.json')).write_text(json.dumps(dict(error=info,reset=e,filename=Path(bpy.data.filepath).name),indent=1))
print('READ',k,stage,len(info),max(info.values()),e)
