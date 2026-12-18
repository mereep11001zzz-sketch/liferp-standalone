"""A volume has N closed radial rings and two caps. Sample those same vertices after edits."""
from pathlib import Path
import ctypes as ct,os,json,time,sys
import numpy as np
w=Path(os.environ['HLW']);out=Path(os.environ['HL13'])
def vec(*a):return np.array(a,dtype=float)
def unit(v):return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-10)
def sat(t):return np.clip(t,0,1)
def S(x,a=0,b=1):
 t=sat((x-a)/(b-a));return t*t*(3-2*t)
def G(x,r):return np.exp(-(x/r)**2)
def axes(direction):
 d=unit(direction);n=vec(0,1,0) if abs(d[1])<.94 else vec(0,0,1)
 x=unit(np.cross(n,d));return np.array([x,np.cross(d,x),d])
def write(path,x):Path(path).write_text(json.dumps(x,indent=1,ensure_ascii=False,default=lambda a:a.tolist()),encoding='utf8')
def read(p):return json.loads(Path(p).read_text(encoding='utf8'))
def rings(n,m):
 ids=np.arange(n*m).reshape(n,m)
 return [list(map(int,f)) for f in np.stack([ids[:-1],np.roll(ids[:-1],-1,1),np.roll(ids[1:],-1,1),ids[1:]],-1).reshape(-1,4)]+[ids[0,::-1].tolist(),ids[-1].tolist()]
class Model:
 def __init__(self,sex,**kw):
  self.sex=sex;self.f=sex=='F';self.items={};self.j={};self.par=kw
 def add(self,k,name,basis,v,blend,coat=1.65,op=0):
  assert name not in self.items,name
  self.items[name]=dict(layer=k,axes=basis,v=np.round(v,4),blend=blend,coat=coat,op=op)
 def loft(self,k,name,rows,blend=15,coat=1.65,op=0,basis=np.eye(3),m=88,detail=None):
  # rows = axial station, u,v of centre, half spans U,V[, superellipse exponent]
  from scipy.interpolate import PchipInterpolator
  r=np.array([list(row)+([2] if len(row)==5 else []) for row in rows])
  h=r[:,0];assert (np.diff(h)>0).all(),name
  u=np.unique(np.r_[np.linspace(h[0],h[-1],min(100,max(28,5*len(r)))),h].round(5))
  C,D,A,B,p=PchipInterpolator(h,r[:,1:])(u).T[:,:,None]
  t=np.arange(m)*(2*np.pi/m)
  rad=((abs(np.cos(t))/A)**p+(abs(np.sin(t))/B)**p)**(-1/p)
  if detail is not None:rad+=detail(u[:,None],t)
  v=np.stack([C+rad*np.cos(t),D+rad*np.sin(t),np.broadcast_to(u[:,None],rad.shape)],-1)@basis
  self.add(k,name,basis,v,blend,coat,op)
 def spindle(self,k,name,start,end,ru,rv=None,blend=11,profile=None,shift=(0,0),coat=1.65,op=0):
  a=np.asarray(start);b=np.asarray(end);mat=axes(b-a);x,y,z=a@mat.T;L=np.linalg.norm(b-a)
  if rv==None:rv=ru
  profile=profile if profile is not None else [(.0,.035),(.022,.28),(.1,.59),(.3,.91),(.5,1.),(.7,.91),(.9,.59),(.978,.28),(1,.035)]
  self.loft(k,name,[(z+q*L,x+shift[0]*4*q*(1-q),y+shift[1]*4*q*(1-q),ru*t,rv*t) for q,t in profile],blend,coat,op,mat,m=56)
 def ball(self,k,name,pos,radii,blend=10,coat=1.65,op=0):
  x,y,z=pos;a,b,h=radii
  self.spindle(k,name,(x,y,z-h),(x,y,z+h),a,b,blend,coat=coat,op=op)
 def save(self,folder):
  folder=Path(folder);folder.mkdir(exist_ok=True,parents=True)
  write(folder/'body.json',dict(sex=self.sex,j=self.j,par=self.par,parts={k:{q:v for q,v in a.items() if q!='v'} for k,a in self.items.items()}))
  np.savez_compressed(folder/'volumes.npz',**{k:a['v'] for k,a in self.items.items()})
def load(folder):
 spec=read(folder/'body.json');r=Model(spec['sex'],**spec['par']);r.items=spec['parts'];r.j=spec['j']
 with np.load(folder/'volumes.npz') as zz:
  for k,a in r.items.items():a['v']=zz[k]
 return r
