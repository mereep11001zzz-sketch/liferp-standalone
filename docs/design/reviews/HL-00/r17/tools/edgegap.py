from grip import *
def edges(tris,sel,p):
 t=tris[sel[tris].all(1)];e=np.unique(np.sort(np.stack([t.ravel(),t[:,[1,2,0]].ravel()],1),1),axis=0)
 return p[e].astype(float)
def gap(l,r):
 a,b=l[:,0,None,:],l[:,1,None,:];c,d=r[None,:,0,:],r[None,:,1,:]
 u=b-a;v=d-c;w=a-c
 dot=lambda i,j:(i*j).sum(-1)
 A,B,C,D,E=dot(u,u),dot(u,v),dot(v,v),dot(u,w),dot(v,w)
 s=np.clip((B*E-C*D)/np.maximum(A*C-B*B,1.e-12),0,1)
 t=np.clip((E+B*s)/C,0,1);s=np.clip((B*t-D)/A,0,1)
 return float(norm(w+s[:,:,None]*u-t[:,:,None]*v).min())
result={}
for k in ('Mz','Fz'):
 d=work/k;r=load(d);v=np.load(d/'rest.npz')['v'];q=np.load(d/'pose/090.npz');p=q['v'];t=q['t']
 for side in [1,-1]:
  ids,*_,th,ind=classify(v,r.j,side)
  x=np.zeros(len(v),bool);x[ids]=th;y=np.zeros_like(x);y[ids]=ind
  result[k+str(side)]=gap(edges(t,x,p),edges(t,y,p))
print(result);write(out/'data/edges.json',result)
