from native import *
def channel(o,k,x):
 a=o.data.attributes.new(k,'FLOAT','POINT')
 a.data.foreach_set('value',np.array(x,'f').ravel())
def enrich(r,folder,col,skin):
 sc=bpy.context.scene
 skin['model']='adult'
 skin['inputs']='See Internal inputs.json. Static regeneration is separate from the performance cache.'
 z=np.load(folder/'228000.npz');v=z['v'];t=z['t']
 from markings import features
 for k,x in features(r,v).items():channel(skin,k,x)
 # Props have separate visibility and transforms keyed to the captured scene.
 commands=read(folder/'commands.json');groups={}
 for f,a in commands.items():
  path=folder/'props'/(f+'.npz')
  if not path.exists():continue
  data=np.load(path)
  for i in range(1,5):
   suf=str(i)
   if 'v'+suf not in data:continue
   name={1:'Grip '+a.get('mode',''),2:'Chair' if a['kind']=='sit' else 'Shelf',3:'Target',4:'Oral arcs'}[i]
   if name not in groups:groups[name]=[]
   groups[name].append((int(f),data['v'+suf],data['t'+suf]))
 for name,values in groups.items():
  first=values[0];ma=mat(name,(.78,.76,.74) if name=='Oral arcs' else (.97,.54,.075) if name=='Target' else (.06,.39,.39))
  ob=geom(name,first[1],first[2],col,ma)
  changed=[f for f,v0,t0 in values if not np.array_equal(v0,first[1])]
  if changed:
   ob.shape_key_add(name='Start')
   for j,(f,v0,t0) in enumerate(values):
    if f not in changed:continue
    k=ob.shape_key_add(name=str(f),from_mix=False);k.data.foreach_set('co',(v0*.001).astype('f').ravel())
    for frame,value in [(values[j-1][0],0),(f,1),(values[j+1][0] if j+1<len(values) else f+1,0)]:
     k.value=value;k.keyframe_insert('value',frame=frame)
   for fc in ob.data.shape_keys.animation_data.action.fcurves:
    for kp in fc.keyframe_points:kp.interpolation='LINEAR'
  active={x[0] for x in values}
  for f in sorted({1,*active,*(i+2 for i in active)}):
   ob.hide_render=ob.hide_viewport=f not in active
   ob.keyframe_insert('hide_render',frame=f);ob.keyframe_insert('hide_viewport',frame=f)
 for frame,n in [(1,'Neutral'),(69,'Shoulder'),(116,'ROM'),(150,'Face'),(230,'Hand'),(264,'Pinch'),(296,'D34'),(328,'D38'),(364,'Transfer'),(410,'L'),(434,'R'),(458,'Bend'),(482,'Squat'),(510,'Sit / Stand'),(630,'Brisk'),(740,'Shelf')]:sc.timeline_markers.new(n,frame=frame)
 bpy.data.texts.new('Pose inputs.json').write((folder/'commands.json').read_text())
 bpy.data.texts.new('Captured anchors.json').write((folder/'trace.json').read_text())
 sc.render.fps=20
 sc['neutral']='Rest F1'
 sc['method']='Loft volumes to closed exterior; pose cache uses the simplified boundary'
 sc.frame_set(1)
