# Two deliberately isolated flexion experiments. Neither writes to the baked motion.
from takes import *
import kinetics,inspect
src=inspect.getsource(kinetics.support)
jobs=[]
for key in ['Mbase','Fbase']:
 r=getbody(key)
 for f,a in track(r):
  if f not in [492,544]:continue
  original,bones=support(r,a['kind'],a['amount'],a.get('lean'))
  slots=[]
  for j,piece in enumerate(['','alpha=sector(H-b[2],0,84+36*S(P[:,1]-b[1],-25,38))','alpha=sector(H-b[2],0,148)\n  alpha=alpha+(H-b[2])/400*G(H-b[2],75)*S(P[:,1]-b[1],8,53)']):
   fn=src.replace('  shank=Rotation','  '+piece+'\n  shank=Rotation')
   env=dict(vars(kinetics));exec(fn,env)
   v,bb=env['support'](r,a['kind'],a['amount'],a.get('lean'))
   n='bend%d-%d'%(f,j);np.savez(w/key/(n+'.npz'),v=v,t=r.t)
   slots.append([key,n,83,0,*bones['1'][1][1:],0])
  jobs.append([str(out/'views'/('bends-'+key+str(f))),slots,500,485,435])
write(w/'bend-qa.json',jobs)
