from anatomy import *
from scipy.sparse import csr_matrix
def simplify_edges(v,t,locked,budget):
 # Directed edge collapse to an existing rig sample. Both skin coordinates and weights stay coupled.
 n=len(v);parent=np.arange(n);rng=np.random.default_rng(33)
 for cycle in range(47):
  if len(t)<=budget:break
  e=t.ravel();b=np.roll(t,-1,1).ravel()
  C=csr_matrix((np.ones(len(e),np.int32),(e,b)),shape=(n,n))
  A1=C.maximum(C.T)
  adj=A1.multiply(A1@A1).tocoo()
  i,j=adj.row,adj.col
  allowed=(adj.data==2)&~locked[i]
  i=i[allowed];j=j[allowed]
  if not len(i):break
  diff=length(v[i]-v[j])*(.96+.08*rng.random(len(i)))
  pick=np.full(n,1e9);np.minimum.at(pick,i,diff)
  tar=np.arange(n);ix=diff==pick[i];tar[i[ix]]=j[ix]
  u=v[t[:,0]];d=v[t[:,1]];h=v[t[:,2]]
  normal=unit(np.cross(d-u,h-u))
  for b in range(3):
   a,i,j=np.roll(t,b,1).T
   N=np.cross(v[i]-v[tar[a]],v[j]-v[tar[a]])
   dot=np.einsum('ij,ij->i',normal,N)
   invalid=((dot<.73*length(N))|(dot<.14))&(tar[a]!=i)&(tar[a]!=j)
   pick[a[invalid]]=1e9
  pick[pick>(7.3 if budget>45000 else 14.5)]=1e9
  q=pick.copy();np.minimum.at(q,e,pick[np.roll(t,-1,1).ravel()])
  chosen=np.flatnonzero((q==pick)&(pick<1e8))
  chosen=chosen[pick[chosen].argsort()[:(len(t)-budget)//2]]
  if not len(chosen):break
  chosen=chosen[:min(len(chosen),max(24,len(e)//48))]
  step=np.arange(n);step[chosen]=tar[chosen];parent=step[parent];t=step[t]
  t=t[(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])]
 idx,rev=np.unique(parent,return_inverse=True)
 return v[idx],rev[t].astype('i'),idx,rev
