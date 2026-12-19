"""LIVS HL00 r17. Independently specified station profiles and attachments. Dimensions mm."""
import numpy as np,os,json,sys,time
from pathlib import Path
from scipy.interpolate import PchipInterpolator as P
from scipy.spatial.transform import Rotation as Rot
out=Path(__file__).resolve().parent.parent
work=Path(os.environ['HLW'])
def a(*q):return np.array(q,float)
def norm(x):return np.linalg.norm(x,axis=-1)
def unit(x):return x/np.maximum(np.linalg.norm(x,axis=-1,keepdims=True),1e-9)
def G(t,w):return np.exp(-(t/w)**2)
def S(t,p=0,q=1):
 t=np.clip((t-p)/(q-p),0.,1.);return t*t*(3-2*t)
def write(path,obj):path.write_text(json.dumps(obj,ensure_ascii=False,indent=1,default=lambda q:q.tolist()),encoding='utf8')
def grid(n,m):
 i=np.arange(n*m).reshape(n,m);j=np.roll(i,-1,axis=1)
 return np.concatenate([np.stack(z,-1).reshape(-1,3) for z in ((i[:-1],j[:-1],i[1:]),(i[1:],j[:-1],j[1:]))])
def closed(n,m):
 q=np.arange(1,m-1);c=np.c_[q*0,q+1,q]
 return np.vstack([grid(n,m),c,c[:,::-1]+m*(n-1)]).astype('i')
def coords(axis):
 z=unit(np.asarray(axis))
 y=unit(np.cross(z,[1,0,0] if abs(z[0])<.85 else [0,1,0]))
 return np.stack([np.cross(y,z),y,z])
class Model:
 def __init__(self,sex,**params):
  self.sex=sex;self.f=sex=='F';self.j={};self.parts={};self.tag=''
  self.c=dict(height=0,leg=0,arm=0,shoulder=0,ribs=0,depth=0,pelvis=0,abs=1,upper=1,quad=1,adipose=1,lower=0,thigh=0,bust=0,local=0,nose=0,inner=0,lid=0,mouth=0)
  self.c.update(params)
  c=self.c;f=self.f
  self.h=(862 if f else 924)+c['leg']
  self.joint=(1354 if f else 1443)+c['height']
  self.eye=(1533 if f else 1645)+c['height']
  self.sp=(159 if f else 187)+c['shoulder']/2
  self.j.update(pelvis=a(0,4,self.h),C7=a(0,46,self.joint+33),sternum=a(0,-66,self.joint))
  for s in [1,-1]:
   t='.L' if s==1 else '.R';sh=a(s*self.sp,0,self.joint)
   e=sh+a(s*(103 if f else 111),13,-(277 if f else 300)-.53*c['arm'])
   hand=e+a(s*(62 if f else 71),-33,-(233 if f else 256)-.47*c['arm'])
   hip=a(s*((99 if f else 88)+c['pelvis']/2),3,self.h)
   knee=a(s*((93 if f else 96)+c['pelvis']*.16),-15,(463 if f else 501)+.49*c['leg'])
   foot=a(s*(104 if f else 110),4,72 if f else 76)
   for n,v in zip(['shoulder','elbow','wrist','hip','knee','ankle'],[sh,e,hand,hip,knee,foot]):self.j[n+t]=v
 def form(self,layer,name,rows,b=10,p=0,frame=np.eye(3),op=1,detail=None,N=36,L=0):
  name+=self.tag;assert name not in self.parts,name
  q=np.array([list(x)+[2.]*(6-len(x)) for x in rows])
  q=q[np.argsort(q[:,0])]
  z=q[:,0];assert min(np.diff(z))>0,name
  h=np.linspace(z[0],z[-1],L or min(90,max(15,len(q)*4)))
  x,y,u,v,e=P(z,q[:,1:],axis=0)(h).T[:,:,None]
  theta=np.arange(N)*2*np.pi/N;X=np.cos(theta);Y=np.sin(theta)
  radius=((abs(X)/u)**e+(abs(Y)/v)**e)**(-1/e)
  if detail is not None:radius+=detail(h[:,None],theta)
  verts=np.stack([x+radius*X,y+radius*Y,np.broadcast_to(h[:,None],radius.shape)],-1)@frame
  self.parts[name]=dict(layer=layer,frame=frame,b=b,p=p,op=op,v=verts.astype('f'))
 def arc(self,k,n,points,r,d=None,b=9,p=0,op=1,axis=None,N=28):
  q=np.asarray(points);M=coords(q[-1]-q[0] if axis is None else axis)
  x,y,z=(q@M.T).T
  if d is None:d=r
  self.form(k,n,np.c_[z,x,y,np.broadcast_to(r,z.shape),np.broadcast_to(d,z.shape)],b,p,M,op,N=N)
 def oval(self,k,n,c,r,b=8,p=0,op=1,N=32):
  x,y,z=c;u,v,h=r
  self.form(k,n,[(z+np.sin(t)*h,x,y,u*np.cos(t),v*np.cos(t)) for t in np.linspace(-1.56,1.56,14)],b,p,op=op,N=N)
 def bundle(self,n,start,end,width,deep,shift=(0,0,0),b=14,taper=.17,op=1):
  x=np.array(start);y=np.array(end);u=np.array([0,.11,.32,.53,.76,.92,1])
  thick=np.array([taper,.49,.87,1,.79,.45,taper])
  q=(1-u[:,None])*x+u[:,None]*y+np.sin(np.pi*u[:,None])*np.asarray(shift)
  self.arc(2,n,q,thick*width,thick*deep,b,op=op,axis=y-x)
 def persist(self,d):
  d.mkdir(exist_ok=True,parents=True)
  write(d/'parts.json',dict(sex=self.sex,profile=self.profile,inputs=self.c,joints=self.j,parts={n:{k:y for k,y in x.items() if k!='v'} for n,x in self.parts.items()}))
  np.savez(d/'solid.npz',**{n:x['v'] for n,x in self.parts.items()})
def load(d):
 j=json.loads((d/'parts.json').read_text());r=Model(j['sex'],**j['inputs']);r.j={n:np.array(v) for n,v in j['joints'].items()};r.parts=j['parts'];r.profile=j.get('profile',{})
 with np.load(d/'solid.npz') as z:
  for n,x in r.parts.items():x['v']=z[n]
 return r
