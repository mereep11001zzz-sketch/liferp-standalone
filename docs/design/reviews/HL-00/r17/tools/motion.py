from apertures import *
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import spsolve
from scipy.sparse.csgraph import connected_components
def align(x,y):
 q=unit(x);p=unit(y);d=np.cross(q,p)
 return unit(d)*np.arctan2(norm(d),q@p)
def spin(p,origin,rv,w=1):
 if np.isscalar(w):return Rot.from_rotvec(rv*w).apply(p-origin)+origin
 return Rot.from_rotvec(w[:,None]*rv).apply(p-origin)+origin
def support_zone(v,t,sh):
 # Connected forearm membership is propagated towards the axilla on the triangulation.
 x,y,z=v.T;side=1 if sh[0]>0 else -1
 h=sh[2]-z;u=x*side-abs(sh[0])
 low=h>198
 e=t[low[t].all(1)]
 _,label=connected_components(coo_matrix((np.ones(e.size),(e.ravel(),np.roll(e,1,1).ravel())),shape=(len(v),len(v))),directed=False)
 chosen=label[np.argmin(norm(v-(sh+a(side*142,-21,-541))))]
 arm=label==chosen
 assert arm.sum()<len(v)*.23 and arm.sum()>len(v)*.025
 immobile=(u<-114)|(h<-95)
 fixed=immobile|low
 ring=np.where(~fixed)[0];w=arm.astype(float)
 edge=t[(~fixed[t]).any(1)]
 ij=np.stack([edge.ravel(),np.roll(edge,1,1).ravel()],1)
 i,j=np.unique(np.sort(ij,axis=1),axis=0).T
 wt=1/np.maximum(norm(v[i]-v[j]),.6)
 g=coo_matrix((np.tile(wt,2),(np.r_[i,j],np.r_[j,i])),shape=(len(v),len(v))).tocsr()
 lap=diags(g.sum(axis=1).A1)-g
 hint=S(u,-94+S(h,0,185)*77,63-S(h,0,185)*43)*S(h,-90,-21)
 k=.0018
 w[ring]=spsolve(lap[ring][:,ring]+diags(np.full(len(ring),k)),k*hint[ring]-lap[ring]@w)
 return np.clip(w,0,1)
