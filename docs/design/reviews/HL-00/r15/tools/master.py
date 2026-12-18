"""Construct editable scene from sampled solids, without writing to an existing master."""
import bpy,numpy as np,sys,os,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from patch import abdomen_panel,eyelid
w=Path(os.environ['HLW']);out=Path(__file__).resolve().parent.parent;s=sys.argv[-1]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene;sc.render.fps=20;sc.frame_end=596
sc.unit_settings.system='METRIC';sc.name='HL-00 r15 | '+s
sc['hip_mm']=833 if s=='F' else 887
sc['instructions']='1 rest, 80-90, 106-116, 150-226, 410-420, 482-492, 534-544. Inspect sampled frames. Partial outer surfaces only.'
def read(k,f):
 with np.load(w/k/(str(f)+'.npz')) as z:
  v=z['vertices'];t=z['triangles'];return {n:(a,v[b:b+c],t[d:d+e]-b) for n,(a,b,c,d,e) in json.loads(str(z['spec'])).items()},json.loads(str(z['meta']))
pal=[(.77,.75,.72),(.94,.62,.23),(.94,.66,.61),(.58,.12,.085),(.98,.63,.18),(.18,.48,.75),(.86,.87,.82)]
cols={};mats=[]
def collection(n,hide=False):
 c=bpy.data.collections.new(n);sc.collection.children.link(c);c.hide_viewport=c.hide_render=hide;return c
for i,n in enumerate(['00 | Regional samples','01 | Skeleton','02 | Tendon and cartilage','03 | Muscle','04 | Fat','05 | Soft tissue','06 | Eyes']):
 cols[i]=collection(n,i==0);ma=bpy.data.materials.new(n);ma.diffuse_color=(*pal[i],1);mats.append(ma)
def obj(c,n,v,t,col=None,shift=(0,0,0)):
 g=bpy.data.meshes.new(n);g.vertices.add(len(v));g.loops.add(t.size);g.polygons.add(len(t))
 g.vertices.foreach_set('co',(v*.001).astype('f').ravel());g.loops.foreach_set('vertex_index',np.ascontiguousarray(t,dtype='i').ravel());g.polygons.foreach_set('loop_start',np.arange(len(t),dtype='i')*3)
 g.polygons.foreach_set('use_smooth',np.ones(len(t),bool));g.materials.append(mats[c]);g.update()
 o=bpy.data.objects.new(n,g);(cols[c] if col==None else col).objects.link(o);o.location=shift
 return o
def expand(d):
 a={n:v for n,(_,v,t) in d.items()}
 for n in list(a):
  if 'tarsal support' in n:d['Margin '+n]=(0,*eyelid(a,n))
 return d
d,info=read(s,1);expand(d)
obs={}
for n,(c,v,t) in d.items():obs[n]=obj(c,n,v,t)
obj(0,'Abdominal sample',*abdomen_panel({n:v for n,(_,v,t) in d.items()},sc['hip_mm']))
pcol=collection('07 | Rest anchors',True)
for n,v in info['anchors'].items():
 ob=bpy.data.objects.new(n,None);pcol.objects.link(ob);ob.location=np.array(v)*.001;ob.empty_display_size=.008
for k in ['U','V','W','Y']:
 subset,settings=read(s+k,1);c=collection('08 | Abdomen '+k,True)
 for n,(kind,v,t) in subset.items():obj(kind,k+' '+n,v,t,c)
 obj(0,k+' sample',*abdomen_panel({n:v for n,(_,v,t) in subset.items()},sc['hip_mm']),c,(.41,0,0))
for key,names in [('09 | Chest',['small','central','large','local'] if s=='F' else []),('10 | Head',['orig','nose','eyes','chin','combo']),('11 | Mid thigh',['bulk','cover'])]:
 if names:
  c=collection(key,True)
  for j,k in enumerate(names):
   subset,settings=read(s+k,1)
   for n,(kind,v,t) in subset.items():obj(kind,k+' '+n,v,t,c,((j-(len(names)-1)*.5)*(.28 if 'Head' in key else .86),0,0))
frames=sorted([1,80,90,94,106,116,122,*range(150,227,2),410,420,428,482,492,504,534,544,596]+[a+i for a in [80,106,410,482,534] for i in range(1,9)])
anchors={};channels={}
for j,f in enumerate(frames):
 if f in [80,94,106,122,410,428,482,504,534,596]:continue
 posed,m=read(s,f);anchors[f]=m['trace']
 if f==1:continue
 for n,(_,v,t) in expand(posed).items():
  if np.array_equal(v,d[n][1]):continue
  o=obs[n]
  if o.data.shape_keys==None:o.shape_key_add(name='Rest')
  key=o.shape_key_add(name='F'+str(f),from_mix=False)
  key.data.foreach_set('co',(v*.001).astype('f').ravel())
  for t,x in [(frames[j-1],0.),(f,1.),(frames[j+1],0.)]:
   key.value=x;key.keyframe_insert('value',frame=t)
 print(f,flush=True)
for ob in obs.values():
 if ob.data.shape_keys:
  for curve in ob.data.shape_keys.animation_data.action.fcurves:
   for p in curve.keyframe_points:p.interpolation='LINEAR'
for f,n in [(1,'Rest'),(90,'Raise A'),(116,'Raise B'),(158,'Smile'),(174,'Blink'),(188,'Jaw'),(208,'Smile blink'),(226,'Neutral'),(420,'Shift'),(492,'Squat'),(544,'Seat')]:sc.timeline_markers.new(n,frame=f)
bpy.data.texts.new('01 Panels.py').write((out/'tools/patch.py').read_text(encoding='utf8'))
bpy.data.texts.new('Input.json').write((out/'data'/(s+'.json')).read_text())
bpy.data.texts.new('Motion.json').write(json.dumps(anchors,indent=1))
for a in bpy.context.screen.areas:
 if a.type=='VIEW_3D':
  v=a.spaces.active;v.shading.color_type='MATERIAL';v.region_3d.view_distance=2.63;v.region_3d.view_location=(0,0,.86);v.region_3d.view_rotation=(.7071,.7071,0,0);v.region_3d.view_perspective='ORTHO'
sc.frame_set(1);dest=Path(os.environ.get('HL_DEST',out))/('HL-00_r15_'+s+'.blend')
assert not dest.exists()
bpy.ops.wm.save_as_mainfile(filepath=str(dest),compress=True)
