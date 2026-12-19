"""Experimental local weighted edge projections for testing sliding around axilla."""
from motion import *
from shoot import add,save
def relax(r,v,method):
 x,y,z=r.v.T
 j=r.r.joint;s=r.r.sp;free=S(abs(x),s-147,s-47)*S(abs(x),s+243,s+85)*S(z,j-331,j-126)*S(z,j+89,j-8)
 t=r.t[(free[r.t]>0).any(1)];idx=np.unique(t);t=np.searchsorted(idx,t);p=r.v[idx];b=v[idx].astype(float);u=free[idx,None]
 i,h=np.unique(np.sort(np.stack([t.ravel(),t[:,[1,2,0]].ravel()],1),1),axis=0).T
 l=norm(p[i]-p[h]);count=np.maximum(np.bincount(np.r_[i,h]),1)[:,None]
 if method==1:
  weights=np.ones(len(i));k=coo_matrix((np.r_[weights,weights],(np.r_[i,h],np.r_[h,i])),shape=(len(idx),)*2).tocsc()
  L=diags(count.ravel())-k
  D=(.005+(1-u.ravel())**2*1.8)
  from scipy.sparse.linalg import factorized
  f=factorized((L+diags(D)).tocsc());base=b.copy()
  for _ in range(7):
   e=b[i]-b[h];goal=unit(e)*l[:,None]
   net=np.stack([np.bincount(i,weights=y,minlength=len(idx))-np.bincount(h,weights=y,minlength=len(idx)) for y in goal.T],1)
   b=f(net+D[:,None]*base)
 else:
  for it in range(72):
   e=b[i]-b[h];q=norm(e);corr=unit(e)*np.maximum(q-l*1.18,0)[:,None]
   b-=u/count*np.stack([np.bincount(i,weights=y,minlength=len(idx))-np.bincount(h,weights=y,minlength=len(idx)) for y in corr.T],1)
 a=v.copy();a[idx]+=(b-v[idx])*u
 m=(abs(x[idx][i])>s-54)&(abs(x[idx][i])<s+74)&(z[idx][i]>j-172)&(z[idx][i]<j-54)&(l>.8)
 return a,np.percentile(norm(a[idx][i]-a[idx][h])[m]/l[m],[5,50,95,100])
if __name__=='__main__':
 result={}
 for k in ['Fz','Mz']:
  r=Rig(k);q=np.load(r.d/'pose/008.npz')
  for m in [1,2]:
   a0,z=relax(r,q['v'],m);result[k+str(m)]=z;print(k,m,z,flush=True)
   np.savez(r.d/('sl'+str(m)+'.npz'),v=a0,t=r.t,v1=q['v1'],t1=q['t1'])
  add(k[0]+'-constraint',[(k,x,10) for x in ['pose/008','sl1','sl2']],916,610,r.r.joint-117,600)
 write(out/'data/constraint.json',result)
 save('constraints')
