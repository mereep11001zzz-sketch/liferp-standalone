import bpy,os,sys,json,numpy as np,math
from pathlib import Path
from mathutils import Matrix
root=Path(os.environ['HLW']);out=Path(os.environ['HL13'])
def clear():
 bpy.ops.wm.read_factory_settings(use_empty=True)
 sc=bpy.context.scene;sc.render.fps=10;sc.frame_start=0;sc.frame_end=179;sc.unit_settings.system='METRIC';sc.unit_settings.length_unit='MILLIMETERS'
 sc.render.engine='BLENDER_WORKBENCH';sc.display.shading.color_type='MATERIAL';sc.display.shading.studio_light='paint.sl'
 for area in bpy.context.screen.areas:
  if area.type=='VIEW_3D':
   v=area.spaces.active;v.overlay.show_overlays=False;v.shading.color_type='MATERIAL';v.shading.studio_light='paint.sl'
   v.region_3d.view_distance=2.95;v.region_3d.view_location=(0,0,.875);v.region_3d.view_rotation=(.7071068,.7071068,0,0);v.region_3d.view_perspective='ORTHO'
 bpy.context.preferences.filepaths.save_version=0
 for c in [(.78,.76,.74),(.89,.50,.12),(.49,.115,.082),(.22,.45,.62),(.95,.64,.20),(.74,.73,.71),(.16,.26,.31)]:
  m=bpy.data.materials.new('Clay');m.diffuse_color=(*c,1)
def group(n,hidden=False,parent=None):
 c=bpy.data.collections.new(n);(parent or bpy.context.scene.collection).children.link(c);c.hide_viewport=c.hide_render=hidden;return c
def mesh(n,c,v,t,m=0):
 x=bpy.data.meshes.new(n);x.vertices.add(len(v));x.vertices.foreach_set('co',(v*.001).astype('f').ravel())
 x.loops.add(t.size);x.loops.foreach_set('vertex_index',t.astype('i').ravel())
 x.polygons.add(len(t));x.polygons.foreach_set('loop_start',np.arange(len(t),dtype='i')*3);x.polygons.foreach_set('use_smooth',np.ones(len(t),bool));x.update()
 x.materials.append(list(bpy.data.materials)[m]);o=bpy.data.objects.new(n,x);c.objects.link(o);return o
def driver(block,rig,path,expression):
 d=block.driver_add('value').driver;v=d.variables.new();v.type='SINGLE_PROP';v.name='x';v.targets[0].id=rig;v.targets[0].data_path=path;d.expression=expression
