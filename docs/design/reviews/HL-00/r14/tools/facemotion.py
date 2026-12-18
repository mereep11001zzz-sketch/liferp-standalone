"""Facial constraints in local coordinates. Globe islands stay rigid."""
from head import *
def rotate(q,t):
 x,y,z=q.T
 return np.stack([x,y*np.cos(t)-z*np.sin(t),y*np.sin(t)+z*np.cos(t)],axis=1)
def oral(r,amount=0):
 o=np.array(r.j['jaw']);A=[];B=[];base=0
 for name,data in r.items.items():
  if data['layer']!='oral':continue
  n,m,_=data['v'].shape
  a=data['v'].reshape(-1,3)
  if not name.startswith('Upper'):a=rotate(a-o,.189*amount)+o
  A.append(a)
  idx=np.arange(n*m,dtype='i').reshape(n,m)+base
  i,j,k,l=idx[:-1],np.roll(idx[:-1],-1,1),idx[1:],np.roll(idx[1:],-1,1)
  B.extend([np.stack(t,-1).reshape(-1,3) for t in [(i,j,k),(j,l,k)]])
  for end in [idx[0,::-1],idx[-1]]:B.append(np.stack([np.full(m-2,end[0]),end[1:-1],end[2:]],axis=1))
  base+=len(a)
 return np.vstack(A),np.vstack(B)
def expression(r,smile=0,jaw=0,blink=0):
 v=r.v.copy()
 if smile+jaw+blink==0:return v
 C=cfg(r);H,X,Y,L,W,Z=[C[x] for x in ('H','X','Y','slope','half','Z')]
 ids=(v[:,2]>H-142)&(v[:,2]<H+53)&(v[:,1]<22)
 q=v[ids].astype(float)
 x=np.abs(q[:,0]);y=q[:,1].copy();z=q[:,2]-H
 dx=x-X;eyeRadius=np.sqrt(dx*dx+z*z+(y-Y)**2)
 globe=eyeRadius<13.26
 orb=G(dx,19)*G(z+6,11)*S(Y-y,-2,9)
 cheek=G(x-36,23)*G(z+26,17)*S(-y,46,75)*S(-z,3,22)
 corner=G(x-W+1,12.5)*G(z-Z,12.5)*S(-y,55,86)
 if blink:
  # Work in a flattened lid chart and restore corneal curvature afterwards.
  h=z-L*dx
  sag=lambda t:np.minimum(t*t/19,.98*abs(t))
  d=Y-y+sag(h)
  seam=-1.29+.0015*dx*dx
  a=S(abs(dx),24,12.)*S(d,0,10)*S(abs(h),15,6)*blink*.978
  move=(seam-h)*a
  q[:,1]=y+sag(h+move)-sag(h)
  q[:,2]+=move
  moved=q[:,2]-H
  cheek=G(x-36,23)*G(moved+26,17)*S(-q[:,1],46,75)*S(-moved,3,22)
  orb=G(dx,19)*G(moved+6,11)*S(Y-q[:,1],-2,9)
 if smile:
  q[:,0]+=np.sign(q[:,0])*(4.2*corner+1.1*cheek)*smile
  q[:,1]+=smile*(2.8*corner-2.7*cheek)
  q[:,2]+=smile*(5.9*corner+2.9*cheek+1.4*orb*(1-blink))
 if jaw:
  # The upper lip stays attached to the maxilla while the commissure has shared support.
  o=np.array(r.j['jaw']);u=x/(W-1)
  line=z-Z-1.28*u*u+.44*G(u-.47,.2)
  size=1.42+5.7*S(x,9,W+1)+3.5*S(y,-97,-81)
  a=S(line,size,-size)*S(-y,-9,45)*S(-z,138,100)
  w=S(x,W-7,W+9)*G(z-Z,19)
  a=(1-w)*a+w*.43*S(-y,8,61)
  q=rotate(q-o,.189*jaw*a)+o
 q[globe]=v[ids][globe]
 v[ids]=q
 return v
