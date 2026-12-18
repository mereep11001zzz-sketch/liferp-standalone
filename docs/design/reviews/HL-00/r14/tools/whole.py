from torso import *
from head import face
from lower import lower
from hands import hands
def body(sex,**kw):
 r=chest(sex,**kw);face(r);lower(r);hands(r)
 return r
def grids(r,part,step):
 H=r.j['eye.L'][2];a=r.j['wrist.L'][2]
 def seq(v):
  return np.concatenate([np.linspace(u[0],b[0],round((b[0]-u[0])/u[1]),endpoint=False) for u,b in zip(v,v[1:])])
 if part=='head':
  return np.arange(-115,116,step),np.arange(-144,145,step),seq([(-155,step),(-69,.46),(-54,step),(153,)])+H
 d=step
 # Fixed local sampling steps inside finger gaps, eyelids and aperture.
 x=seq([(0,min(1.26,d*.52)),(84,d),(232,min(d,2.18)),(448,)])
 y=seq([(-258,2.5),(-137,min(d,1.25)),(-64,min(2.45,d)),(75,d),(213,)])
 # Keep a sample inside the posterior ocular clearance, independent of person.
 for tag in ['.L','.R']:
  lo=r.items['Globe'+tag]['v'][:,:,1].max()
  hi=r.items['Orbit clearance'+tag]['v'][:,:,1].max()
  i=np.searchsorted(y,lo,side='right')
  if 0<i<len(y) and lo<hi<=y[i]:y=np.insert(y,i,.5*(y[i-1]+y[i]))
 z=seq([(-12,1.9),(38,2.4),(105,d),(a-207,2.32),(a+35,d),(H-115,1.52),(H-70,.46),(H-53,1.26),(H-13,.63),(H+13,1.4),(H+35,2.),(H+155,)])
 return np.r_[-x[:0:-1],x],y,z
