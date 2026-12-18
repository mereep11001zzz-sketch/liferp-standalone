from build import *
from apertures import mask,extras
import hashlib
def digest(a):return hashlib.sha256(a.tobytes()).hexdigest()
for k in sys.argv[1:]:
 assert k in ['Mz','Fz','M-edit','F-edit']
 key=k+'-copy'
 r=load(work/k) if '-edit' in k else form(k)
 bake(r,key,3.5,True)
 r,v,t,p=mask(key)
 np.savez(work/key/'portrait.npz',v=v,t=t,**extras(r))
 raw=np.load(work/key/'rest.npz')
 stat={n:digest(raw[n]) for n in ['v','t']}
 if '-edit' not in k:
  orig=np.load(work/k/'rest.npz')
  stat.update(facesMatch=np.array_equal(raw['t'],orig['t']),maxDelta=float(norm(raw['v']-orig['v']).max()))
  write(out/'data'/(k+'-repeat.json'),stat)
 print(k,stat)
