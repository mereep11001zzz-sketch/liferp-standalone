from structure import *
def legs(r):
 f=r.f;h=r.h;pose=r.frame in [420,492,544];p=r.p
 for s in [1,-1]:
  q=r.suffix='.L' if s>0 else '.R'
  A,B,C=[r.j[n+q] for n in ['hip','knee','ankle']]
  a,b,c=np.array(r.cfg['tr'][str(r.frame)][str(s)]) if pose else (A,B,C)
  RB=align(B-A,b-a);RC=align(C-B,c-b);M=Rotation.from_matrix(RB).as_rotvec();N=Rotation.from_matrix(RC).as_rotvec()
  tilt=rot('x',{492:26,544:7}.get(r.frame,0)+11+2*f)
  def L(x,y,z):return a+tilt@V(s*x,y,z)
  def F(x,y,z):return a+RB@V(s*x,y,z)
  def D(x,y,z):return b+RC@V(s*x,y,z)
  def K(x,y,z):return b+RB@V(s*x,y,z)
  X=abs(A[0])
  # Ilium flares superiorly and wraps posteriorly to the SI junction; obturator ring below the socket.
  t,u=np.meshgrid(np.linspace(0,1,27),np.linspace(0,1,21))
  def wing(d):
   x=-12+u*(55-89*t**2)+d+8*np.sin(t*4)*u
   y=-14+34*t+u*(-19+95*t)
   z=22+u*(84+30*np.sin(t*np.pi)-13*t)
   return a+np.stack([s*x,y,z],-1)@tilt.T
  r.sheet(1,'Iliac fan',wing(-7),wing(6))
  r.tube(1,'Ischiopubic ring',[L(-11,6,8),L(-19,25,-46),L(-35,16,-63),L(-X+3,-51,-54),L(-X+4,-54,-28),L(-40,-31,-9),L(-12,0,6)],[18,14,13,7,10,11,18],axis=[1,.2,.2],steps=39)
  r.tube(1,'Acetabular roof',[L(-28,-22,3),L(-11,-5,31),L(-8,20,26),L(-25,28,-1)],11,10)
  if s==1:r.tube(1,'Sacrum',[L(-X,55,91),L(-X,75,38),L(-X,73,-16),L(-X,51,-38)],[49,38,18,7],[17,15,11,5])
  r.blob(1,'Femoral head',a,[21]*3)
  r.tube(1,'SI bridge',[L(-X+30,56,71),L(-X+52,49,79),L(-34,45,69)],[15,13,10])
  r.tube(1,'Neck',[a,F(25,2,-15),F(40,1,-36)],[15,14,20],[16,14,18],axis=RB[:,1])
  r.tube(1,'Femur',[F(46,3,-10),F(38,1,-51),F(27,-9,-129),K(13,-9,145),K(0,-2,55),K(0,-3,13)],[12,18,14,13,18,27],[10,18,14,13,14,14],axis=RB[:,0],steps=35)
  for sign in (-1,1):
   r.tube(1,'Condyle'+str(sign),[K(18*sign,y,z) for y,z in [(-19,6),(-15,2),(-7,0),(0,0),(8,0),(16,0),(19,0)]],[7,11,15,17,15,10,4],[6,12,18,20,18,11,5],axis=RB[:,0],steps=29)
  r.tube(1,'Tibia',[D(0,-1,-23),D(0,-1,-37),D(0,-6,-71),.5*(b+c),c+RC@V(-6*s,0,41),c],[32,33,19,14,14,22],[23,26,17,13,17,21],axis=RC[:,0])
  r.tube(5,'Meniscal bed',[D(0,-1,-24),D(0,-1,-20.8)],[33,29],[21,18],axis=RC[:,0],steps=4)
  r.tube(1,'Fibula',[D(35,9,-34),D(33,8,-75),c+RC@V(22*s,4,37),c+RC@V(21*s,3,-13)],[10,6,6,9],axis=RC[:,0])
  # patella glides distally in the femoral frame in addition to its changing orientation
  ang=np.linalg.norm(N-M);R=Rotation.from_rotvec(M*.49+N*.51).as_matrix()
  P0=b+R@V(s*1,-41+6*np.sin(ang*.7),7-13*np.sin(ang*.64))
  r.tube(1,'Patella',[P0+R@V(0,y,z) for y,z in [(3,-21),(0,-8),(0,8),(1,18)]],[5,16,21,14],[4,10,11,6],axis=R[:,0])
  top=P0+R@V(0,0,15)
  r.tube(2,'Patellar ligament',[P0-R[:,2]*15,D(0,-23,-52)],[11,8],[4,4],axis=R[:,0])
  belly=K(3,-36,90)
  r.tube(2,'Quadriceps tendon',[belly,K(2,-32,53),top],[21,16,14],[9,6,5],axis=R[:,0])
  mass=p.get('quad',1)
  for n,dx,dy,o,y,th,ins in [('Rectus femoris',12,-58,L(17,-50,74),-28,25,belly),('Vastus lateralis',61,-27,F(58,-7,-36),-12,30,top+R@V(11*s,0,0)),('Vastus medialis',-27,-31,F(8,-28,-73),-30,26,top-R@V(12*s,0,0)),('Biceps femoris',31,42,L(-20,21,-52),26,28,D(35,9,-34)),('Semitendinosus',-21,50,L(-25,20,-50),28,24,D(-25,0,-45)),('Adductor',-42,1,L(-X+26,-36,-26),6,32,K(-23,2,54))]:
   mid=(a+b)*.5+RB@V(s*dx,dy,0)
   a1=.18*o+.82*mid;b1=K(dx*.97,1.52*y,102)
   thick=th*mass*.88
   transition=.48*ins+.52*b1
   r.tube(3,n,[o,a1,mid,b1,transition],[6,.88*thick,thick,.7*thick,7],[7,thick,thick,.65*thick,6],axis=RB[:,0])
   r.tube(2,n+' insertion',[transition,ins],[7,5],[5,3],axis=RB[:,0])
  r.tube(3,'Gluteus medius',[L(16,37,119),L(28,17,84),F(46,3,-10)],[15,20,11],[38,43,9])
  r.tube(3,'Gluteus maximus',[L(-X+19,78,63),L(-X+53,86,4),L(-16,76,-51),F(38,9,-88)],[23,55,53,13],[14,32,34,9],axis=tilt[:,0])
  r.tube(2,'IT band',[L(42,-10,105),F(62,0,-38),K(65,2,198),D(31,-3,-42)],[5,7,5,5],[15,23,14,7],axis=RB[:,0])
  for i in [-1,1]:
   r.tube(3,'Gastrocnemius'+str(i),[K(i*21,26,19),D(i*17,33,-62),D(i*16,37,-128),c+RC@V(i*6,28,112)],[7,16,20,6],[7,16,20,5],axis=RC[:,0])
  r.tube(3,'Popliteus',[K(22,14,6),D(4,28,-39),D(-17,15,-67)],[6,15,8],[5,11,6])
  r.tube(3,'Soleus',[D(6,20,-67),D(0,22,-156),c+RC@V(0,27,72)],[25,34,10],[13,22,9],axis=RC[:,0])
  r.tube(2,'Achilles',[c+RC@V(0,28,118),c+RC@V(0,32,42),c+V(0,37,-38)],[10,6,11],axis=RC[:,0])
  r.tube(3,'Tibialis anterior',[D(21,-11,-39),D(19,-17,-135),c+RC@V(1,-20,7)],[9,16,5],axis=RC[:,0])
  # Superficial compartment with medial / lateral variation.
  t,u=np.meshgrid(np.linspace(-np.pi,np.pi,81),np.linspace(.05,.91,59))
  width=np.interp(u,[0,.2,.46,.74,1],[42,55,66,76,70])
  front=width+5+6*np.cos(t*2)+3*np.sin(t)
  thick=p.get('thigh_fat',10+4*f)*(.56+.44*np.sin(np.pi*u))*(1-.24*np.sin(t)+.3*np.cos(t))
  def legpad(d):
   v=np.stack([s*((width+d)*np.sin(t)+8*u),(front+d)*np.cos(t),u*0],-1)
   return b+(a-b)*u[...,None]+v@RB.T
  r.sheet(4,'Thigh superficial layer',legpad(-4),legpad(thick-4))
  r.trace['leg'+q]=[a,b,c,P0,ang]
  r.blob(1,'Talus',c+V(0,-6,-15),[20,24,17])
  r.blob(1,'Calcaneus',c+V(0,17,-43),[24,36,18])
  r.blob(4,'Heel cushion',c+V(0,19,-C[2]+12),[26,34,12])
  for i in range(5):
   x=s*(i-2)*18;l=(182-9*f)-(i-1)**2*2.6
   mid=c+V(x,-l*.73,19-C[2])
   r.tube(1,'Metatarsal%d'%i,[c+V(.4*x,-23,33-C[2]),c+V(x*.75,-75,(45-6*i)-C[2]),mid],[10,7,9],axis=[1,0,0])
   r.tube(1,'Phalanges%d'%i,[mid,c+V(x,-l,13-C[2])],[7,5])
   r.tube(4,'Toe pad%d'%i,[mid-V(0,0,7),c+V(x,-l,9-C[2])],[9,9],[12,9])
 r.suffix=''