class Rig:
 def __init__(self,key):
  self.k=key;d=self.d=work/key
  self.r=r=load(d);mesh=np.load(d/'rest.npz');self.v=mesh['v'];self.t=mesh['t']
  self.p=json.loads((d/'boundaries.json').read_text())
  self.h=r.h;self.j=r.j;self.eye=r.eye
  i=self.t.ravel();j=np.roll(self.t,1,1).ravel()
  self.B=coo_matrix((np.ones(len(i)),(i,j)),shape=(len(v:=self.v),len(v))).tocsr()
  self.B=diags(1/np.maximum(self.B.sum(1).A1,1))@self.B
  self.sleeve={}
  for side in ['.L','.R']:self.sleeve[side]=support_zone(self.v,self.t,self.j['shoulder'+side])
 def face(self,smile,blink,jaw):
  r=self.r;v=self.v;u=v.copy();m=(v[:,2]>self.eye-166)&(v[:,2]<self.eye+57)&(v[:,1]<35)
  q=v[m].astype(float);x,y,z=q.T;z=z-self.eye;X,Y,_=self.j['eye.L'];w=self.j['mouth'][2]-self.eye
  mand=S(-z,-w-10,-w+18)*S(z,-162,-100)*S(y,18,-43)
  q=spin(q,self.j['jaw'],a(.171*jaw,0,0),mand)
  cheek=G(abs(x)-39,18)*G(z+29,19)*S(-y,40,78)
  corner=G(abs(x)-24,13)*G(z-w,15)*S(-y,50,75)
  q[:,2]+=smile*(cheek*3.6+corner*4.6)
  q[:,0]+=smile*np.sign(x)*2.1*corner;q[:,1]-=smile*2.4*cheek
  u[m]=q
  for n,p in self.p.items():
   i=p['offset'];a0=patch(p,Y,n=='mouth',blink,smile,jaw)
   w0=S(np.repeat(np.linspace(.1,1,10),80),.63,.1)
   if n=='mouth':
    x,y,z=v[i:i+80].T
    h=S(self.eye-z,self.eye-self.j['mouth'][2]-10,self.eye-self.j['mouth'][2]+18)
    edge=spin(v[i:i+80],self.j['jaw'],a(jaw*.171,0,0),h)-v[i:i+80]
    a0+=np.tile(edge,(10,1))*np.repeat(np.linspace(.9,0,10),80)[:,None]
    w0*=0
    a0+=np.repeat(np.linspace(.9,0,10),80)[:,None]*(u[i:i+800]-v[i:i+800]-np.tile(edge,(10,1)))
   a0+=w0[:,None]*(u[i:i+800]-v[i:i+800])
   u[i:i+800]=a0
  # Diffuse displacement across the infraorbital insertion, never blur the lid edge.
  if smile:
   a0=v[:,0];z0=v[:,2];w=G(abs(a0)-33,22)*G(self.eye-z0-13,8)*S(-v[:,1],60,77)
   w[min(x['offset'] for x in self.p.values()):]=0
   for _ in range(6):u+=.8*smile*w[:,None]*(self.B@u-u)
  return u
 def lift(self,amp):
  from sling import raise_arm
  return raise_arm(self,amp,2)
 def legacy(self,amp):
  v=self.v;out=v.copy();record={}
  for s,t in [(1,'.L'),(-1,'.R')]:
   a0,e,w,sc,end=[self.j[n+t] for n in ['shoulder','elbow','wrist','SC','AC']]
   ang=np.radians(108 if self.r.f else 111);b=.54
   axis=a(s*np.sin(ang)*np.cos(b),-np.sin(ang)*np.sin(b),-np.cos(ang))
   rv=align(e-a0,axis)*amp
   # The shared AC point follows the rigid clavicle. The blade moves relative to that joint.
   ac=spin(end,sc,a(-.03,-s*.21,s*.075),amp)
   pivot=spin(a0,end,a(-.135,-s*.39,-s*.04),amp)+ac-end
   shift=pivot-a0;v1=self.sleeve[t]
   ids=v1>.0005;k=v1[ids]
   out[ids]+=spin(v[ids],a0,rv,k)-v[ids]+k[:,None]*shift
   x,y,z=v.T
   guide=G((x*s-end[0]*s+30),85)*G(z-end[2],76)*(1-v1)*S(x*s,18,102)
   out+=guide[:,None]*(ac-end)
   record[t]=np.array([pivot,spin(e,a0,rv)+shift,spin(w,a0,rv)+shift,sc,ac])
  k=sum(self.sleeve.values());alpha=(S(k,.01,.26)*S(k,.995,.78)*amp*.62)[:,None]
  for _ in range(16):out+=alpha*(self.B@out-out)
  return out,record
 def fold(self,amp,sit):
  v=self.v;root=self.j['pelvis'];x,y,z=v.T
  hipshift=a(0,177 if sit else 116,(getattr(self,'seatz',533) if sit else self.h-205)-self.h)*amp
  tilt=np.deg2rad((9 if sit else 28)*amp+(24 if sit else 8)*np.sin(amp*np.pi))
  result=spin(v,root,a(tilt,0,0))+hipshift;record={}
  for s,t in [(1,'.L'),(-1,'.R')]:
   A,B,C=[self.j[n+t] for n in ['hip','knee','ankle']]
   H=A+hipshift;vec=C-H;dist=norm(vec);ex=unit(vec);L=norm(B-A);l=norm(C-B)
   b=(L*L-l*l+dist**2)/(2*dist)
   aux=B-A-unit(C-A)*((B-A)@unit(C-A))+a(s*13*amp,-124*amp,0)
   K=H+b*ex+np.sqrt(max(0,L**2-b**2))*unit(aux-(aux@ex)*ex)
   thigh=align(B-A,K-H);shin=align(C-B,C-K)
   ids=(s*x>=0)&(z<self.h+156)&(self.sleeve[t]<.5)
   P=v[ids];xx,yy,zz=P.T
   alpha=S(zz-self.h,96,-149)
   thighpose=Rot.from_rotvec(alpha[:,None]*thigh+(1-alpha)[:,None]*a(tilt,0,0)).apply(P-A)+H
   width=97+61*S(yy,0,51)*amp
   hinge=S(zz-B[2],width,-width)
   knee=Rot.from_rotvec((1-hinge)[:,None]*thigh+hinge[:,None]*shin).apply(P-B)+K
   knee[:,1]+=amp*3.8*G(zz-B[2],58)*S(yy,0,42)
   ankle=spin(P,C,shin,S(zz,36,C[2]+96))
   below=S(zz,B[2]+185,B[2]+86)[:,None];feet=S(zz,227,129)[:,None]
   result[ids]=(thighpose*(1-below)+knee*below)*(1-feet)+ankle*feet
   result[ids,0]=xx+(result[ids,0]-xx)*S(abs(xx),0,62)
   record[t]=np.stack([H,K,C])
  return result,record
 def hand(self,x,mode):
  v=self.v;u=v.copy()
  for s,t in [(1,'.L'),(-1,'.R')]:
   W=self.j['wrist'+t];M=coords([.155*s,-.02,-1]);U=M[2];V=-s*M[0];Y=-M[1];axis=unit(np.cross(U,V))
   ids=np.where((v[:,0]*s>abs(W[0])-69)&(v[:,2]<W[2]+8))[0];q=v[ids];L=(q-W)@U
   sets=[[self.j['digit%d.%d'%(i,j)+t] for j in range(4)] for i in range(4)]
   thumb=[self.j['thumb'+str(i)+t] for i in range(4)];sets.append(thumb)
   def dist(b):
    return np.min([norm(q-p-np.clip(((q-p)@(h-p))/norm(h-p)**2,0,1)[:,None]*(h-p)) for p,h in zip(b,b[1:])],0)
   closest=np.argmin([dist(b) for b in sets],0)
   for i,b in enumerate(sets):
    ii=closest==i;verts=q[ii].copy();depth=L[ii]
    if i!=4:
     angle=([-16,-8,-4] if mode=='spread' else [42+i*2,48,25]) if mode!='pinch' else ([28,33,18] if i==0 else [12,14,7])
     for j in [2,1,0]:
      base=(b[j]-W)@U
      verts=spin(verts,b[j],axis*x*np.radians(angle[j]),S(depth,base-(9 if j else 16),base+6))
    else:
     target=(sets[0][3]+U*(-22)+V*35) if mode=='pinch' else (sets[2][1]+V*42-U*22 if mode=='fist' else b[3]-Y*14)
     rv=align(b[3]-b[0],target-b[0])
     verts=spin(verts,b[0],rv*x,S(depth,22,72)*S((verts-W)@Y,-7,-38))
    u[ids[ii]]=verts
   # Extend palm displacement along the web, preserve distal trajectories.
   blend=.78*S(L,10,50)*S(L,125,64)
   for _ in range(21):
    u[ids]+=blend[:,None]*((self.B@u)[ids]-u[ids])
  return u
def pose(rig,mode,u):
 if mode=='arm':return rig.lift(u)
 if mode in ('chair','squat'):return rig.fold(u,mode=='chair')
 if mode=='face':return rig.face(*u),{}
 return rig.hand(u,mode),{}
def test(k):
 rig=Rig(k)
 for n,val in [('arm',1),('squat',1),('chair',1),('pinch',1),('fist',1),('face',[1,0,0]),('blink',[0,1,0]),('jaw',[0,0,1])]:
  face=isinstance(val,list)
  v,mark=pose(rig,'face' if face else n,val)
  extra=extras(rig.r,val[2] if face else 0)
  if n in ['chair','squat']:
   amount=(9 if n=='chair' else 28)
   extra['v1']=spin(extra['v1'],rig.j['pelvis'],a(np.radians(amount),0,0))+mark['.L'][0]-rig.j['hip.L']
  np.savez(rig.d/(n+'.npz'),v=v,t=rig.t,**extra)
if __name__=='__main__':
 for k in sys.argv[1:]:test(k)