class Field:
 def __init__(self,coords):
  self.coords=[np.ascontiguousarray(a,'f') for a in coords]
  self.d=np.full(tuple(len(r) for r in coords[::-1]),1000,'f')
  self.c=ct.CDLL(str(Path(__file__).parent/'env13.dll')).loft
  self.c.argtypes=[ct.c_void_p]*7+[ct.c_int]*2+[ct.c_float]*2+[ct.c_int]
  self.c.restype=None
 def sample(self,a):
  M=np.array(a['axes'],'f');v=a['v'];B=a['blend'];th=a['coat']
  if a['op']<0:return
  box=[];vv=v.reshape(-1,3)
  for t,l,h in zip(self.coords,vv.min(0),vv.max(0)):
   box.extend([t.searchsorted(l-B-th-7),t.searchsorted(h+B+th+7)])
   if box[-1]<=box[-2]:return
  box=np.array([*box,*map(len,self.coords[:2])],'i')
  p=v@M.T;n,m,_=p.shape;mid=p.mean(1)
  assert np.all(np.diff(mid[:,2])>0),'Keep the stations in order'
  r=np.linalg.norm(p[:,:,:2]-mid[:,None,:2],axis=-1)
  # resample the radial angles after a local edit
  t=np.arctan2(p[:,:,1]-mid[:,None,1],p[:,:,0]-mid[:,None,0])
  q=np.arange(m)*(2*np.pi/m)
  if abs(np.sin(t-q)).max()>.001:
   r=np.array([np.interp(q,j,k,period=np.pi*2) for j,k in zip(t,r)])
  info=np.ascontiguousarray(np.c_[mid[:,2],mid[:,:2],r.max(1),r],'f')
  self.c(*[x.ctypes.data for x in [self.d,*self.coords,box,M,info]],n,m,B,th,a['op'])
 def extract(self):
  from skimage.measure import marching_cubes
  v,t,_,_=marching_cubes(self.d,0,allow_degenerate=False,gradient_direction='descent')
  v=np.stack([np.interp(j,np.arange(len(grid)),grid) for j,grid in zip(v.T[::-1],self.coords)],-1).astype('f')
  a,b,c=v[t].transpose(1,0,2)
  if (np.cross(b-a,c-a)*a).sum()<0:t=t[:,::-1].copy()
  return v,t
def generate(r,part='chest',step=3):
 if part=='chest':
  h=(1304 if r.f else 1388);z=np.arange(h-467,h+190,step);x=np.arange(-400,401,step);y=np.arange(-225,180,step)
 else:
  from whole import grids
  x,y,z=grids(r,part,step)
 grid=Field([x,y,z])
 for a in r.items.values():grid.sample(a)
 tension(grid,r)
 if part=='adult':
  for i,height in enumerate(z):
   if height>4:break
   np.maximum(grid.d[i],-height,out=grid.d[i])
 if part=='chest':grid.d[[0,-1]]=np.maximum(grid.d[[0,-1]],step)
 return grid.extract()

def tension(grid,r):
 # Only bind tissue junctions. The support radius is in mm; never filter a polygon mesh.
 from scipy.ndimage import gaussian_filter,map_coordinates
 if 'jaw' in r.j:
  import head
  head.facial_seams(grid,r)
 x,y,z=grid.coords;J=r.j['ac.L'][2];F=r.f
 zones=[(J-441,J+105,6.8,370)]
 if 'hip.L' in r.j and z[0]<50:
  h=r.j['hip.L'][2];knee=r.j['knee.L'][2]
  zones += [(h-165,h+202,8,229),(knee-108,knee+144,5.1,207),(20,152,4.5,222)]
 for lo,hi,sigma,width in zones:
  a=np.searchsorted(z,[lo,hi]);b=np.searchsorted(x,[-width,width])
  arr=grid.d[a[0]:a[1],:,b[0]:b[1]]
  sub=z[slice(*a)]
  # Sample the junction on a metric lattice. Changes of detailed sampling
  # density at the cheek, abdomen or fingers must not produce a rib in the skin.
  original=[sub,y,x[slice(*b)]]
  pitch=min(sigma*.5,3.)
  smooth=[np.linspace(q[0],q[-1],int(round(np.ptp(q)/pitch))+1) for q in original]
  def resample(data,old,new):
   coords=[np.interp(q,p,np.arange(len(p))) for q,p in zip(new,old)]
   return map_coordinates(data,np.array(np.meshgrid(*coords,indexing='ij'),dtype='f'),order=1,mode='nearest')
  uniform=resample(np.clip(arr,-32,32),original,smooth)
  interior=gaussian_filter(uniform,sigma/pitch,truncate=2.85)
  region=resample(interior,smooth,original)
  taper=S(sub,lo,lo+54)*S(sub,hi,hi-53)
  dose=S(abs(arr),20,8)*taper[:,None,None]*(.77+.19*F)*S(abs(x[slice(*b)]),width,width-40)[None,None,:]
  arr+=dose*(region-arr)