def hands(r):
 for s in [1,-1]:
  q=r.suffix='.L' if s>0 else '.R';e,W=[r.j[n+q] for n in ['elbow','wrist']]
  R=np.eye(3);w=W
  if r.frame in [90,116]:
   _,el,w=np.array(r.trace['shoulder'+q][:3]);R=align(W-e,w-el)
  def m(v):return w+R@(v-W)
  for k in range(2):
   for i in range(4):r.blob(1,'Carpal%d%d'%(k,i),m(W+V(s*3*(i-2)**2,(i-1.5)*13,-9-k*14)),[9,7,8])
  for i in range(4):
   A,B=[r.j[n+str(i)+q] for n in ['digit','tip']]
   r.tube(1,'Metacarpal%d'%i,[m(W+V(0,(i-1.5)*13,-21)),m(A)],[6,8],axis=R[:,0])
   for b,(t,u) in enumerate([(0,.44),(.46,.74),(.76,1)]):
    r.tube(1,'Digit%d.%d'%(i,b),[m(A+(B-A)*t),m(A+(B-A)*u)],[6-b,5-b*.6],axis=R[:,0])
   r.tube(2,'Flexor%d'%i,[m(p-V(7*s,0,0)) for p in [W,A,B]],2,axis=R[:,0])
   r.blob(4,'Pulp%d'%i,m(B-V(s*4,0,-3)),[6,7,9])
  thumb=[m(r.j[n+q]) for n in ['thumb','opposition','thumbtip']]
  r.tube(1,'Thumb',thumb,[7,8,5],axis=R[:,1])
  r.tube(3,'Thenar',[m(W),.5*(thumb[0]+thumb[1])-R@V(8*s,0,0),thumb[1]],[6,14,7],axis=R[:,0])
 r.suffix=''
