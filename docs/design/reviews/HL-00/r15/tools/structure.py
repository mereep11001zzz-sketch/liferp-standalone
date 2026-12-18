"""HL-00. Coordinates in mm. Closed station sweeps and paired curved layers."""
import os,sys,json,numpy as np
from pathlib import Path
from scipy.interpolate import PchipInterpolator as P
from scipy.spatial.transform import Rotation
out=Path(__file__).resolve().parent.parent
w=Path(os.environ['HLW'])
V=lambda *a:np.array(a,float)
def unit(x):return x/np.maximum(1e-8,np.linalg.norm(x,axis=-1,keepdims=True))
def G(x,r):return np.exp(-(x/r)**2)
def smooth(x):
 t=np.clip(x,0,1);return t*t*(3-2*t)
def rot(axis,a):return Rotation.from_euler(axis,a,degrees=True).as_matrix()
def align(a,b):
 a,b=unit(a),unit(b);c=np.cross(a,b)
 return Rotation.from_rotvec(unit(c)*np.arctan2(np.linalg.norm(c),a@b)).as_matrix()
def grid(i,j,wrap=False):
 x=np.arange(i*j).reshape(i,j);a=x[:-1];b=x[1:]
 if wrap:a=np.c_[a,a[:,0]];b=np.c_[b,b[:,0]]
 return np.stack([a[:,:-1],a[:,1:],b[:,1:],b[:,:-1]],axis=-1).reshape(-1,4)
def tris(t):return np.vstack([t[:,[0,1,2]],t[:,[0,2,3]]])
def faces(h,n):
 u=np.arange(1,n-1);a=np.c_[0*u,u+1,u]
 return np.vstack([tris(grid(h,n,True)),a,a[:,::-1]+(h-1)*n])
def volume(v,t):
 p,q,r=v.astype(float)[t].transpose(1,0,2);return np.sum(p*np.cross(q,r))/6
class Body:
 def __init__(self,sex,frame=1,**params):
  self.p=params;self.s=sex;self.f=f=sex=='F';self.frame=frame;self.d={};self.suffix=''
  self.cfg=json.loads((out/'data'/(sex+'.json')).read_text());self.j={k:np.array(x) for k,x in self.cfg['j'].items()};self.trace={}
  self.h=self.j['root'][2];self.J=self.j['ac.L'][2];self.H=self.j['eye.L'][2]
 def add(self,layer,name,v,t):
  v=v.reshape(-1,3);n=name+self.suffix
  assert n not in self.d and np.isfinite(v).all(),n
  if volume(v,t)<0:t=t[:,::-1]
  self.d[n]=(layer,v.astype('f'),t.astype('i'))
 def tube(self,k,n,pts,r,b=None,axis=(1,0,0),steps=17,m=16):
  a=np.asarray(pts);s=np.linspace(0,1,len(a));u=np.linspace(0,1,steps)
  fn=P(s,a);p=fn(u);d=unit(fn(u,1))
  x=unit(np.cross(axis,d));y=unit(np.cross(d,x))
  def rad(r):return P(s,np.broadcast_to(r,s.shape))(u)[:,None,None]
  q=np.arange(m)[None,:,None]*2*np.pi/m
  self.add(k,n,p[:,None,:]+y[:,None,:]*np.cos(q)*rad(r)-x[:,None,:]*np.sin(q)*rad(r if b is None else b),faces(steps,m))
 def blob(self,k,n,a,r):
  x,y,z=a;i,j,h=r;t=np.linspace(-1.55,1.55,15)
  self.tube(k,n,[(x,y,z+h*np.sin(b)) for b in t],i*np.cos(t),j*np.cos(t),steps=15,m=24)
 def sheet(self,k,n,a,b):
  l,m,_=a.shape;q=l*m
  bd=np.arange(q).reshape(l,m)
  loop=np.r_[bd[0,:-1],bd[:-1,-1],bd[-1,:0:-1],bd[:0:-1,0]];u=np.roll(loop,-1)
  face=tris(grid(l,m))
  t=np.vstack([face,face[:,::-1]+q,tris(np.c_[u,loop,loop+q,u+q])])
  self.add(k,n,np.stack([a,b]),t)
 def save(self,k):
  d=w/k;d.mkdir(parents=True,exist_ok=True)
  v=[];t=[];table={};start=end=0
  for name,(layer,a,b) in self.d.items():
   table[name]=[layer,start,len(a),end,len(b)];v.append(a);t.append(b+start);start+=len(a);end+=len(b)
  np.savez(d/(str(self.frame)+'.npz'),vertices=np.vstack(v),triangles=np.vstack(t),spec=json.dumps(table),meta=json.dumps(dict(params=self.p,anchors=self.j,trace=self.trace),default=lambda a:a.tolist()))
def read(k,f=1):
 with np.load(w/k/(str(f)+'.npz')) as z:
  v=z['vertices'];t=z['triangles'];return {n:(a,v[b:b+c],t[d:d+e]-b) for n,(a,b,c,d,e) in json.loads(str(z['spec'])).items()},json.loads(str(z['meta']))
def spines(r):
 f=r.f;j=r.J;h=r.h
 # discrete vertebral bodies, canal and posterior processes
 levels=np.r_[np.linspace(h+103,j-305,5),np.linspace(j-278,j+2,12),np.linspace(j+23,r.H-53,7)]
 for i,z in enumerate(levels):
  y=np.interp(z,[h,j-285,j-138,j+12,r.H-30],[38,41,67-7*f,44,21])
  radius=22-i*.48
  r.tube(1,'Centrum%02d'%i,[(0,y,z-8),(0,y,z),(0,y,z+8)],[radius,radius*.93,radius],radius*.79,steps=5)
  if i:
   r.tube(2,'Disc%02d'%i,[(0,lastY,lastZ+8),(0,y,z-8)],radius*.92,radius*.72,steps=4)
  lastY,lastZ=y,z
  r.tube(1,'Process%02d'%i,[(0,y+9,z),(0,y+24,z+2),(0,y+39-i*.48,z-9)],[9,14,3],[8,7,3],steps=7)
 r.tube(1,'Sternum',[(0,-63,j-8),(0,-74,j-44),(0,-84+6*f,j-132),(0,-80+7*f,j-180)],[18,13,15,4],[7,8,6,3])
 for s in (1,-1):
  r.suffix='.L' if s==1 else '.R'
  for i in range(12):
   W=[68,89,108,123,132,139,143,145,143,138,130,112][i]*(.9 if f else 1)
   z=j-4-23*i
   Y=[57,70,77,80,86,89,91,92,90,87,82,72][i]-(6 if f else 0)
   lim=[2.45,2.62,2.65,2.65,2.63,2.58,2.5,2.32,2.18,2.05,1.72,1.38][i]
   u=np.linspace(.35,lim,14);drop=46+4.4*i
   ribs=np.stack([s*W*np.sin(u),8+Y*np.cos(u),z-drop*((u-.35)/2.5)**1.23],1)
   ribs=np.vstack([[s*10,np.interp(z,[j-285,j-138,j+12],[41,67-7*f,44]),z],ribs])
   r.tube(1,'Rib %02d'%(i+1),ribs,6.3 if i<10 else 5,3.9,axis=[0,0,1],steps=34)
   if i<10:
    p=ribs[-1];e=V(s*(12+max(0,i-6)*21),-68-min(15,i*4)+6*f+max(0,i-6)*3,j-23-i*22)
    r.tube(2,'Costal cartilage %02d'%(i+1),[p,(p+e)/2+V(s*3,-6,-7),e],5.8,4.1,axis=[0,0,1],steps=10)
 r.suffix=''
