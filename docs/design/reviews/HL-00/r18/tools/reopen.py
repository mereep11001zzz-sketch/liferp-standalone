"""Read one saved file with autoexec off. Record boundary frames, seek reversal and stopped edits."""
import bpy,sys,os,json,hashlib,numpy as np
from pathlib import Path
from mathutils import Quaternion
sys.path.insert(0,str(Path(__file__).parent))
from stage import evalv
sc=bpy.context.scene
D=Path(bpy.data.filepath);master=D.name in ('HL-00_r18_M.blend','HL-00_r18_F.blend')
controllers=[a for a in sc.objects if a.type=='ARMATURE']
out={}
for arm in controllers:
 k=arm.name.split(' ')[0];o=sc.objects[k+' | Skin'];c=arm.users_collection[0];c.hide_viewport=False
 assert len(o.data.vertices)>4000 and len(arm.pose.bones) in (17,63)
 full=len(arm.pose.bones)==63
 aux=sc.objects.get(k+' | Ocular oral')
 assert bool(aux)==full
 if D.parent.name=='exports':assert len(sc.objects)==3 and not len(bpy.data.texts)
 def sample(i):
  sc.frame_set(int(i),subframe=i-int(i));bpy.context.view_layer.update()
  return np.vstack([evalv(o),evalv(aux)]) if aux else evalv(o)
 def diff(a,b):return float(np.max(np.linalg.norm(a-b,axis=1)))
 rest=sample(0);track=[0,6,11,19,28,39,48,67.5,68,79,83,93,108,125,133,147.5,148,159,168,179]if full else [0,28,39,168,179]
 stamps={i:hashlib.sha256(sample(i).tobytes()).hexdigest()for i in track}
 reverse=all(stamps[i]==hashlib.sha256(sample(i).tobytes()).hexdigest()for i in track[::-1])
 home=diff(rest,sample(179))
 sample(0);pose=arm.pose.bones['Forearm.L'];orig=pose.rotation_quaternion.copy()
 pose.rotation_quaternion=Quaternion((1.,0.,0.),.35)
 if full:arm['blink']=.65;arm.update_tag()
 bpy.context.view_layer.update();moved=diff(rest[:len(o.data.vertices)],evalv(o))
 pose.rotation_quaternion=orig
 if full:arm['blink']=0.;arm.update_tag()
 bpy.context.view_layer.update();back=diff(rest[:len(o.data.vertices)],evalv(o))
 assert home<.05 and moved>4 and back<.05,(k,home,moved,back)
 out[k]=dict(bones=len(arm.pose.bones),verts=len(rest),returnMM=home,editMM=moved,resetMM=back,reverseBytes=reverse,sha=stamps)
 c.hide_viewport=False
 if master:
  info=json.loads(bpy.data.texts['guide.json'].as_string());delta={};export={}
  for name,(l,role,b,M)in info['parts'].items():
   if l==5:continue
   obj=sc.objects[name];a=np.empty(3*len(obj.data.vertices),'f')
   obj.data.vertices.foreach_get('co',a)
   assert np.isfinite(a).all()
   export[name]=a.reshape(-1,3)*1000
   delta[name]=[obj['blend_mm'],obj['role']]
  out[k]['parts']=len(export)
  if os.getenv('DUMP'):
   n=Path(os.environ['DUMP'])/k;n.mkdir(exist_ok=True,parents=True)
   np.savez(n/'sculpt.npz',**export);(n/'parts.json').write_text(json.dumps(delta))
pth=Path(os.environ['REPORTS']);pth.mkdir(exist_ok=True,parents=True)
(pth/(D.stem+'.json')).write_text(json.dumps(out,indent=1))
print('Reopen',D.name,len(out),flush=True)
