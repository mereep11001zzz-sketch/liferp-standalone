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
 use=np.unique(u);assert 2*len(use)-len(u)==2*len(v)-len(t)
 return use,np.searchsorted(use,u).astype('i')
