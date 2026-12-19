from anatomy import *
from scipy.sparse import coo_matrix,diags
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import spsolve
D=np.pi/180
def M(p=0,rv=(0,0,0),shift=0):
 m=np.eye(4);R=m[:3,:3]=Rotation.from_rotvec(rv).as_matrix()
 m[:3,3]=np.array(shift)+(np.eye(3)-R)@np.broadcast_to(p,3)
 return m
def vec(m,x):return m[:3,:3]@x+m[:3,3]
def aim(x,y):
 v=np.cross(unit(x),unit(y));return unit(v)*np.arctan2(length(v),unit(x)@unit(y))
def turn(a,b,u):return Rotation.from_rotvec(u*aim(a,b)).apply(a)
def phase(i):
 i=float(i);f=int(i//20);q=i-20*f
 pulse=S(q,0,8)*S(q,19,11)
 return f,pulse,q
def solveLeg(a,b,c,target):
 ray=c-target;length0=length(ray);n=unit(ray);h=length(a-b);k=length(b-c)
 t=(h*h+length0*length0-k*k)/(2*length0)
 guide=A(0,-1,0)
 return target+t*n+np.sqrt(max(0,h*h-t*t))*unit(guide-(guide@n)*n)
class Rig:
 def __init__(self,r):
  self.r=r;self.b={}
  self.full=r.k[1]!='p'
  self.j=j=r.j
  B=self.bone
  B('Pelvis','',j['root'],j['lumbar']);B('Spine','Pelvis',j['lumbar'],j['neck'])
  B('Neck','Spine',j['neck'],j['head'])
  if self.full:
   B('Cranium','Neck',j['head'],j['head']+[0,0,118]);B('Mandible','Cranium',j['jaw'],j['mouth']+[0,4,-25])
  for s,t in [(1,'.L'),(-1,'.R')]:
   C,Q,A0,E,W=[j[k+t] for k in ['SC','AC','shoulder','elbow','wrist']]
   B('Clavicle'+t,'Spine',C,Q);B('Blade'+t,'Clavicle'+t,Q,A0)
   B('Arm'+t,'Blade'+t,A0,E);B('Forearm'+t,'Arm'+t,E,W)
   B('Twist'+t,'Forearm'+t,E+(W-E)*.42,W)
   for n,dy in [('Pec',-40),('Lat',37)]:
    B(n+t,'Blade'+t,A0+A(-s*46,dy,-64),A0+A(s*16,dy*.55,-72))
   if self.full:
    B('Eye'+t,'Cranium',j['eye'+t],j['eye'+t]+A(0,-19,0))
    B('Palm'+t,'Twist'+t,W,j['f1.0'+t])
    for g in range(5):
     for b in range(3):B('Digit%d.%d'%(g,b)+t,('Digit%d.%d'%(g,b-1) if b else 'Palm')+t,j['f%d.%d'%(g,b)+t],j['f%d.%d'%(g,b+1)+t])
    H,K,L=[j[k+t] for k in ('hip','knee','ankle')]
    B('Thigh'+t,'Pelvis',H,K);B('Shin'+t,'Thigh'+t,K,L)
    B('Patella'+t,'Thigh'+t,j['kneeCap'+t],j['kneeCap'+t]-A(0,0,33))
    B('Foot'+t,'Shin'+t,L,j['ball'+t])
    B('Toe'+t,'Foot'+t,j['ball'+t],j['ball'+t]+A(0,-58,-5))
 def bone(self,n,parent,h,t):self.b[n]=dict(parent=parent,h=h,t=t)
 def pose(self,i):
  f,p,q=phase(i);r=self.r;j=r.j;sh=(f==0);F=r.f
  bend=A(0,(110 if F else 101),-188 if F else -206)*p*(f==7)
  if f==6:
   # The right ankle sets a level base during abduction. The left foot then lifts.
   h=j['hip.R'];l=j['ankle.R']
   rot=M(h,A(0,17*D*S(q,0,5)*S(q,11,7),0))
   bend[2]=l[2]-vec(rot,l)[2]
  inc=(.50 if f==8 else .38 if f==7 else 0)*p
  root=M(shift=bend);torso=root@M(j['lumbar'],A(inc,0,0))
  transforms={'Pelvis':root,'Spine':torso,'Neck':torso@M(j['neck'],A(-inc*.43,0,0))}
  if self.full:
   head=transforms['Cranium']=transforms['Neck']
   transforms['Mandible']=head@M(j['jaw'],A(.194*p*(f==5),0,0))
  for s,t in [(1,'.L'),(-1,'.R')]:
   C,Q,U,E,W=[j[n+t] for n in ['SC','AC','shoulder','elbow','wrist']]
   maxAng=127 if F else 132
   raw=E-U;initial=np.arccos(-unit(raw)[2])/D
   up=S(q,0,6)*(90-initial)+S(q,7,11)*(maxAng-90)
   desired=initial+up*S(q,19,12) if sh else initial
   if f==6:desired+=15*S(q,0,4)*S(q,13,7)
   a=(desired-initial)/(maxAng-initial)
   rv=A(-.04,-.22*s,s*.092)*a;sc=A(-.157,-s*(.47 if F else .50),.057*s)*a
   cl=torso@M(C,rv);bl=cl@M(Q,sc);shift=vec(M(C,rv)@M(Q,sc),U)-U
   az=.29*S(a,0,.59)+math.atan2(-raw[1],abs(raw[0]))*(1-S(a,0,.59))
   direction=A(s*np.cos(az)*np.sin(desired*D),-np.sin(az)*np.sin(desired*D),-np.cos(desired*D))
   motion=aim(raw,direction);arm=torso@M(U,motion,shift)
   elbow=(-87 if F else -91)*D*p*(f==1)
   fore=arm@M(E,A(elbow,0,0));roll=(73 if F else 79)*D*p*(f==2)
   trans=fore@M(W,unit(W-E)*roll*s)
   for name,T in [('Clavicle',cl),('Blade',bl),('Arm',arm),('Forearm',fore),('Twist',trans)]:transforms[name+t]=T
   for n,gain in [('Pec',.47),('Lat',.55)]:
    transforms[n+t]=torso@M(U,motion*gain,shift*.86+A(-s*21,0,44 if n=='Lat' else 49)*S(a,0,.94))
   if self.full:
    transforms['Eye'+t]=head;transforms['Palm'+t]=trans
    self.hand(transforms,s,t,p*(f==3))
    H,K,L=[j[n+t] for n in ('hip','knee','ankle')]
    if f==7:
     knee=solveLeg(H,K,L,H+bend)
     upper=aim(K-H,knee-H-bend);lower=aim(L-K,L-knee)
     thigh=M(H,upper,bend);shin=M(K,lower,knee-K);foot=M()
     cap=M(K,.56*upper+.44*lower,knee-K+A(0,-4*p,-5*p))
    elif f==6:
     thigh=root@M(H,D*A(-37*S(q,8,13)*S(q,19,15)*(s==1),-s*17*S(q,0,5)*S(q,11,7)-s*5*S(q,8,13)*S(q,19,15)*(s==1),0));shin=cap=thigh;foot=M(shift=vec(thigh,L)-L)
    else:thigh=shin=foot=cap=root
    transforms.update({'Thigh'+t:thigh,'Shin'+t:shin,'Foot'+t:foot,'Toe'+t:foot,'Patella'+t:cap})
  return transforms
 def hand(self,result,s,t,u):
  j=self.j;D0=unit(j['f1.0'+t]-j['wrist'+t]);P0=unit(np.cross(D0,A(0,1,0)))*-s
  axis=unit(np.cross(D0,P0))
  for g in range(5):
   tr=result['Palm'+t]
   for a in range(3):
    p=j['f%d.%d'%(g,a)+t]
    if g==4:
     rv=[axis*.35+unit(np.cross(P0,A(0,1,0)))*.56,unit(np.cross(P0,A(0,1,0)))*.35,axis*.28][a]
    else:rv=axis*D*[47+2*g,56,31][a]
    tr=tr@M(p,u*rv);result['Digit%d.%d'%(g,a)+t]=tr
def sleeve(r,v,t,s,B):
 x,y,z=v.T;x=x*s;dep=r.J-z
 seed=(dep>204)&(x>r.sp+12)
 wide=dep>204
 e=np.c_[t.ravel(),np.roll(t,1,1).ravel()]
 e=e[wide[e].all(1)]
 _,cc=connected_components(coo_matrix((np.ones(e.size),(e.ravel(),np.roll(e,1,1).ravel())),shape=B.shape),directed=False)
 arm=cc==cc[np.argmin(length(v-(r.j['elbow.L' if s>0 else 'elbow.R'])))]

 locked=(x<r.sp-115)|(dep<-73)|wide
 select=np.where(~locked)[0];p=arm.astype(float)
 w=S(x-r.sp-.041*dep,-34,34)*S(dep,-70,-5)
 L=diags(B.sum(1).A1)-B
 p[select]=spsolve(L[select][:,select]+diags(np.full(len(select),.0045)),.0045*w[select]-L[select]@p)
 return np.clip(p,0,1)
def binding(rig,v,t,channels=5):
 r=rig.r;j=r.j;x,y,z=v.T
 edge=np.unique(np.sort(np.c_[t.ravel(),np.roll(t,1,1).ravel()],1),axis=0)
 i,h=edge.T;g=1/np.maximum(.25,length(v[i]-v[h]))
 B=coo_matrix((np.tile(g,2),(np.r_[i,h],np.r_[h,i])),shape=(len(v),)*2).tocsr()
 weights={};shapes={}
 for sign,tag in [(1,'.L'),(-1,'.R')]:
  A0,E,W=[j[n+tag] for n in ('shoulder','elbow','wrist')]
  u=unit(E-A0);l=(v-A0)@u
  proximity=sleeve(r,v,t,sign,B);depth=r.J-z
  delta=x*sign-r.sp
  outer=S(delta,-55,52)
  w=proximity
  anchor=(1-w)*G(delta+27,69)*G(depth+2,71)*S(delta,-113,-60)
  weights['Clavicle'+tag]=anchor*S(-y,-11,35)
  weights['Blade'+tag]=anchor-weights['Clavicle'+tag]
  flank=S(depth,-12,76)*S(depth,205,121)*S(delta-.28*depth,38,-28)
  transitional=np.minimum(4*w*(1-w),2*w)*flank*.51
  weights['Pec'+tag]=transitional*S(-y,-14,32)
  weights['Lat'+tag]=transitional-weights['Pec'+tag]
  elbow=S(l-length(E-A0),-72,65)
  weights['Arm'+tag]=np.maximum(0,w*(1-elbow)-.56*transitional)
  torsoPull=transitional*.44
  twist=S((v-E)@unit(W-E),32,length(W-E)-11)
  weights['Forearm'+tag]=w*elbow*(1-twist)
  weights['Twist'+tag]=w*elbow*twist
  ray=v-A0-np.outer(l,u);rad=unit(ray)
  mag=r.p['flex']+r.p['left']*(sign>0)
  change=G(l-length(E-A0)*.53,72)*S(-ray[:,1],4,34)*(9.4+mag*5)*w*(1-.34*r.p['armCoat'])
  shapes['Contract'+tag]=rad*change[:,None]
  if rig.full:
   from distal import finishWeights
   finishWeights(weights,v,r,sign,tag,w)
 free=np.maximum(0,1-sum(weights.values()))
 neck=S(z,r.J-26,r.J+68);chest=S(z,r.H-44,r.H+227)
 weights['Pelvis']=free*(1-chest);weights['Spine']=free*chest*(1-neck);weights['Neck']=free*neck
 if rig.full:
  from face import driven
  driven(r,v,weights,shapes)
 full=np.stack([weights.get(n,np.zeros(len(v))) for n in rig.b],1);full/=np.maximum(1.e-9,full.sum(1))[:,None]
 ix=np.argsort(full,axis=1)[:,-channels:];q=np.take_along_axis(full,ix,axis=1);q/=q.sum(1,keepdims=True)
 return dict(indices=ix.astype('i'),weights=q.astype('f'),**{n:b.astype('f') for n,b in shapes.items()})
def bind(k,channels=5):
 r=load(k);rig=Rig(r);d=r.root
 g=np.load(d/('skin.npz' if rig.full else 'base.npz'))
 frames=list(range(180)) if rig.full else [0,24,28,39,164,168,179]
 if rig.full:frames=sorted(frames+[i+u/4 for i in range(120,159) for u in [1,2,3]])
 track={f:rig.pose(f) for f in frames}
 save(d/'bones.json',dict(bones=rig.b,track=track))
 w=binding(rig,g['v'],g['t'],channels)
 np.savez(d/'bind.npz',**w)
 print('bound',k,len(rig.b),len(g['v']),flush=True)
if __name__=='__main__':
 for name in sys.argv[1:]:bind(name)
