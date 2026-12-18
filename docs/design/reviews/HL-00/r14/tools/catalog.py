import sys,bpy
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from native import *
s=sys.argv[-1];dest=out/('HL-00_r14_variants_'+s+'.blend')
bpy.ops.wm.read_factory_settings(use_empty=True)
catalog=read(out/'data'/'inputs.json');sub={k:x for k,x in catalog.items() if k.startswith(s)}
col=collection('HL-00 | '+s);clay=mat('Exterior',(.78,.76,.74))
for i,(key,x) in enumerate(sub.items()):
 data=np.load(w/key/'228000.npz');ob=geom(key,data['v'],data['t'],col,clay)
 ob.location=((i%6-2.5)*1.14,i//6*2.24,0)
 for n,u in x['inputs'].items():ob[n]=u
 if key in [s+'A',s+'B']:
  ob.shape_key_add(name='Rest')
  for f in (90,116,158,174,188,208,214,276,308,420,444,468,492,544,554):
   pos=np.load(w/key/'motion'/(str(f)+'.npy'))
   p=ob.shape_key_add(name='F '+str(f),from_mix=False)
   p.data.foreach_set('co',(pos*.001).astype('f').ravel())
bpy.data.texts.new('inputs.json').write(json.dumps(sub,indent=1))
for a in bpy.context.screen.areas:
 if a.type=='VIEW_3D':
  u=a.spaces.active.region_3d;u.view_location=(0,3.3,.85);u.view_distance=10
  u.view_perspective='ORTHO';u.view_rotation=(.84,.542,0,0)
assert not dest.exists()
bpy.ops.wm.save_as_mainfile(filepath=str(dest),compress=True)
