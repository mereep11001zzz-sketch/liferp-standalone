from pathlib import Path
import os,sys,json
sys.path.insert(0,str(Path(__file__).parent))
from plates import *
for p in json.loads((w/'side.json').read_text()):
 if 'oblique' in p[0]:
  sh.studio_light='paint.sl' if p[0].endswith('0') else 'rim.sl'
 else:
  sh.studio_light='paint.sl'
  for name,f,*_ in p[1]:
   if name+'-foot' in cache:continue
   data=source(name,f)
   v,t=data['v'],data['t']
   q=v.copy()
   q[:,1]=v[:,2]
   q[:,2]=-(v[:,1]+71)
   sole=t[(v[t,2]<168).all(1)]
   used=np.unique(sole)
   np.savez(w/name/'foot.npz',v=q[used],t=np.searchsorted(used,sole))
   np.savez(w/name/'instep.npz',v=v,t=t)
   cache[name+'-foot']=True
  p[1][0]=[name,'foot',0,0,0,0,0]
  p[1][1]=[name,'instep',90,0,-71,72,0]
  p[1][2]=[name,'instep',34,0,-71,48,-23]
 render(*p)
