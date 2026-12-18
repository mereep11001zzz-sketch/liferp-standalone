from motion import *
import csv
def rx(P,angle):
 x,y,z=P.T;co=np.cos(angle);si=np.sin(angle)
 return np.stack((x,y*co-z*si,z*co+y*si),1)
def rot(v,a):return Rotation.from_rotvec(a).apply(v)
def getbody(key,level=228000,bind=False):
 r=load(w/key);r.j={k:np.array(v) for k,v in r.j.items()};r.id=key
 d=np.load(w/key/(str(level)+'.npz'));r.v=d['v'];r.t=d['t']
 if bind:attach(r.v,r.t,r)
 return r
def oral(r,amount):
 v=[];t=[];i=0;origin=r.j['jaw']
 for k,q in r.items.items():
  if q['layer']!='oral':continue
  n,m,_=q['v'].shape;vv=q['v'].reshape(-1,3)
  if not k.startswith('Maxillary'):vv=origin+rx(vv-origin,amount*.209)
  v.append(vv)
  for poly in rings(n,m):
   t.extend([[i+poly[0],i+poly[j],i+poly[j+1]] for j in range(1,len(poly)-1)])
  i+=len(vv)
 return np.vstack(v),np.array(t)
def expression(r,smile=0,jaw=0,blink=0):
 v=r.v.copy();eye=r.j['eye.L'];a=r.j['jaw']
 ids=(v[:,2]>eye[2]-141)&(v[:,1]<20)
 q=v[ids].astype(float);x=abs(q[:,0]);y=q[:,1];z=q[:,2]-eye[2]
 width=24+r.par['mouth']-1.4*r.f;u=x/width
 line=z+61-(1.38*u*u-.38*G(u-.55,.22)+.37*G(u,.16))
 orb=G(x-eye[0],18)*S(-y,56,80)
 cheeks=G(x-39,21)*G(z+25,18)*S(-y,38,73)
 corners=G(x-width+2,13)*G(z+61,11)*S(-y,59,87)
 if jaw:
  feather=3.6*S(x,width*.48,width*.96)
  w=S(line,1.1+feather,-1.3-feather)*S(z,-139,-91)*S(-y,-7,49)*(1-.38*S(x,16,68))
  w=w*(1-S(x,18,42)*G(line,9))+S(x,18,42)*G(line,9)*S(-y,11,88)*.37
  q=a+rx(q-a,w*jaw*.209)
 if smile:
  q[:,0]+=np.sign(q[:,0])*smile*(4.6*corners+1.1*cheeks)
  q[:,1]+=smile*(2.4*corners-2.8*cheeks)
  q[:,2]+=smile*(6.7*corners+3.1*cheeks+1.78*orb*G(z+6,7)*(1-.93*blink))
 if blink:
  gap=z-(.95+.45*r.par['eye']+1.16*r.f)*(x-eye[0])/14.
  c=S(x-eye[0],-17,-9)*S(x-eye[0],17,9)*S(-y,72,84)
  q[:,2]-=blink*c*(.81*np.clip(gap,-4,4)+1.77)*S(abs(gap),16,5)
  q[:,1]-=blink*c*G(gap,4)*1.15
 v[ids]=q;return v
def ik(A,B,C,pole):
 # Two-link solution on the sphere intersection circle.
 L,H,target=A;D=target-B
 u=unit(D);d=np.linalg.norm(D)
 g=(L*L-H*H+d*d)/(2*d)
 v=unit(pole-u*(pole@u))
 return B+u*g+v*np.sqrt(max(0,L*L-g*g))
def pairs(r):
 return [[r.j[k+s] for k in ('hip','knee','ankle')] for s in ('.L','.R')]
def sector(H,Y,limit):
 # Elevation in the sagittal section, preserving the order of inner and outer arcs.
 # Constant curvature in the flexion zone with a C1 transition to the shaft.
 u=np.minimum(abs(H)/limit,1)
 d=.19
 arc=(u-.5*np.maximum(0,u-(1-d))**2/d)/(1-.5*d)
 return .5-.5*np.sign(H)*arc
def reachpoints(a,b,c,h,t):
 axis=unit(c-a)
 ref=(b-a)-axis*(axis@(b-a))
 dz=a[2]-h[2];X=b[0]+.5*(h[0]-a[0]+t[0]-c[0])+np.sign(a[0])*9*S(dz,12,200)
 m=h.copy();n=t.copy();m[0]=n[0]=X
 return ik((np.sqrt(np.sum((b-a)**2)-(X-h[0])**2),np.sqrt(np.sum((c-b)**2)-(t[0]-X)**2),n),m,b,vec(0,-1,0))
