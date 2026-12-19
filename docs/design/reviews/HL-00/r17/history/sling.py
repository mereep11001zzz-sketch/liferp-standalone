"""Slide anterior and posterior axillary folds on different paths using rest surface distances."""
import numpy as np
from forms import *
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
def distances(v,t,w,side,r):
 x,y,z=v.T;x=x*side;h=r.joint-z
 ids=(x>r.sp-140)&(h>-104)&(h<240)
 sub=np.flatnonzero(ids);e=t[ids[t].all(1)];e=np.searchsorted(sub,e)
 i,j=np.unique(np.sort(np.stack([e.ravel(),e[:,[1,2,0]].ravel()],1),1),axis=0).T
 space=coo_matrix((norm(v[sub[i]]-v[sub[j]]),(i,j)),shape=(len(sub),)*2).tocsr()
 def geo(mask):return dijkstra(space,directed=False,indices=np.flatnonzero(mask[sub]),min_only=True,limit=650)
 da=geo((h>207)&(w>.99));dt=geo((h>207)&(w<.01))
 return sub,da,dt
def raise_arm(rig,amp,n=1):
 from motion import spin,align
 v=rig.v;out=v.copy();record={}
 if not hasattr(rig,'geo'):rig.geo={}
 for s,t in [(1,'.L'),(-1,'.R')]:
  a0,e,w,sc,end=[rig.j[k+t] for k in ['shoulder','elbow','wrist','SC','AC']]
  ang=np.radians(108 if rig.r.f else 111);b=.54
  axis=a(s*np.sin(ang)*np.cos(b),-np.sin(ang)*np.sin(b),-np.cos(ang))
  rv=align(e-a0,axis)*amp
  ac=spin(end,sc,a(-.03,-s*.21,s*.075),amp)
  pivot=spin(a0,end,a(-.135,-s*.39,-s*.04),amp)+ac-end
  shift=pivot-a0;v1=rig.sleeve[t]
  record[t]=np.array([pivot,spin(e,a0,rv)+shift,spin(w,a0,rv)+shift,sc,ac])
  if s not in rig.geo:rig.geo[s]=distances(v,rig.t,v1,s,rig.r)
  sub,da,dt=rig.geo[s]
  xa,y,h=v[sub].T;h=rig.r.joint-h;x=xa*s;lat=x-rig.r.sp
  q=v1.copy()
  # Travel of the anterior axillary fold concentrates nearer the humeral insertion.
  front=S(-y,1,52);rear=S(y,9,74)
  diff=(dt-da)*.5
  chord=(lat-.29*h+14)
  underside=S(h,10,86)*S(chord,35,-32)
  ratio=S(diff-10-13*front+rear*7,-70,102)
  dorsal=S(lat,-101,62)*S(h,-99,16)
  k=S(h,-3,112)
  f=(ratio*k+(1-k)*dorsal)
  f=f*(1-underside)+S(diff-17-12*front+rear*6,-71,82)*underside
  f= f*S(lat,-135,-67)
  q[sub]=f+(q[sub]-f)*S(h,157,207)
  ids=np.where(q>1.e-6)[0];m=q[ids,None]
  # Linear sliding for the underside keeps the axillary floor at the cage.
  mv=spin(v[ids],a0,rv)+shift-v[ids]
  arc=spin(v[ids],a0,rv,m[:,0])+m*shift-v[ids]
  px,py,pz=v[ids].T
  flat=S(rig.r.joint-pz,0,90)*S(px*s-rig.r.sp-.3*(rig.r.joint-pz),43,-31)
  lin=(.25+.75*flat if n==1 else .57+.43*flat)[:,None]
  out[ids]+=arc*(1-lin)+lin*mv*m
  guide=G(lat+25,82)*G(h+21,76)*(1-q[sub])*S(x,24,105)
  out[sub]+=guide[:,None]*(ac-end)
  if n:
   slide=(S(h,-4,87)*S(h,215,142)*S(lat,99,-11)*S(lat,-118,-37))*np.sin(amp*1.41)
   # Roll the inferior margin towards the glenoid as the humeral head travels.
   load=G(diff-6,70)*slide
   out[sub,2]+=load*(18-6*front-11*rear)*(1 if n==1 else 1.56)
   out[sub,0]-=s*load*(8+3*front+2*rear)
   out[sub,1]+=slide*(10*front-6*rear)*G(diff,69)
 return out,record
if __name__=='__main__':
 from motion import Rig,extras
 from shoot import add,save
 for k in sys.argv[1:]:
  r=Rig(k);e=extras(r.r)
  for m in range(3):
   for t in [.5,1.]:
    v,_=r.lift(t) if not m else raise_arm(r,t,m)
    name='lift%d%d'%(m,2*t)
    np.savez(r.d/(name+'.npz'),v=v,t=r.t,**e)
  add(k+'-sling',[(k,'lift%d2'%i,yaw) for yaw in [0,46,164] for i in [0,1,2]],800,626,r.r.joint-98,408)
  add(k+'-up',[(k,'lift%d1'%i,20) for i in [0,1,2]],784,607,r.r.joint-98,488)
 save('sling')
