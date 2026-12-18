from field import *
from scipy.spatial.transform import Rotation
def turn(P,cen,rv,weights):
 u=unit(rv);theta=np.linalg.norm(rv)*weights[:,None]
 q=P-cen
 return cen+q*np.cos(theta)+np.cross(u,q)*np.sin(theta)+(q@u)[:,None]*u*(1-np.cos(theta))
def align(a,b):
 a=unit(a);b=unit(b);d=np.cross(a,b)
 return unit(d)*np.arctan2(np.linalg.norm(d),np.dot(a,b))
def readmesh(folder):
 data=np.load(folder/'outer.npz')
 return data['v'],data['t']
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import factorized
class Sleeve:
 def __init__(self,v,t,r,sign):
  side='.L' if sign==1 else '.R'
  a,e,l=[np.array(r.j[k+side]) for k in ('ac','elbow','wrist')]
  x=sign*v[:,0];z=a[2]-v[:,2];u=x-abs(a[0]);y=v[:,1]
  self.sign=sign;self.a=a;self.e=e;self.l=l;self.v=v
  self.down=(z>=261)&(u>26+56*S(z,284,501))&(z<864)
  self.mid=(x>33)&(z<261)&(z>-96)
  self.mv=np.flatnonzero(self.mid)
  ids=np.flatnonzero(self.mid)
  tri=t[self.mid[t].any(1)]
  edges=np.concatenate([tri[:,[0,1]],tri[:,[1,2]],tri[:,[2,0]]])
  edges=np.unique(np.sort(edges,axis=1),axis=0)
  ll=np.linalg.norm(v[edges[:,0]]-v[edges[:,1]],axis=1)
  self.step=float(np.median(ll))
  weight=np.minimum(4,self.step/np.maximum(ll,.1)).astype(float)
  i,j=np.r_[edges,edges[:,::-1]].T
  b=coo_matrix((np.tile(weight,2),(i,j)),shape=(len(v),len(v))).tocsr()
  L=diags(b.sum(1).A1)-b
  self.L=L[ids]
  self.K=L[ids][:,ids].tocsc()
  src=self.down.astype(float)
  # guide the twist toward the humeral shaft and away from the rib cage
  prior=S(u,-105+76*S(z,33,211),101-84*S(z,46,205))*S(z,-130,0)
  k=(self.step/33)**2
  self.w=src;self.w[ids]=factorized(self.K+diags(np.full(len(ids),k),format='csc'))(k*prior[ids]-self.L@src)
  self.i=i;self.j=j
  self.delta=(v[i]-v[j])*np.tile(weight,2)[:,None]
  self.solve=factorized(self.K)
  # Resample the displacement, not the surface, on a regular control lattice.
  from scipy.sparse import csr_matrix
  self.reg=np.flatnonzero((x>22)&(z<310)&(z>-113))
  pts=self.v[self.reg].astype(float)
  cell=10
  g=(pts-pts.min(0))/cell+4
  self.shape=tuple(np.ceil(g.max(0)).astype(int)+5)
  I=[];D=[]
  for c in np.ndindex(2,2,2):
   I.append(np.ravel_multi_index((g.astype(int)+c).T,self.shape))
   D.append(np.prod(1-abs(g-g.astype(int)-c),1))
  self.B=csr_matrix((np.concatenate(D),(np.tile(np.arange(len(g)),8),np.concatenate(I))),shape=(len(g),np.prod(self.shape)))
  from scipy.ndimage import gaussian_filter
  def project(u):
   return self.B@gaussian_filter((self.B.T@u).reshape(*self.shape,-1),(1.72,1.72,1.72,0)).reshape(-1,u.shape[1])
  base=project(np.ones((len(g),1)))
  self.regular=lambda u:project(u)/base
  self.rest=self.regular(pts)
  self.weight=S(x[self.reg],23,68)*S(z[self.reg],298,247)*S(z[self.reg],-110,-57)
  self.shaft=S(z[self.reg],184,241)*S(u[self.reg],1,28)
  # Costal anchorage: low fascia travels less than the contracting humeral side.
  self.anchor=(S(z,50,210)*S(u,21,-24)*S(y,66,-35))[self.reg]
  self.fold=(G(z-152,64)*G(u-15,39)*G(y-7,60))[self.reg]
  self.dorsal=(G(z-25,64)*S(y,5,74)*G(u+14,63))[self.reg]
  self.patch=S(u[self.reg],-85,-29)*S(u[self.reg],78,19)*S(z[self.reg],227,114)*S(z[self.reg],-42,44)
 def place(self,rv,offset):
  a=self.a;v=self.v;ids=self.mv
  p=v.astype(float).copy()
  p[self.down]=a+(v[self.down]-a)@Rotation.from_rotvec(rv).as_matrix().T+offset
  # Integrate rotated material vectors with exact attachment and distal boundary positions.
  B=turn(self.delta,vec(0,0,0),rv,(self.w[self.i]+self.w[self.j])*.5)
  rhs=np.stack([np.bincount(self.i,weights=q,minlength=len(v))[ids] for q in B.T],1)
  p[ids]+=self.solve(rhs-self.L@p)
  k=self.reg;new=self.regular(p[k])
  correction=(v[k]-self.rest)@Rotation.from_rotvec(rv).as_matrix().T
  adj=new+(v[k]-self.rest)*(1-self.shaft[:,None])+correction*self.shaft[:,None]
  # Cuff compression and scapular elevation spread beneath the moving fold.
  adj+=self.patch[:,None]*vec(-4*self.sign,0,7)*S(np.linalg.norm(rv),.13,1.80)
  base=v[k]+self.shaft[:,None]*(a+offset+((v[k]-a)@Rotation.from_rotvec(rv).as_matrix().T)-v[k])
  kappa=S(np.linalg.norm(rv),.11,1.80)
  adj+=kappa*(self.fold[:,None]*vec(-6*self.sign,2,25)+self.dorsal[:,None]*vec(7*self.sign,-7,4))
  adj+=(v[k]-adj)*self.anchor[:,None]*.81
  p[k]=base+self.weight[:,None]*(adj-base)
  return p
def arm(v,r,angle,plane,sign=1):
 solver=r.bind[sign];a,e,l=solver.a,solver.e,solver.l
 theta,b=np.deg2rad([angle,plane])
 direction=vec(sign*np.sin(theta)*np.cos(b),-np.sin(theta)*np.sin(b),-np.cos(theta))
 rv=align(e-a,direction);j=np.arccos(unit(e-a)[2]*-1)
 f=S(theta,j,np.deg2rad(122))
 offset=vec(-sign*7*f,-29*f*np.sin(b),46*f)
 p=v+(solver.place(rv,offset)-solver.v)
 R=Rotation.from_rotvec(rv).as_matrix()
 return p.astype('f'),np.array([a+offset,a+offset+R@(e-a),a+offset+R@(l-a)])
def attach(v,t,r):r.bind={s:Sleeve(v,t,r,s) for s in (1,-1)}
def raise2(v,r,angle,plane):
 for s in (1,-1):v,j=arm(v,r,angle,plane,s)
 return v
def trial(k):
 r=load(w/k);v,t=readmesh(w/k);attach(v,t,r)
 for n,angle,plane in [(10,15.75 if r.f else 12.59,0),(32,112.17,0),(90,80.57 if r.f else 80.07,32),(116,115.716 if r.f else 114.466,32)]:
  p=raise2(v,r,angle,plane)
  np.savez(w/k/str(n),v=p,t=t)
if __name__=='__main__':
 for n in sys.argv[1:]:trial(n)
