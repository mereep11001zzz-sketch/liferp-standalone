"""Blender asset layer. The tissue solids, rather than an existing surface, are the rebuild inputs."""
import sys,bpy,json,os,numpy as np,hashlib,tempfile,subprocess
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from field import *
def mat(n,c):
 m=bpy.data.materials.new(n);m.diffuse_color=(*c,1);return m
def collection(name,hidden=False):
 c=bpy.data.collections.new(name);bpy.context.scene.collection.children.link(c);c.hide_render=hidden;c.hide_viewport=hidden;return c
def geom(n,v,t,col,ma):
 m=bpy.data.meshes.new(n);v=v.reshape(-1,3)
 if type(t)==list:m.from_pydata((v*.001).tolist(),[],t)
 else:
  m.vertices.add(len(v));m.vertices.foreach_set('co',(v*.001).astype('f').ravel());m.loops.add(t.size)
  m.loops.foreach_set('vertex_index',t.astype('i').ravel());m.polygons.add(len(t))
  m.polygons.foreach_set('loop_start',np.arange(len(t),dtype='i')*3)
 m.polygons.foreach_set('use_smooth',np.ones(len(m.polygons),bool));m.materials.append(ma)
 m.update();o=bpy.data.objects.new(n,m);col.objects.link(o);return o
def frames(o,folder):
 if not (folder/'motion').is_dir():return
 o.shape_key_add(name='Rest')
 ids=sorted([int(p.stem) for p in (folder/'motion').glob('*.npy') if p.stem!='1'])
 for j,f in enumerate(ids):
  key=o.shape_key_add(name='Pose '+str(f),from_mix=False);pos=np.load(folder/'motion'/f'{f}.npy')
  key.data.foreach_set('co',(pos*.001).astype('f').ravel())
  for i,value in zip([1 if j==0 else ids[j-1],f,ids[j+1] if j+1<len(ids) else f+1],[0.,1.,0.]):
   key.value=value;key.keyframe_insert('value',frame=i)
 for c in o.data.shape_keys.animation_data.action.fcurves:
  for k in c.keyframe_points:k.interpolation='LINEAR'
 sc=bpy.context.scene;sc.frame_end=ids[-1];sc.frame_set(1)
def make(id,stage,step,file):
 bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;folder=w/id
 r=load(folder)
 sc.name='HL-00 r13 | '+id+' | '+stage;sc['stage']=stage;sc['id']=id;sc['grid']=step
 sc.render.fps=20;sc.unit_settings.system='METRIC'
 solids=['bone','muscle','fat','soft','socket','oral','tendon']
 colors=[(.85,.74,.54),(.58,.135,.11),(.88,.56,.18),(.48,.22,.43),(.17,.48,.65),(.80,.68,.52),(.54,.72,.70)]
 coll={k:collection('%02d | '%(i+1)+k,True) for i,k in enumerate(solids)}
 finish={k:mat(k,c) for k,c in zip(solids,colors)}
 for k,a in r.items.items():
  v=a['v'];n,m,_=v.shape;g=a['layer'];o=geom(k,v,rings(n,m),coll[g],finish[g])
  o['grid']=[n,m];o['blend_mm']=a['blend'];o['cover_mm']=a['coat'];o['op']=a['op']
  # Double precision residue confined to solid coordinates. Resolve only storage quantisation.
  o['uid']=k
  raw=np.asarray(v*10000).round().astype(np.int32)
  ref=(v*.001).astype('f').astype(float)*1e3
  diff=raw-np.round(ref*10000).astype(np.int32)
  o['correction']=diff.astype('i1').tobytes().hex()
 jcol=collection('08 | Anchors',True)
 for k,p in r.j.items():
  ob=bpy.data.objects.new('Pivot '+k,None);ob.location=np.array(p)*.001;ob.empty_display_size=.012;ob.empty_display_type='SPHERE';jcol.objects.link(ob)
 col=collection('00 | Generated')
 src=np.load(folder/('outer.npz' if stage=='chest' else '228000.npz'))
 skin=geom('Skin',src['v'],src['t'],col,mat('Neutral',(.78,.76,.74)))
 frames(skin,folder)
 if stage=='adult':
  from finish import enrich
  enrich(r,folder,col,skin)
 t=bpy.data.texts.new('Internal inputs.json');t.write((folder/'body.json').read_text(encoding='utf8'))
 t=bpy.data.texts.new('01 Regenerate.py');t.write((Path(__file__).parent/'button.py').read_text(encoding='utf8'))
 bpy.context.view_layer.objects.active=skin;skin.select_set(True)
 for area in bpy.context.screen.areas:
  if area.type=='VIEW_3D':
   space=area.spaces.active;space.region_3d.view_distance=1.55 if stage=='chest' else 2.9
   space.region_3d.view_location=(0,0,1.21 if stage=='chest' else .86)
   space.region_3d.view_perspective='ORTHO';space.region_3d.view_rotation=(.707107,.707107,0,0)
   space.shading.color_type='MATERIAL';space.overlay.show_floor=False
 sc.frame_set(1);bpy.context.preferences.filepaths.save_version=0
 assert not file.exists(),file
 bpy.ops.wm.save_as_mainfile(filepath=str(file),compress=True)