def armzone(r):
 from scipy.sparse import coo_matrix
 from scipy.sparse.csgraph import connected_components
 v=r.v;t=r.t;z=v[:,2]
 a=r.j['ac.L'];below=z<a[2]-224
 tri=t[below[t].all(1)]
 e=np.concatenate([tri[:,[0,1]],tri[:,[1,2]]])
 m=coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(len(z),len(z)))
 _,ids=connected_components(m,directed=False)
 tags=[ids[np.argmin(np.linalg.norm(v-r.j['wrist'+s],axis=1))] for s in ['.L','.R']]
 r.hands=np.isin(ids,tags)
 region=S(a[2]-z,-36,246)*S(abs(v[:,0]),abs(a[0])-26,abs(a[0])+59)
 r.control=np.where(below,r.hands*1.,region)
 # Interpolate across the connected skin into the two detached shafts.
 i=t[(abs(v[t,0])>51).all(1)&(z[t]<a[2]+155).all(1)&(z[t]>a[2]-310).all(1)]
 e=np.r_[i[:,[0,1]],i[:,[1,2]],i[:,[2,0]]]
 e=np.r_[e,e[:,::-1]]
 weight=1/np.maximum(np.linalg.norm(v[e[:,0]]-v[e[:,1]],axis=1),1.)
 K=coo_matrix((weight,(e[:,0],e[:,1])),shape=m.shape,dtype='d').tocsr()
 L=diags(K.sum(1).A1)-K
 active=np.flatnonzero((abs(v[:,0])>87)&(z<a[2]+97)&(z>a[2]-268))
 val=r.control.copy();val[active]=0
 factor=factorized(L[active][:,active].tocsc()+diags(np.full(len(active),.002),format='csc'))
 val[active]=factor(.002*r.control[active]-L[active]@val)
 # Interpolate the scalar field continuously in space. Near-coincident edge
 # endpoints must not acquire different rotations just because they have different neighbours.
 from scipy.ndimage import gaussian_filter,map_coordinates
 a0=np.flatnonzero((abs(v[:,0])>39)&(z>a[2]-335)&(z<a[2]+139))
 P=v[a0]/8;P=P-P.min(0)+3
 sh=tuple(np.ceil(P.max(0)).astype(int)+5)
 bins=np.ravel_multi_index(P.round().astype(int).T,sh)
 def sample(weights=None):
  data=np.bincount(bins,weights,minlength=np.prod(sh)).reshape(sh).astype(float)
  return map_coordinates(gaussian_filter(data,1.72),P.T,order=1)
 val[a0]=sample(val[a0])/sample()
 r.control=S(val,.042,.958)