def make(k):
 d=root/k;cfg=json.loads((d/'bones.json').read_text());bones=cfg['bones']
 layer=group(k+' | rig + surface');data=bpy.data.armatures.new(k);arm=bpy.data.objects.new(k+' · Controller',data);layer.objects.link(arm)
 bpy.context.view_layer.objects.active=arm;arm.show_in_front=True;data.display_type='STICK'
 bpy.ops.object.mode_set(mode='EDIT')
 for n,b in bones.items():
  ed=data.edit_bones.new(n);ed.head=np.array(b['h'])*.001;ed.tail=np.array(b['t'])*.001
  if b['parent']:ed.parent=data.edit_bones[b['parent']]
 bpy.ops.object.mode_set(mode='POSE')
 for b in arm.pose.bones:b.rotation_mode='QUATERNION'
 bpy.ops.object.mode_set(mode='OBJECT')
 rest={b.name:b.matrix_local.copy() for b in data.bones};last={}
 for frame,p in cfg['track'].items():
  i=float(frame)
  if i==0 or (i%20==0) or (i%20==19):bpy.context.scene.timeline_markers.new(['Reach','Elbow','Twist','Grasp','Blink','Jaw','Abduct','Knees','Spine'][int(i//20)],frame=int(i))
  for n,t in p.items():
   t=np.array(t);t[:3,3]*=.001;p[n]=Matrix(t)
   parent=bones[n]['parent'];local=rest[n].inverted()@(p[parent].inverted()@p[n] if parent else p[n])@rest[n]
   b=arm.pose.bones[n];b.location=local.translation;q=local.to_quaternion()
   if n in last and last[n].dot(q)<0:q.negate()
   last[n]=q;b.rotation_quaternion=q
   b.keyframe_insert('location',frame=i,group=n);b.keyframe_insert('rotation_quaternion',frame=i,group=n)
 full=k[1]!='p'
 for n in ['blink','smile']:
  arm[n]=0.;arm.id_properties_ui(n).update(min=0.,max=1.)
  if full:
   for i,x in ([(0,0),(80,0),(83,1),(84,1),(87,0),(91,0),(93,1),(94,1),(97,0),(99,0),(179,0)] if n=='blink' else [(0,0),(87,0),(91,1),(95,1),(99,0),(179,0)]):
    arm[n]=float(x);arm.keyframe_insert('["'+n+'"]',frame=i)
 for f in arm.animation_data.action.fcurves:
  for pt in f.keyframe_points:pt.interpolation='LINEAR'
 g=np.load(d/('skin.npz' if full else 'base.npz'));v,t=g['v'],g['t'];o=mesh(k+' | Skin',layer,v,t)
 w=np.load(d/'bind.npz');names=list(bones);ix=w['indices'];weights=w['weights']
 for i,bn in enumerate(names):
  gr=o.vertex_groups.new(name=bn)
  for l,m in zip(*np.where((ix==i)&(weights>1.e-6))):gr.add([int(l)],float(weights[l,m]),'REPLACE')
 o.shape_key_add(name='Basis')
 for n in w.files[2:]:
  block=o.shape_key_add(name=n,from_mix=False);block.data.foreach_set('co',((w[n]+v)*.001).astype('f').ravel())
  if n.startswith('Contract'):driver(block,arm,'pose.bones["Forearm'+n[-2:]+'"].rotation_quaternion[0]','min(1.0,max(0.0,(1.0-x*x)*2.0))')
  elif n in ['blink','smile']:driver(block,arm,'["'+n+'"]','x')
  elif n=='jaw':driver(block,arm,'pose.bones["Mandible"].rotation_quaternion[0]','min(1.0,max(0.0,(1.0-x*x)*106.6))')
 mod=o.modifiers.new('Skeletal deformation','ARMATURE');mod.object=arm;mod.use_deform_preserve_volume=True
 extra=None
 if full:
  extra=mesh(k+' | Ocular oral',layer,g['v1'],g['t1'],5)
  for n in np.unique(g['bones']):
   a=extra.vertex_groups.new(name=str(n));a.add(np.flatnonzero(g['bones']==n).tolist(),1,'REPLACE')
  ex=extra.modifiers.new('Eyes and dental arch','ARMATURE');ex.object=arm
 return arm,o,extra,layer
def evalv(ob):
 q=ob.evaluated_get(bpy.context.evaluated_depsgraph_get());a=np.empty(len(q.data.vertices)*3,'f');q.data.vertices.foreach_get('co',a);return a.reshape(-1,3)*1000
def capture(k,arm,o,extra,frames):
 d=root/k;layer=d/'poses';layer.mkdir(exist_ok=True)
 g=np.load(d/('skin.npz' if extra else 'base.npz'));bones={};metrics=[]
 for i in frames:
  bpy.context.scene.frame_set(i);v=evalv(o)
  q={'v':v,'t':g['t']}
  if extra:q.update(v1=evalv(extra),t1=g['t1'])
  b={n.name:np.array([n.head,n.tail])*1000 for n in arm.pose.bones};bones[i]=np.stack(list(b.values()))
  np.savez(layer/('%03d.npz'%i),**q)
  a,b0=b['Arm.L'];u=b0-a;angle=math.degrees(math.acos(-u[2]/np.linalg.norm(u)))
  metrics.append([i,angle,float(abs(np.linalg.norm(u)-np.linalg.norm(bones[0][list(b).index('Arm.L')][0]-bones[0][list(b).index('Arm.L')][1]))),float(np.max(np.linalg.norm(v-g['v'],axis=1))),float(v[:,2].min())])
 np.savez(d/'anchors.npz',v=np.stack(list(bones.values())),frames=np.array(frames),names=list(b))
 (d/'metric.json').write_text(json.dumps(metrics))
 bpy.context.scene.frame_set(0)
def write(n):
 bpy.context.scene.frame_set(0)
 bpy.ops.wm.save_as_mainfile(filepath=str(out/('HL-00_r18_'+n+'.blend')),compress=True)
if __name__=='__main__':
 for s in sys.argv[sys.argv.index('--')+1:]:
  clear()
  for suffix in ['p','pm','pf','pmf','ph','pl']:
   k=s+suffix;arm,o,aux,c=make(k);capture(k,arm,o,aux,[0,24,28,39,164,168,179])
   c.hide_viewport=c.hide_render=suffix!='p'
  write('proof_'+s)
