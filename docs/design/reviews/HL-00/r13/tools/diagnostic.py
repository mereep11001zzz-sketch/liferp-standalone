import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from plates import *
sh.color_type='VERTEX'
for k in ('Mbase','Fbase'):
 a=dict(np.load(w/k/'marks.npz'));u=dict(np.load(w/k/'strain.npz'))
 J=json.loads((w/k/'body.json').read_text())['j']
 slots=[]
 for i,(name,v,pivot) in enumerate([('mark',a['v'],'elbow.L'),('base',a['v'],'knee.L'),('bend',u['v'],'knee.L')]):
  file=w/k/(name+'.npz');np.savez(file,v=v,t=a['t'])
  key=str(i)+k+'--'+str(len(v));update(key,v,a['t'],0)
  mesh=objs[key].data
  attr=mesh.color_attributes.new(name='Diagnostic',type='FLOAT_COLOR',domain='POINT')
  rgb=np.tile([.74,.75,.73],(len(v),1))
  def shade(t,color):
   rgb[:]+=np.clip(t,0,1)[:,None]*(np.array(color)-rgb)
  if i==0:
   shade(a['pigment'],[.3,.58,.7]);shade(a['grain']*.19,[.11,.11,.11]);shade(a['rest_line'],[.18,.16,.11]);shade(a['scar'],[1.,.38,.04])
  if i==2:
   shade(u['e']*4,[1.,.31,.04]);shade(-u['e']*4,[.025,.41,.52])
  attr.data.foreach_set('color',np.c_[rgb,np.ones(len(v))].astype('f').ravel())
  idx=np.linalg.norm(a['v']-J[pivot],axis=1)<66
  c=v[idx].mean(0);slots.append([k,name,20 if i==0 else 68,*c,0])
 render(out/'views'/('skin-'+k[0]),slots,286,350,420)
