from forms import *
from scipy.spatial import cKDTree
def hinge(q,origin,u,angle):
 p=q-origin;d=np.asarray(angle).reshape(-1,1)
 return origin+p*np.cos(d)+np.cross(u,p)*np.sin(d)+(p@u)[:,None]*u*(1-np.cos(d))
def classify(v,j,s):
 t='.L' if s==1 else '.R';W=j['wrist'+t]
 M=coords([.155*s,-.02,-1]);u=M[2];p=-s*M[0];y=-M[1]
 ids=np.flatnonzero((v[:,0]*s>abs(W[0])-76)&(v[:,2]<W[2]+13));q=v[ids].astype(float)
 dist=(q-W)@u;medial=(q-W)@p;across=(q-W)@y
 th=S(-across+.18*medial,42,57)*S(dist,18,62)
 thumb=(th>.94)&(dist>72);fingers=(th<.04)&(dist>96);index=fingers&(across<-21)
 return ids,W,q,u,p,y,dist,across,th,thumb,index
def gesture(rig,amount,mode,scale=1,flex=1):
 v=rig.v;result=v.copy()
 for s in [1,-1]:
  ids,W,q,u,p,y,d,a0,th,thumb,index=classify(v,rig.j,s)
  axis=unit(np.cross(u,p));size=.927 if rig.r.f else 1.
  # Spread torque along the palm and both interphalangeal folds.
  if mode=='spread':angles=(-11,-6,-3)
  elif mode=='pinch':angles=(39,47,24)
  else:angles=(33,30,16)
  f=q.copy()
  for i in [2,1,0]:
   member=S(-a0,10,30) if mode=='pinch' else 1
   if mode=='pinch':member=.24+.76*member
   pivot=size*[84,119,141][i]
   weight=S(d,pivot-21,pivot+21)
   centre=W+u*pivot+p*[1,3,7][i]
   f=hinge(f,centre,axis,weight*np.radians(angles[i])*amount*member*flex)
  root=W+size*(p*6-y*14+u*18)
  # Abduction, followed by opposition about the carpometacarpal saddle.
  opening=unit(np.cross(u,p))
  g=hinge(q,root,opening,np.radians(15 if mode!='spread' else -9)*amount)
  g=hinge(g,root,unit(np.cross(p,y)),np.radians((64 if mode=='fist' else 34 if mode=='pinch' else -8)*scale)*amount)
  weight=(th*S(-a0,39,60))[:,None]
  result[ids]=g*weight+f*(1-weight)
  alpha=(S(d,25,57)*S(d,123,78)*.74*amount)[:,None]
  for _ in range(20):result[ids]+=alpha*((rig.B@result)[ids]-result[ids])
 return result
