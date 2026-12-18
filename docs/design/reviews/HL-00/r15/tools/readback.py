"""Open masters with --disable-autoexec; run explicitly. Saves only a standalone diagnostic JSON."""
from pathlib import Path
import bpy,os,json,numpy as np,hashlib
sc=bpy.context.scene;s=sc.name[-1]
def co(name):
 ob=sc.objects[name];m=ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
 a=np.empty(len(m.vertices)*3,'f');m.vertices.foreach_get('co',a);return a.reshape(-1,3)*1000
def dist(a,b):return float(np.linalg.norm(a-b,axis=1).max())
def regen():
 sc.frame_set(1)
 exec(bpy.data.texts['01 Panels.py'].as_string(),{'__name__':'__main__'})
 bpy.context.view_layer.update()
def pts():return np.vstack([co(n) for n in ['Abdominal sample','Margin Upper tarsal support.L','Margin Lower tarsal support.L']])
for c in sc.collection.children:
 if c.name.startswith('00 '):c.hide_viewport=False
sc.frame_set(1)
ref=pts()
regen();start=dist(ref,pts())
fat=sc.objects['Subcutaneous trunk'];v=np.empty(len(fat.data.vertices)*3,'f');fat.data.vertices.foreach_get('co',v)
q=v.reshape(2,127,181,3).copy();q[1,53:58,92:102,1]-=.003
fat.data.vertices.foreach_set('co',q.ravel());fat.data.update()
regen();delta=dist(ref,pts())
fat.data.vertices.foreach_set('co',v);fat.data.update();regen();reset=dist(ref,pts())
assert start<.05 and reset<.05 and delta>2
frames={};ledger={}
for f in [1,85,90,111,116,158,174,188,208,214,226,420,487,492,539,544,596,1,116,1]:
 sc.frame_set(f)
 a=np.vstack([co(n) for n in ['Humerus.L','Patella.L','Tibia.L','Rectus femoris.L','Globe.L','Upper tarsal support.L','Upper vermilion.L','Glandular plate.L' if s=='F' else 'Pectoral fan.L']])
 h=hashlib.sha256(a.tobytes()).hexdigest()
 if f in frames:assert frames[f]==h
 frames[f]=h
 if f in (174,208):
  for t in ['.L','.R']:
   gap=dist(co('Margin Upper tarsal support'+t)[:65],co('Margin Lower tarsal support'+t)[:65])
   print('actual',t,f,gap);assert gap<.05
   ledger[str(f)+t]=gap
assert frames[1]==frames[226]==frames[596] and frames[90]!=frames[1]!=frames[492]
r=dict(sex=s,objects=len(sc.objects),regen_mm=start,change_mm=delta,return_mm=reset,blink=ledger,sampleHash=frames)
(Path(os.environ['HLW'])/('read-'+s+'.json')).write_text(json.dumps(r,indent=1))
print('READ_OK',s,len(sc.objects),start,delta,reset,ledger)
