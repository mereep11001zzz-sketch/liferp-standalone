from forms import *
import hashlib
for k in ['Mz','Fz']:
 rows={}
 for i in range(140):
  q=np.load(work/k/'pose'/('%03d.npz'%i))
  a=q['v']
  rows[i]={'landmarks':a[::113],'mouth':q['v1'][::103]}
 write(out/'data'/(k+'-reference.json'),rows)
