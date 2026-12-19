import numpy as np,os,sys,json,bpy
from pathlib import Path
w=Path(os.environ['HLW']);out=Path(os.environ['HL13'])
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.engine='BLENDER_WORKBENCH'
sc.world=bpy.data.worlds.new('Studio');sc.world.color=(.135,.169,.209)
sc.display.render_aa=os.environ.get('AA','5')
sh=sc.display.shading;sh.light='STUDIO';sh.studio_light='paint.sl';sh.color_type='MATERIAL'
sc.view_settings.view_transform='Standard';sc.view_settings.look='None';sc.render.resolution_percentage=100;sc.render.image_settings.color_mode='RGB'
def mat(c):
 a=bpy.data.materials.new('Clay');a.diffuse_color=(*c,1);return a
palette=[mat(c) for c in [(.78,.76,.74),(.74,.73,.71),(.12,.19,.21),(.89,.50,.12),(.49,.115,.082),(.95,.64,.20),(.22,.45,.62),(.81,.58,.57)]]
cam=bpy.data.cameras.new('Ortho');o=bpy.data.objects.new('Ortho',cam);sc.collection.objects.link(o);sc.camera=o
cam.type='ORTHO';o.location=(0,-5,0);o.rotation_euler=(np.pi/2,0,0)
objs={}
def update(k,v,t,idx):
 if k in objs and (len(v)!=len(objs[k].data.vertices) or cache.get(k)!=hash(t.tobytes())):
  old=objs.pop(k);m=old.data;bpy.data.objects.remove(old,do_unlink=True);bpy.data.meshes.remove(m)
 if k not in objs:
  cache[k]=hash(t.tobytes())
  m=bpy.data.meshes.new('View');m.vertices.add(len(v));m.loops.add(t.size);m.loops.foreach_set('vertex_index',t.astype('i').ravel())
  m.polygons.add(len(t));m.polygons.foreach_set('loop_start',np.arange(len(t),dtype='i')*3)
  m.polygons.foreach_set('use_smooth',np.full(len(t),True,bool));m.materials.append(palette[idx]);o=bpy.data.objects.new(k,m);sc.collection.objects.link(o);objs[k]=o
 o=objs[k];o.hide_render=False;m=o.data;m.vertices.foreach_set('co',(v*.001).astype('f').ravel());m.update()
cache={}
def source(name,f):
 if str(f).startswith('@'):
  d=w/name
  if name not in cache:cache[name]=np.load(d/'228000.npz')['t']
  k=str(f)[1:]
  props=d/'props'/(k+'.npz')
  return dict(v=np.load(d/'motion'/(k+'.npy')),t=cache[name],**(dict(np.load(props)) if props.exists() else {}))
 return np.load(w/name/(str(f)+'.npz'))
def render(fn,slots,width,height,pix,lights=0):
 for ob in objs.values():ob.hide_render=True
 N=len(slots);sh.studiolight_rotate_z=lights
 for i,(name,f,yaw,cx,cy,cz,tilt) in enumerate(slots):
  data=source(name,f);a=np.deg2rad(-yaw);b=np.deg2rad(-tilt)
  def transform(v):
   x,y,z=(v-np.array([cx,cy,cz])).T
   x,y=x*np.cos(a)-y*np.sin(a),x*np.sin(a)+y*np.cos(a)
   z=y*np.sin(b)+z*np.cos(b)
   return np.stack([np.clip(x,-width*.498,width*.498)+(i-(N-1)*.5)*width,y,z],1)
  for j in range(8):
   suf=str(j) if j else ''
   if 'v'+suf in data:update(str(i)+name+'-'+suf+'-'+str(len(data['v'+suf])),transform(data['v'+suf]),data['t'+suf],j)
 cam.ortho_scale=max(width*N,height)/1000
 sc.render.resolution_x=pix*N;sc.render.resolution_y=int(round(height*pix/width/2)*2)
 sc.render.filepath=str(fn)+'.png';bpy.ops.render.render(write_still=True)
if __name__=='__main__':
 for p in json.loads((w/(os.environ.get('JOB','draft')+'.json')).read_text()):render(*p)
