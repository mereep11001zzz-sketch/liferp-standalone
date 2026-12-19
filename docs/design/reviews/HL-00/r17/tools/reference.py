from forms import *
import hashlib
for k in ['Mz','Fz']:
 rows={}
 for i in range(172):
  q=np.load(work/k/('pose' if i<140 else 'hip')/('%03d.npz'%(i if i<140 else i-140)))
  a=q['v']
  rows[i]={'landmarks':a[::113],'mouth':q['v1'][::103]}
 write(out/'data'/(k+'-reference.json'),rows)
