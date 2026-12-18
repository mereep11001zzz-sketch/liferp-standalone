"""Numerical diagnostic only. Never write body coordinates from this test."""
import inspect,sys,os,bpy,numpy as np
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from facemotion import *
from mathutils.bvhtree import BVHTree
for k in ('Mbase','Fbase','MA','MB','FA','FB'):
 folder=w/k
 if not (folder/'228000.npz').exists():continue
 z=np.load(folder/'228000.npz');v=z['v'];t=z['t']
 data=read(folder/'body.json')
 r=Model(k[0],**data['par']);c=cfg(r)
 ids=(abs(v[:,2]-c['H'])<29)&(v[:,1]<-48)
 idx=np.full(len(v),-1,'i');idx[ids]=np.arange(ids.sum());t=idx[t[ids[t].all(1)]];r.v=v[ids];lst=t.tolist()
 def pairs(p):
  b=BVHTree.FromPolygons(p.tolist(),lst,all_triangles=True)
  return sum(i<j and set(lst[i]).isdisjoint(lst[j]) for i,j in b.overlap(b))
 for factor in [.95,.975,.988,.993,.996,.998]:
  env=dict(globals());exec(inspect.getsource(expression).replace('blink*.978',f'blink*{factor}').replace('S(d,0,10)','S(d,2,11)').replace('24,12.)','20,11.5)').replace('t*t/19','t*t/20').replace('+.0015*dx*dx','+.004*dx*dx'),env)
  print(k,factor,*[pairs(env['expression'](r,smile=s,blink=1.)) for s in (0.,1.)],flush=True)