def export(folder):
 sc=bpy.context.scene;sc.frame_set(1)
 if bpy.context.mode!='OBJECT':bpy.ops.object.mode_set(mode='OBJECT')
 spec=json.loads(bpy.data.texts['Internal inputs.json'].as_string());r=Model(spec['sex'],**spec['par'])
 r.j=spec['j'];lookup={o.get('uid'):o for o in sc.objects if 'uid' in o}
 for k,a in spec['parts'].items():
  o=lookup[k];n,m=o['grid'];v=np.empty(n*m*3,'f');o.data.vertices.foreach_get('co',v)
  p=(v.reshape(-1,3).astype(float)*1e3).round(4)+np.frombuffer(bytes.fromhex(o['correction']),dtype='i1').reshape(-1,3)*.0001
  X=np.array(o.matrix_world);p=p@X[:3,:3].T+X[:3,3]*1000
  r.add(a['layer'],k,np.array(a['axes']),p.reshape(n,m,3),o['blend_mm'],o['cover_mm'],o['op'])
 r.save(folder)
def rebuild():
 sc=bpy.context.scene;tool=Path(__file__).parent
 with tempfile.TemporaryDirectory(prefix='hl13-') as tmp:
  d=Path(tmp);export(d)
  env=dict(os.environ,HLW=tmp,HL13=str(tool.parent))
  deps=[tool/'pydeps',Path(tempfile.gettempdir())/'livs_hl00_r01'/'lib',Path(tempfile.gettempdir())/'livs_hl00_r13'/'lib']
  env['PYTHONPATH']=os.pathsep.join([str(p) for p in deps if p.is_dir()]+[env.get('PYTHONPATH','')])
  cmd=['py','-3.12',str(tool/'regenerate.py'),str(d),sc['stage'],str(sc['grid'])]
  proc=subprocess.run(cmd,env=env,capture_output=True,text=True,errors='replace',creationflags=0x08000000)
  if proc.returncode:raise RuntimeError(proc.stderr[-1200:])
  with np.load(d/'outer.npz') as cache:z=dict(cache)
  old=sc.objects['Skin']
  test=geom('Generated preview',z['v'],z['t'],old.users_collection[0],old.data.materials[0])
  old.hide_viewport=True;old.hide_render=True
  print('Rebuilt',len(test.data.vertices),'vertices. Static preview created. Hide preview and restore Skin for playback.')
if __name__=='__main__':
 stage,step,key=sys.argv[sys.argv.index('--')+1:]
 d=out/'pilot' if stage=='chest' else out;d.mkdir(exist_ok=True)
 make(key,stage,float(step),d/('HL-00_r13_'+key[0]+'.blend'))
