from pathlib import Path
import sys,csv
sys.path.insert(0,str(Path(__file__).parent))
from stage import *
def tracking(k,arm):
 d=root/k;layer=group('07 Tracked attachments')
 arm.hide_render=True
 items=[]
 def smooth(x,a,b):
  t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
 for n,q in np.load(d/'internal.npz').items():
  s=n[-2:];key=n[:-2]
  if s not in ['.L','.R']:continue
  rows,m=q.shape[:2];u=np.linspace(0,1,rows);one=np.ones(rows);first,last=None,None
  flex=key in ['Biceps long','Biceps short','Brachialis']
  if key.startswith(('Clavicle','Scapular','Humer','Ulna','Radius','Acromion')):
   bone=('Clavicle' if key=='Clavicle' else 'Blade' if key.startswith(('Scapular','Acromion')) else 'Arm' if key.startswith('Humer') else 'Forearm')+s
   weights={bone:one}
  elif flex or key.startswith('Triceps'):
   origin=('Blade' if key in ['Biceps long','Biceps short','Triceps long'] else 'Arm')+s
   g=smooth(u,0,.41) if origin.startswith('Blade') else one
   last=smooth(u,.61,.99)
   weights={'Blade'+s:1-g,'Arm'+s:g-last,'Forearm'+s:last}
   first=origin;last='Forearm'+s
  elif key.startswith('Rectus abdominis'):
   weights={'Pelvis':1-smooth(u,0,.76),'Spine':smooth(u,0,.76)};first='Pelvis';last='Spine'
  elif key.endswith('deltoid'):
   h=smooth(u,.1,.76);weights={'Blade'+s:1-h,'Arm'+s:h}
  elif key.startswith('Pectoral fan'):
   h=smooth(u,.47,1);weights={'Spine':1-h,'Arm'+s:h}
  else:continue
  src=bpy.data.objects[n];ob=src.copy();ob.data=src.data.copy();ob.name='Follow '+n;layer.objects.link(ob)
  for bn,a in weights.items():
   gr=ob.vertex_groups.new(name=bn)
   for h,u0 in enumerate(a):
    if u0>0:gr.add(list(range(h*m,h*m+m)),float(u0),'REPLACE')
  if flex:
   ob.shape_key_add(name='Basis');p=ob.shape_key_add(name='Active shortening',from_mix=False)
   delta=q-q.mean(axis=1,keepdims=True)
   g=q+delta*(.184*np.sin(u*np.pi)**2)[:,None,None]
   p.data.foreach_set('co',(g*.001).astype('f').ravel())
   driver(p,arm,'pose.bones["Forearm'+s+'"].rotation_quaternion[0]','min(1.0,max(0.0,(1.0-x*x)*2.0))')
  mod=ob.modifiers.new('Tissue anchors','ARMATURE');mod.object=arm;mod.use_deform_preserve_volume=True
  items.append((ob,m,first,last,q[0].mean(0),q[-1].mean(0),3 if src.users_collection[0].name.startswith('01') else 4))
 rows=[]
 for i in [0,6,11,19,24,28,39,164,168,179]:
  bpy.context.scene.frame_set(i);pieces={}
  for ob,m,start,end,a,b,c in items:
   v=evalv(ob);t=np.empty(len(ob.data.loops),'i');ob.data.loops.foreach_get('vertex_index',t)
   vv,tt=pieces.setdefault(c,([],[]));tt.append(t.reshape(-1,3)+sum(map(len,vv)));vv.append(v)
   if start:
    def deviation(bn,p,q):
     mat=np.array(arm.pose.bones[bn].matrix@arm.data.bones[bn].matrix_local.inverted())
     return np.linalg.norm(mat[:3,:3]@p+mat[:3,3]*1000-q)
    rows.append([k,i,ob.name,start,end,deviation(start,a,v[:m].mean(0)),deviation(end,b,v[-m:].mean(0))])
  result={}
  for c,(vv,tt) in pieces.items():result['v'+str(c)]=np.vstack(vv);result['t'+str(c)]=np.vstack(tt)
  np.savez(d/('tissue%d.npz'%i),**result)
 with (out/'data'/(k+'-anchors.csv')).open('w',newline='')as f:
  c=csv.writer(f);c.writerow('key frame part origin distal errorA errorB'.split());c.writerows(rows)
 layer.hide_render=layer.hide_viewport=True
 bpy.context.scene.frame_set(0)
if __name__=='__main__':
 k=bpy.context.scene.objects[0].name
 arm=next(o for o in bpy.context.scene.objects if o.type=='ARMATURE');k=arm.name.split(' ')[0]
 bpy.context.preferences.filepaths.save_version=0
 tracking(k,arm);write(k[0])