def support(r,move='squat',amount=1,lean=None,twist=0,side=1,seatZ=None,back=None,free=False):
 if not hasattr(r,'hands'):armzone(r)
 v=r.v;z=v[:,2];x=abs(v[:,0]);root=r.j['root'];ag=root[2];t=amount
 pelvis=np.zeros(3)
 if move=='squat':
  pelvis[1]=123*t;pelvis[2]=-180*t*ag/887
  tilt=26*t
 elif move=='sit':
  pelvis[1]=(169-15*r.f+.13*r.par['leg'])*S(t,0,.91) if back==None else back
  pelvis[2]=((531 if seatZ is None else seatZ)-ag)*t
  tilt=34*S(t,0,.84)
 elif move=='shift':
  pelvis[:]=[side*(125-8*r.f)*t,0,-24*t]
  tilt=0
 else:tilt=t*27
 tilt=np.deg2rad(tilt if lean==None else lean);T=np.deg2rad(twist)
 p=rx(v-root,tilt)+root+pelvis
 bones={}
 for s,(a,b,c) in zip((1,-1),pairs(r)):
  target=c.copy()
  if move=='shift' and s!=side:target+=vec(side*29*S(t,.865,1.),0,19)*S(t,.89,1.)
  h=a+pelvis
  knee=reachpoints(a,b,c,h,target)
  rb=align(b-a,knee-h);rc=align(c-b,target-knee)
  bones[str(s)]=[h,knee,target]
  ids=(v[:,0]*s>=0)&(z<ag+215)&~r.hands
  P=v[ids];H=z[ids];mx=x[ids]
  # Lower and upper halves match the same femur transform before the knee bends.
  alpha=sector(H-ag,P[:,1]-a[1],172)
  hip=rx(P-a,tilt*(1-alpha))
  hip=Rotation.from_rotvec(rb*alpha[:,None]).apply(hip)+h
  alpha=sector(H-b[2],P[:,1]-b[1],129)
  shank=Rotation.from_rotvec(rb+(rc-rb)*alpha[:,None]).apply(P-b)+knee
  alpha=sector(H-c[2],P[:,1]-c[1],94)
  ankle=Rotation.from_rotvec(rc*(1-alpha[:,None])*S(H,12,c[2])[:,None]).apply(P-c)+target
  q=shank+S(H,b[2]+129,ag-172)[:,None]*(hip-shank)
  q+=(ankle-q)*S(H,c[2]+174,c[2]+100)[:,None]

  center=P+pelvis
  # The pelvic diaphragm is shared across the midline.
  coef=S(mx,0,65)+(1-S(mx,0,65))*S(H,ag+65,ag+165)
  coef=coef+(1-coef)*S(H,ag-188,ag-260)
  center=rx(P-root,tilt*S(H,ag-58,ag+140))+root+pelvis
  if move=='shift':
   mid=rx(P-root,tilt)+root+pelvis
   coef=S(mx,0,73)+(1-S(mx,0,73))*S(H,ag-182,ag-252)
   q=mid+coef[:,None]*(q-mid)
  else:
   q[:,0]=center[:,0]+(q[:,0]-center[:,0])*coef
   mid=rx(P-root,tilt*(1-sector(H-ag,P[:,1]-root[1],172))+rb[0]*sector(H-ag,P[:,1]-root[1],172))+root+pelvis
   q[:,1:]=mid[:,1:]+(q[:,1:]-mid[:,1:])*coef[:,None]
  q+=(p[ids]-q)*S(H,ag+146,ag+202)[:,None]
  p[ids]=q
  # The arms hang from the shoulders rather than following the trunk rotation.
  tag='.L' if s==1 else '.R'
  A=r.j['ac'+tag]
  mask=(v[:,0]*s>40)
  ca=rx((A-root)[None],tilt)[0]+root+pelvis
  wt=r.control[mask]
  turn0=-tilt*.83-(.20*t if move in ('sit','squat') else 0.)
  p[mask]=ca+rx(p[mask]-ca,turn0*wt)
  p[mask,0]+=s*9*wt*t
 if T:
  q=p-root-pelvis;yaw=T*np.maximum(S(z,ag-38,ag+273),r.control)
  p[:,0]=q[:,0]*np.cos(yaw)-q[:,1]*np.sin(yaw)
  p[:,1]=q[:,0]*np.sin(yaw)+q[:,1]*np.cos(yaw)+root[1]
 if move=='sit' and not free:
  seat=(p[:,1]>8)&(abs(p[:,0])<272)&(z>ag-284)&~r.hands
  gap=p[seat,2]-405
  height=405+np.where(gap>7,gap,.4*np.exp(np.minimum(0,gap*.16))+.1347*np.maximum(0,gap)**2)
  p[seat,2]+=(height-p[seat,2])*S(p[seat,1],8,44)
 return p.astype('f'),bones
def save(r,f,v,ext=None,chair=False):
 d=dict(v=v,t=r.t)
 if ext:d.update(v1=ext[0],t1=ext[1])
 if chair:
  from trimesh.creation import box
  b=box([540,430,50]);d.update(v2=b.vertices+[0,295,380],t2=b.faces)
 np.savez(w/r.id/(str(f)+'.npz'),**d)
if __name__=='__main__':
 for k in sys.argv[1:]:
  r=getbody(k)
  for code,d in [('smile',dict(smile=1)),('open',dict(jaw=1)),('blink',dict(blink=1)),('mix',dict(jaw=.68,smile=.69,blink=.53))]:save(r,code,expression(r,**d),oral(r,d.get('jaw',0)))
  for code,a,lean in [('sit',1,10),('sit',1,33),('sit',.83,34),('squat',1,26),('shift',1,0),('bow',1,30)]:
   p,bones=support(r,code,a,lean,15 if code=='bow' else 0)
   save(r,code+str(lean),p,chair=code=='sit')
