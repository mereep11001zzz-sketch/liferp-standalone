"""Compound cohort: remove sub-5 micron edges in the common rest topology before binding."""
from field import *
def condition(v,t):
 a,b=t.ravel(),np.roll(t,1,1).ravel()
 idx=(np.linalg.norm(v[a]-v[b],axis=1)<.005)&(v[a,2]>v[:,2].max()-225)
 remap=np.arange(len(v))
 for p,q in zip(a[idx],b[idx]):
  p,q=remap[p],remap[q]
  if p!=q:remap[remap==max(p,q)]=min(p,q)
 u=remap[t];u=u[np.all(u!=np.roll(u,1,1),axis=1)]
 use=np.unique(u);assert len(use)*2-len(u)==4
 return use,np.searchsorted(use,u).astype('i')
if __name__=='__main__':
 for k in sys.argv[1:]:
  d=w/k;p=d/'228000.npz'
  z=np.load(d/'before-micro.npz');v=z['v'];ix,t=condition(v,z['t']);z.close()
  print(k,len(v)-len(ix))
  if len(v)>len(ix):
   (out/'data'/(k+'-broad.csv')).write_bytes((out/'data'/(k+'-contact.csv')).read_bytes())
   np.savez(p,v=v[ix],t=t)
