"""HL-00 • new station frames, articulated landmarks and tissue sections, mm."""
from pathlib import Path
import os,sys,json,time,math
import numpy as np
from scipy.interpolate import PchipInterpolator as P
from scipy.spatial.transform import Rotation
base=Path(__file__).resolve().parents[1];work=Path(os.environ['HLW'])
def save(path,x):path.write_text(json.dumps(x,indent=1,ensure_ascii=False,default=lambda o:o.tolist()),encoding='utf8')
def A(*x):return np.array(x,float)
def length(v):return np.linalg.norm(v,axis=-1)
def unit(x):return x/np.maximum(np.linalg.norm(x,axis=-1,keepdims=True),1e-8)
def S(x,a,b):
 u=np.clip((x-a)/(b-a),0,1)
 return u*u*(3-2*u)
def G(x,w):return np.exp(-(x/w)**2)
def tri(n,m,capped=True):
 a=np.arange(n*m).reshape(n,m);b=np.roll(a,-1,axis=1)
 q=[np.stack(t,2).reshape(-1,3) for t in [(a[:-1],b[:-1],a[1:]),(b[:-1],b[1:],a[1:])]]
 if capped:
  i=np.arange(1,m-1);cap=np.c_[0*i,i+1,i];q.extend([cap,cap[:,::-1]+(n-1)*m])
 return np.vstack(q).astype('i')
def frame(axis):
 z=unit(np.array(axis,float));b=unit(np.cross(z,[1,0,0] if abs(z[0])<.86 else [0,1,0]));return np.stack([np.cross(b,z),b,z])
class Study:
 def __init__(self,k,settings):
  self.k=k;self.f=f=k[0]=='F';self.root=work/k
  self.j={};self.m={};self.tag='';self.p=p=dict(flex=0,rectus=0,armCoat=0,waistCoat=0,left=0,leg=0,trunk=0,shoulder=0,breadth=0,depth=0,basin=0,chest=0,arm=0)
  p.update(settings)
  L=p['leg'];U=p['trunk'];self.H=H=(866 if f else 936)+L;self.J=J=H+(478 if f else 513)+U
  self.I=I=J+(182 if f else 197)
  self.rib=(136 if f else 154)+p['breadth'];self.D=(88 if f else 99)+p['depth'];self.B=(102 if f else 93)+p['basin']
  self.sp=(169 if f else 194)+p['shoulder'];self.t=(1. if f else 1.065)
  self.j.update(root=A(0,7,H),lumbar=A(0,24,H+103),neck=A(0,35,J+23),head=A(0,14,I-60),mouth=A(0,-89,I-(63 if f else 67)),jaw=A(0,-7,I-31))
  for s in [1,-1]:
   t='.L' if s>0 else '.R'
   a=A(s*self.sp,1,J);e=a+A((111 if f else 117)*s,7,-(273 if f else 300)-p['arm']*.54)
   w=e+A((68 if f else 74)*s,-34,-(231 if f else 251)-p['arm']*.46)
   hip=A(s*self.B,1,H)
   knee=A(s*(96 if f else 99),-20,(464 if f else 500)+L*.5)
   ankle=A(s*(105 if f else 112),5,71 if f else 77)
   for n,v in dict(shoulder=a,SC=A(13*s,-64,J+7),AC=a+A(-8*s,-9,26),elbow=e,wrist=w,hip=hip,knee=knee,ankle=ankle,patella=knee+A(0,-34,2)).items():self.j[n+t]=v
 def loft(self,n,l,sections,b=10,space=None,role=1,mod=None,steps=0,count=28):
  key=n+self.tag;assert key not in self.m,key
  M=np.eye(3) if space is None else space
  q=np.array([list(r)+[2.]*(6-len(r)) for r in sections]);q=q[np.argsort(q[:,0])]
  assert min(np.diff(q[:,0]))>1.e-5,key
  h=np.linspace(*q[[0,-1],0],steps or min(74,max(12,len(q)*3)))
  x,y,w,d,p=P(q[:,0],q[:,1:],axis=0)(h).T[:,:,None]
  a=np.arange(count)*(2*np.pi/count);c=np.cos(a);s=np.sin(a)
  radius=((abs(c)/w)**p+(abs(s)/d)**p)**(-1/p)
  if mod:radius+=mod(h[:,None],a)
  v=np.stack([x+radius*c,y+radius*s,h[:,None]+0*radius],axis=-1)@M
  self.m[key]=(l,role,b,M,v.astype('f'))
 def rail(self,n,l,q,width,deep=None,b=12,role=1,axis=None,count=24):
  q=np.asarray(q,float);M=frame(q[-1]-q[0] if axis is None else axis)
  x,y,z=(q@M.T).T
  self.loft(n,l,np.stack(np.broadcast_arrays(z,x,y,width,width if deep is None else deep),1),b,M,role,count=count)
 def belly(self,n,a,c,delta,w,d,blend=16,taper=.2,layer=2,role=1):
  u=A(0,.12,.29,.52,.73,.9,1);v=A(taper,.54,.89,1,.81,.44,taper*.86)
  q=np.outer(1-u,a)+np.outer(u,c)+np.outer(np.sin(u*np.pi),delta)
  self.rail(n,layer,q,v*w,d*v,blend,role,axis=np.array(c)-a)
 def bulb(self,n,l,at,r,b=9,role=1,count=24):
  x,y,z=at;i,j,k=r
  self.loft(n,l,[(z+k*np.sin(u),x,y,i*np.cos(u),j*np.cos(u)) for u in np.linspace(-1.55,1.55,13)],b,role=role,count=count,steps=21)
 def write(self):
  d=self.root;d.mkdir(parents=True,exist_ok=True)
  save(d/'guide.json',dict(id=self.k,params=self.p,joints=self.j,profile=getattr(self,'profile',{}),parts={n:obj[:4] for n,obj in self.m.items()}))
  np.savez(d/'internal.npz',**{n:obj[-1] for n,obj in self.m.items()})
def load(k):
 d=work/k;a=json.loads((d/'guide.json').read_text());r=Study(k,a['params'])
 r.j={n:np.array(x) for n,x in a['joints'].items()};r.profile=a['profile']
 with np.load(d/'internal.npz') as g:r.m={n:(l,h,b,np.array(M),g[n]) for n,(l,h,b,M) in a['parts'].items()}
 return r
