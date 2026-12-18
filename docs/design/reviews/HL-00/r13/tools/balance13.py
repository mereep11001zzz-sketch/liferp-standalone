from kinetics import *
from scipy.spatial import ConvexHull
def margin(xy,c):
 hull=ConvexHull(xy)
 return float(-np.max(hull.equations[:,:2]@c+hull.equations[:,2]))
def measure(r,v,pts):
 j=r.j;hip=(pts['1'][0]+pts['-1'][0])*.5
 w=(r.par['fat']-1)*.014-r.par['dist']*.008
 if not hasattr(r,'mass'):
  # Track local centroid displacement at 15 body segments with reference percentages.
  radii={};m={}
  def add(n,center,weight,radius):
   ids=np.flatnonzero(np.linalg.norm(r.v-center,axis=1)<radius)
   m[n]=(center,weight,ids)
  add('hip',j['root']-vec(0,3,9),.16,131)
  add('chest',.54*j['root']+.46*(j['ac.L']+j['ac.R'])*.5-vec(0,5+r.par['dist']*8,0),.34-2*w,157)
  add('head',vec(0,0,j['eye.L'][2]),.08,143)
  for side in ['.L','.R']:
   for k,l,weight,radius in [('ac','elbow',.028,106),('elbow','wrist',.016,82),('wrist','tip1',.006,87),('hip','knee',.103+w,103),('knee','ankle',.043,110)]:
    add(k+side,.55*j[k+side]+.45*j[l+side],weight,radius)
   add('shoe'+side,j['ankle'+side]+vec(0,-55,-36),.014,98)
  r.mass=m
 com=sum(weight*(center+(v[ids]-r.v[ids]).mean(0)) for n,(center,weight,ids) in r.mass.items())
 floor=(r.v[:,2]<2)&(v[:,2]<.5)
 seat=(v[:,1]>=80)&(v[:,1]<=510)&(abs(v[:,0])<=270)&(v[:,2]<=405.5)&(r.v[:,2]>j['root'][2]-308)
 shift=np.linalg.norm(v[floor,:2]-r.v[floor,:2],axis=1).max()
 gap=v[(abs(v[:,0])<263)&(v[:,1]>80)&(r.v[:,2]>j['root'][2]-310),2].min(initial=2000)-405
 length=max(abs(np.linalg.norm(np.diff(trip,axis=0),axis=1)-np.linalg.norm(np.diff(source,axis=0),axis=1)).max() for trip,source in zip(pts.values(),pairs(r)))
 return dict(x=float(com[0]),y=float(com[1]),z=float(com[2]),feet=margin(v[floor,:2],com[:2]),total=margin(v[floor|seat,:2],com[:2]),sole=float(v[:,2].min()),drift=float(shift),contact=int(seat.sum()),gap=float(gap),bone=float(length)),seat
if __name__=='__main__':
 r=getbody(sys.argv[1])
 for action in ('shift','squat','sit'):
  for a in ([0,.5,1] if action!='sit' else [.30,.55,.72,.86,.90,.97,1]):
   p,pts=support(r,action,a)
   d,q=measure(r,p,pts)
   print(action,a,' '.join(str(round(d[k],2)) for k in ['x','y','feet','total','sole','drift','contact','gap','bone']))
