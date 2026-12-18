import sys,os;sys.path.insert(0,os.path.dirname(__file__))
from collide import *
for k in sys.argv[sys.argv.index('--')+1:]:
 d=np.load(w/(k+'.npz'));v,t=d['v'],d['t'];n,p=test(v,t)
 cross=0
 if 'v1' in d or 'v2' in d:
  b=BVHTree.FromPolygons(v.tolist(),t.tolist(),all_triangles=True)
  for i in ['1','2']:
   if 'v'+i not in d:continue
   q=d['v'+i];a=d['t'+i]
   if i=='2':q=q-np.array([0,0,.2])
   z=b.overlap(BVHTree.FromPolygons(q.tolist(),a.tolist(),all_triangles=True));cross+=len(z)
   if z:p+=['ext',np.round(v[t[z[0][0],0]]).tolist()]
 print(k,n,cross,p[:1],p[-1:] if cross else '',flush=True)
