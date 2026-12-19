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
  diff=np.nan_to_num((dt.clip(0,500)-da.clip(0,500))*.5)
  chord=(lat-.29*h+14)
  underside=S(h,10,86)*S(chord,35,-32)
  ratio=S(diff-10-13*front+rear*7,-70,102)
  dorsal=S(lat,-101,62)*S(h,-99,16)
  k=S(h,-3,112)
  f=(ratio*k+(1-k)*dorsal)
  f=f*(1-underside)+S(diff-17-12*front+rear*6,-71,82)*underside
  f= f*S(lat,-135,-67)
  f=ratio*underside+(1-underside)*q[sub]
  f=np.maximum(f,S(chord,-30,42)*S(h,-68,90)*S(lat,-71,15))
  f*=S(lat,-125,-51)
  q[sub]=f+(q[sub]-f)*S(h,160,207)
  ids=np.where(q>1.e-6)[0];m=q[ids,None]
  # Linear sliding for the underside keeps the axillary floor at the cage.
  mv=spin(v[ids],a0,rv)+shift-v[ids]
  arc=spin(v[ids],a0,rv,m[:,0])+m*shift-v[ids]
  px,py,pz=v[ids].T
  flat=S(rig.r.joint-pz,0,90)*S(px*s-rig.r.sp-.3*(rig.r.joint-pz),43,-31)
  lin=(.1+.88*flat)[:,None]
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
  # Deform each element in its local frame. Integrate the rotated tangents across the two folds.
  P=v[sub];U=out[sub];Q=q[sub];cut=np.zeros(len(v),bool);cut[sub]=True
  e=rig.t[cut[rig.t].all(1)];e=np.searchsorted(sub,e)
  i,j=np.unique(np.sort(np.stack([e.ravel(),e[:,[1,2,0]].ravel()],1),1),axis=0).T
  dr=P[i]-P[j];length=norm(dr);co=1/np.maximum(length,1)
  m=coo_matrix((np.tile(co,2),(np.r_[i,j],np.r_[j,i])),shape=(len(P),)*2).tocsr()
  from scipy.sparse import diags
  from scipy.sparse.linalg import spsolve
  L=diags(m.sum(1).A1)-m
  ax=S(h,12,106)*S(chord,9,-34)
  anchor=(.00013 if n==2 else .00085)+.075*S(h,146,218)+.16*S(lat,-58,-126)+.24*S(h,-24,-89)+.001*ax+.009*S(lat,34,115)
  goal=Rot.from_rotvec(rv*.5*(Q[i]+Q[j])[:,None]).apply(dr)
  rhs=np.stack([np.bincount(i,weights=z*co,minlength=len(P))-np.bincount(j,weights=z*co,minlength=len(P)) for z in goal.T],1)
  fit=spsolve((L+diags(anchor)).tocsc(),rhs+anchor[:,None]*U)
  fade=S(h,237,197)*S(lat,-138,-84)*S(h,-104,-57)
  out[sub]=U+(fit-U)*fade[:,None]
 x,y,z=v.T
 region=S(abs(x),rig.r.sp-120,rig.r.sp-35)*S(rig.r.joint-z,-99,-32)*S(rig.r.joint-z,215,126)*S(abs(x),rig.r.sp+164,rig.r.sp+78)
 # Stabilize only the transported patch when its triangles have compressed on the two sides of the cap.
 for _ in range(11):out+=(amp*.61*region)[:,None]*(rig.B@out-out)
 # Share displacement (not position) across short edges near the chest seam.
 w=S(abs(x),rig.r.sp-157,rig.r.sp-105)*S(abs(x),rig.r.sp+15,rig.r.sp-40)*S(rig.r.joint-z,-107,-19)*S(rig.r.joint-z,225,134)
 for _ in range(5):
  delta=out-v
  out+=(w*.85)[:,None]*(rig.B@delta-delta)
 return (out if amp else v.copy()),record
if __name__=='__main__':
 from motion import Rig,extras
 from shoot import add,save
 for k in sys.argv[1:]:
  r=Rig(k);e=extras(r.r)
  for m in range(3):
   for t in [.5,1.]:
    v,_=r.legacy(t) if not m else raise_arm(r,t,m)
    name='lift%d%d'%(m,2*t)
    np.savez(r.d/(name+'.npz'),v=v,t=r.t,**e)
  add(k+'-slingC',[(k,'lift%d2'%i,yaw) for yaw in [0,46,164] for i in [0,1,2]],800,626,r.r.joint-98,408)
  add(k+'-upC',[(k,'lift%d1'%i,20) for i in [0,1,2]],784,607,r.r.joint-98,488)
 save('sling')
