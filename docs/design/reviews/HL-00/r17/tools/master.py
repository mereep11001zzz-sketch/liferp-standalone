import bpy,numpy as np,json,os,sys,hashlib
from pathlib import Path
out=Path(__file__).resolve().parent.parent;k=sys.argv[-1];d=Path(os.environ['HLW'])/k
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.fps=10;s.frame_start=0;s.frame_end=171
s.unit_settings.system='METRIC';s.unit_settings.length_unit='MILLIMETERS'
def group(name,hide=True):
 c=bpy.data.collections.new(name);s.collection.children.link(c);c.hide_viewport=c.hide_render=hide;return c
groups=[group(n,i!=0) for i,n in enumerate(['00 | Skin + test','01 | Bones','02 | Muscle + tendon','03 | Support + cartilage','04 | Fat','05 | Oral','06 | Bed to envelope','07 | Pivots','08 | Cuts','09 | Variants'])]
mats=[]
for col in [(.78,.76,.74),(.89,.50,.12),(.49,.115,.082),(.22,.45,.62),(.95,.64,.20),(.81,.58,.57),(.95,.64,.20),(.25,.26,.3),(.2,.2,.2),(.78,.76,.74)]:
 m=bpy.data.materials.new('Clay');m.diffuse_color=(*col,1);mats.append(m)
def mesh(n,v,t,i):
 m=bpy.data.meshes.new(n);m.vertices.add(len(v));m.vertices.foreach_set('co',(v*.001).astype('f').ravel())
 m.loops.add(t.size);m.loops.foreach_set('vertex_index',t.astype('i').ravel());m.polygons.add(len(t))
 m.polygons.foreach_set('loop_start',np.arange(len(t),dtype='i')*3);m.polygons.foreach_set('use_smooth',np.ones(len(t),bool))
 m.update();m.materials.append(mats[i]);o=bpy.data.objects.new(n,m);groups[i].objects.link(o);return o
def text(n,x):bpy.data.texts.new(n).write(x)
def closed(n,m):
 i=np.arange(n*m).reshape(n,m);j=np.roll(i,-1,axis=1);q=np.arange(1,m-1);c=np.c_[q*0,q+1,q]
 return np.vstack([np.stack(z,-1).reshape(-1,3) for z in ((i[:-1],j[:-1],i[1:]),(i[1:],j[:-1],j[1:]))]+[c,c[:,::-1]+m*(n-1)])
info=json.loads((d/'parts.json').read_text());track=json.loads((out/'data'/(k+'-pivots.json')).read_text())
for i in range(32):track[str(140+i)]=['abduct',i,{}]
text('parts.json',json.dumps(info));text('dump.py',(out/'tools/dump.py').read_text(encoding='utf8'));text('poses.json',json.dumps(track))
p=np.load(d/'solid.npz')
for n,q in info['parts'].items():
 v=p[n];obj=mesh(n,v.reshape(-1,3),closed(*v.shape[:2]),8 if q['op']<0 else q['layer'])
 obj['rings']=len(v);obj['blend_mm']=q['b'];obj['op']=q['op']
for n,pos in info['joints'].items():
 o=bpy.data.objects.new('Pivot.'+n,None);groups[7].objects.link(o);o.location=np.array(pos)*.001;o.empty_display_size=.011
a=np.load(d/'bed.npz');b=np.load(d/'base.npz')
mesh('Subcutaneous interval',np.vstack([a['v'],b['v']]),np.vstack([a['t'],b['t'][:,::-1]+len(a['v'])]),6)
for f in sorted(d.parent.glob(k+'*/portrait.npz')):
 if f.parent==d or f.parent.name.endswith(('zd','-copy')):continue
 g=np.load(f);o=mesh('Trial.'+f.parent.name,np.vstack([g['v'],g['v1']]),np.vstack([g['t'],g['t1']+len(g['v'])]),9)
 o.hide_set(True);o['params']=json.dumps(json.loads((f.parent/'parts.json').read_text())['inputs'])
g=np.load(d/'pose/048.npz');chair=mesh('Seat.405',g['v2'],g['t2'],0);chair.data.materials[0]=mats[7]
for i in [0,40,60]:
 chair.hide_viewport=chair.hide_render=i!=40
 for prop in ('hide_viewport','hide_render'):chair.keyframe_insert(prop,frame=i)
for suffix,obj in [('','Envelope'),('1','Globe and mouth')]:
 keys={};ids=[]
 for f in range(172):
  data=np.load(d/('pose' if f<140 else 'hip')/('%03d.npz'%(f if f<140 else f-140)));v=data['v'+suffix];arr=(v*.001).astype('f').ravel();digest=hashlib.sha256(arr).digest();ids.append(digest)
  if f==0:
   o=mesh(obj,v,data['t'+suffix],0);o.shape_key_add(name='Rest');keys[digest]=None
  if digest not in keys:
   key=o.shape_key_add(name='%03d '%f+track[str(f)][0],from_mix=False);key.data.foreach_set('co',arr);keys[digest]=key
 for id,key in keys.items():
  if not key:continue
  for i,x in enumerate(ids):
   if x==id or (i>0 and ids[i-1]==id) or (i<171 and ids[i+1]==id):
    key.value=float(x==id);key.keyframe_insert('value',frame=i)
 for c in o.data.shape_keys.animation_data.action.fcurves:
  for pt in c.keyframe_points:pt.interpolation='LINEAR'
for f in [0,20,40,60,70,84,100,114,124,139,140,149,161,171]:s.timeline_markers.new(track[str(f)][0],frame=f)
s.frame_set(0)
for a in bpy.context.screen.areas:
 if a.type=='VIEW_3D':
  v=a.spaces.active;v.region_3d.view_location=(0,0,.90);v.region_3d.view_distance=2.9;v.region_3d.view_rotation=(.7071068,.7071068,0,0);v.region_3d.view_perspective='ORTHO';v.overlay.show_overlays=False;v.shading.color_type='MATERIAL';v.shading.studio_light='paint.sl'
s.render.engine='BLENDER_WORKBENCH';s['version']='HL-00 r17 / '+k;s['unit']='metres / input mm'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(out/('HL-00_r17_'+k[0]+'.blend')),compress=True)
