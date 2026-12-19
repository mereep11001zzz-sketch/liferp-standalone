"""Regional muscle control & independent orbit/lip controls on a fixed skull."""
from build import *
from apertures import mask,extras
from shoot import add,save
from concurrent.futures import ProcessPoolExecutor
def single(s):
 key=s+'upper'
 r=form(key,upper=1.84)
 bake(r,key,3.5)
 return key
def portrait(k):
 r,v,t,p=mask(k);np.savez(work/k/'portrait.npz',v=v,t=t,**extras(r))
 return r,v,p
if __name__=='__main__':
 import shutil
 with ProcessPoolExecutor(2) as pool:list(pool.map(single,'MF'))
 log={}
 for s in ['M','F']:
  k=s+'z';r=load(work/k);u,v,p=portrait(s+'upper')
  log[s+'upper']=dict(input=u.c,maxJoint=max(norm(r.j[n]-v) for n,v in u.j.items()))
  for yaw in [0,90]:
   add(s+'-local'+str(yaw),[(n,'portrait',yaw) for n in [s+'upper',k,k+'thigh']],852,1880,902,486)
  for name,params in [('lid',dict(lid=1.04)),('lip',dict(mouth=1.47))]:
   trial=s+name;a=form(trial,**params)
   a.persist(work/trial)
   shutil.copyfile(work/k/'base.npz',work/trial/'base.npz')
   a,v,pa=portrait(trial);q=np.load(work/k/'rest.npz')
   assert np.array_equal(q['t'],np.load(work/trial/'rest.npz')['t'])
   diff=norm(q['v']-v.astype('f'));i=pa['mouth']['offset'];j=pa['eye-1']['offset']
   log[trial]=dict(inputs=a.c,lid=float(diff[j:i].max()),lips=float(diff[i:].max()),elsewhere=float(diff[:j].max()))
  add(s+'-landmark',[(n,'portrait',0) for n in [s+'lid',k,s+'lip']],224,262,r.eye-9,564)
 write(out/'data/isolates.json',log)
 save('isolates')
