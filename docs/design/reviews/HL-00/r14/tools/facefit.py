"""Diagnostic search of eyelid taper and sagittal curve, against all six poses."""
import inspect,sys,os,bpy,numpy as np,itertools
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from facemotion import *
from mathutils.bvhtree import BVHTree
def prepare(k):
 folder=w/k;z=np.load(folder/'228000.npz');v=z['v'];t=z['t']
 data=read(folder/'body.json')
 r=Model(k[0],**data['par']);c=cfg(r)
 ids=(abs(v[:,2]-c['H'])<30)&(v[:,1]<-46)
 idx=np.full(len(v),-1,'i');idx[ids]=np.arange(ids.sum());t=idx[t[ids[t].all(1)]];r.v=v[ids];r.lst=t.tolist()
 return r
def pairs(r,p):
 b=BVHTree.FromPolygons(p.tolist(),r.lst,all_triangles=True)
 return sum(i<j and set(r.lst[i]).isdisjoint(r.lst[j]) for i,j in b.overlap(b))
cases=[prepare(k) for k in ('MA','Mbase','Fbase','FA','FB','MB')]
src=inspect.getsource(expression).replace('blink*.978','blink*.95').replace('S(d,0,10)','S(d,2,11)').replace('24,12.)','20,11.5)').replace('t*t/19','t*t/20').replace('+.0015*dx*dx','+.004*dx*dx')
for factor in [.997,.993,.985,.978,.97]:
 wins=[]
 for a,b,c,d in itertools.product([0,2,3.5],[9,10,11,12],[10.5,12.,14.],[19,20,22,24]):
  g=src.replace('blink*.95',f'blink*{factor}').replace('S(d,2,11)',f'S(d,{a},{b})').replace('20,11.5',f'24,{c}').replace('t*t/20',f't*t/{d}').replace('+.004*dx*dx','+.0015*dx*dx')
  env=dict(globals());exec(g,env)
  fn=env['expression']
  if all(pairs(r,fn(r,blink=1.))==0 for r in cases):
   if all(pairs(r,fn(r,smile=s,blink=h))==0 for r in cases for s,h in [(1,1),(.7,.9),(0,.7)]):
    print('PASS',factor,a,b,c,d,flush=True);wins.append([factor,a,b,c,d])
  if len(wins)>=3:break
 print('tested',factor,flush=True)
 if wins:break
