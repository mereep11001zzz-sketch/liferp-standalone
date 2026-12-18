from kinetics import *
from pathlib import Path
for k in ['MA','FA','MB','FB','Mbase','Fbase']:
 r=getbody(k);cmd=read(w/k/'commands.json')
 for f,a in cmd.items():
  if a['kind']=='face':
   a.pop('kind');v=expression(r,**a);np.save(w/k/'motion'/f'{f}.npy',v)
 print('updated',k,flush=True)
