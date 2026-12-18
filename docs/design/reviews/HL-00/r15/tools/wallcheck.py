import os,json,numpy as np,csv
from pathlib import Path
from mathutils.bvhtree import BVHTree
w=Path(os.environ['HLW']);out=Path(__file__).resolve().parent.parent
rows=[]
for k in ['M','F','MU','MV','MW','MY','FU','FV','FW','FY']:
 with np.load(w/k/'1.npz') as z:
  tab=json.loads(str(z['spec']));v=z['vertices'];t=z['triangles']
 def points(n):
  _,a,b,c,d=tab[n];return v[a:a+b],t[c:c+d]-a
 def tree(n):
  return BVHTree.FromPolygons(*points(n),all_triangles=True)
 p=points('Subcutaneous trunk')[0].reshape(2,127,181,3)
 p0,p1=p[:,:,65:116]
 dist=np.linalg.norm(p1-p0,axis=2)
 step=np.diff(p1[:,:,2],axis=0).min()
 pad=tree('Subcutaneous trunk')
 for side in ['.L','.R']:
  for n in ['Rectus '+str(i) for i in range(4)]+['Rectus pubic attachment','Rectus costal slip 1']:
   b=tree(n+side)
   if n=='Rectus pubic attachment':other='Ischiopubic ring'+side
   elif n.startswith('Rectus costal'):other='Costal cartilage 07'+side
   else:other='Intersection '+str(min(2,int(n[-1])))+side
   rows.append([k,n+side,dist.min(),step,len(b.overlap(pad)),other,len(b.overlap(tree(other))) if other in tab else ''])
with open(out/'data'/'wallcheck.csv','w',newline='') as fp:
 a=csv.writer(fp);a.writerow(['k','name','minThickness','riseMin','innerContactPairs','neighbor','join']);a.writerows(rows)
print(rows[:6])
