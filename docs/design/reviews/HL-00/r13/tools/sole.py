from whole import *
import trimesh as tr
def single(r,step):
 x,y,z=grids(r,'adult',step)
 x=x[(x>28)&(x<210)];z=z[z<116]
 g=Field([x,y,z])
 for n,a in r.items.items():
  if a['v'][:,:,2].min()<125:g.sample(a)
 np.maximum(g.d,-z[:,None,None],out=g.d)
 v,t=g.extract();q=tr.Trimesh(v,t,process=True)
 print(r.sex,q.euler_number,q.body_count,len(q.outline().entities))
 for cap in [-175,-167,-158,-152,-143]:
  g0=g.d[:,abs(y-cap).argmin(),:]
  from skimage.measure import find_contours
  print(cap,[[round(np.interp(p[:,1].min(),np.arange(len(x)),x)),round(np.interp(p[:,1].max(),np.arange(len(x)),x)),round(np.interp(p[:,0].mean(),np.arange(len(z)),z))] for p in find_contours(g0,0)])
if __name__=='__main__':
 for k in 'MF':single(body(k),3.8)
