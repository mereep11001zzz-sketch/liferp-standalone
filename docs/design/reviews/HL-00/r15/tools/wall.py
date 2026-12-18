from structure import *
# A closed volume between two sampled sheets. Theta=0 at the linea alba.
def abdomen(r):
 f=r.f;h=r.h;J=r.J;mus=r.p.get('rectus',1.);adip=r.p.get('adipose',1.);share=r.p.get('redistribute',0.)
 t,z=np.meshgrid(np.linspace(-np.pi,np.pi,181),np.linspace(-72,J-h-123,127))
 w=P([-75,-20,55,138,207,289,395],[112,141,149,126,121,133,144] if f else [102,132,142,136,133,146,159])(z)
 d=P([-75,-20,55,138,207,289,395],[73,85,97,91,86,88,94] if f else [73,86,97,97,94,99,105])(z)
 # oblique border thickens around the lower ribs
 flare=17*smooth((z-163)/92)*G(abs(t)-.83,.49)
 x=(w+flare)*np.sin(t);y=8-(d+flare)*np.cos(t)
 def surface(offset):
  return np.stack([x+np.sin(t)*offset,y-np.cos(t)*offset,h+z],-1)
 def layer(i,n,mask,a,b):
  r.sheet(i,n,surface(a)[:,mask],surface(b)[:,mask])
 inner=-14+3*G(z-40,55)
 layer(5,'Abdominal contents',slice(None),-56,inner)
 layer(3,'Transverse abdominal sheet',slice(None),inner-.2,inner+4)
 m=np.abs(t);fr=smooth((1.1-m)/.47)
 side=smooth((m-.29)/.31)
 oblique=(3+2*G(z-160,109))*side
 layer(3,'Internal oblique',slice(None),inner+4,-6+oblique*.33)
 layer(3,'Outer oblique',slice(None),-6+oblique*.33,oblique)
 layer(2,'Anterior aponeurosis',slice(64,117),-.5,1.1)
 # pubis to cartilages V-VII. Three transverse intersections fade into each sheath.
 wid=P([-72,-47,39,161,262,317,380],[11,19,35,41,39,36,15])(z)
 wid*=1-.08*G(z-141,37)-.075*G(z-220,22)+.035*np.sin(z/31+t)
 u=(abs(x)-2.3)/wid
 length=smooth((z+60)/76)*smooth((J-h-131-z)/61)
 form=np.maximum(0,1-(u-.98)**2)**.68*length*fr
 def crossing(b):
  return b+3.2*np.sin(x/21+b*.041)+.052*abs(x)+(.13 if b==147 else -.12)*abs(x)*np.cos(t)+2*np.tanh(x/17)
 grooves=sum(G(z-crossing(b),10.5) for b in [144,214,277])
 depth=mus*(10+5.7*G(z-193,74)+1.4*np.cos(z/34+t))*form*(1-.44*grooves)
 base=np.maximum(oblique+.16,1.94+depth+7.1*G(z-(J-h-153),36)*fr)
 for s in (1,-1):
  r.suffix='.L' if s>0 else '.R'
  mask=slice(90,116) if s>0 else slice(65,91)
  # split by actual tendon stations, each section follows the axial warp
  for idx,(start,end) in enumerate([(-72,146),(146,216),(216,278),(278,400)]):
   near=np.where((z[:,0]>=start-5)&(z[:,0]<=end+7))[0]
   a=slice(near[0],near[-1]+1)
   r.sheet(3,'Rectus %d'%idx,surface(.53)[a,mask],surface(1.12+depth)[a,mask])
  for i,b in enumerate([144,214,277]):
   # sample each curved tendon relative to its own station
   u0=crossing(b)[0,mask];zz=u0[None,:]+np.linspace(-3.3,3.3,5)[:,None]
   def at(a):
    pts=surface(a)[:,mask];return np.array([[np.interp(zz[:,j],z[:,0],p[:,q]) for q in range(3)] for j,p in enumerate(pts.transpose(1,0,2))]).transpose(2,0,1)
   r.sheet(2,'Intersection %d'%i,at(.32),at(1.74+depth))
  r.tube(2,'Rectus pubic attachment',[(s*12,-49,h-41),(s*15,-62,h-20),(s*24,-80,h+22)],[10,14,16],[6,6,4])
  for i in range(3):
   r.tube(2,'Rectus costal slip '+str(i),[(s*(15+i*21),-83,J-202),(s*(16+i*21),-81,J-166),(s*(14+i*22),-80+6*f,J-139-14*i)],[10,9,6],[5,7,4])
  for i in range(5):
   r.tube(3,'External oblique slip '+str(i),[(s*(125-11*f+i*3),-31+i*13,J-155-21*i),(s*(111-7*f+i*4),-59+9*i,h+183-17*i),(s*(78+i*10),-66+13*i,h+96-21*i)],[9,13,7],[8,10,6],axis=[0,1,0])
  r.tube(3,'Erector',[(s*27,64,h-24),(s*40,85,h+122),(s*31,93-7*f,J-160),(s*19,68,J+27)],[12,29,23,8],[10,25,21,6])
 r.suffix=''
 # Fat redistributes over the actual uneven muscle bed; smoothing is proportional to subcutaneous thickness.
 from scipy.ndimage import gaussian_filter
 v=G(z-158,195)*(.86+.14*np.cos(t))
 v*=smooth((z+72)/86)*smooth((J-h-123-z)/109)
 target=(15+3*f)*adip*v
 def pad(x):
  thick=2.2+x
  blur=gaussian_filter(base,(1.1+2*adip,1.1+adip),mode='nearest')
  # maintain positive gap, fill the clefts under an increasingly thick layer
  return np.maximum(base+1.6,base+thick+(blur-base)*smooth(x/18))
 a=surface(base);b=surface(pad(target))
 r.sheet(4,'Subcutaneous trunk',a,b)
 def vol():
  _,v,t=r.d['Subcutaneous trunk'];return volume(v,t)
 ref=vol()
 if share:
  low=G(z-59,75)*G(m,1.01)
  def setvol(l):
   x=target*(1+2.85*share*low)*l
   b=surface(pad(x));b[:,:,2]-=27*share*low*smooth(x/24)
   del r.d['Subcutaneous trunk']
   r.sheet(4,'Subcutaneous trunk',a,b)
  lo=.1;hi=1.
  for _ in range(14):
   mid=(lo+hi)/2;setvol(mid)
   if vol()>ref:hi=mid
   else:lo=mid
 r.trace['abdomen']=[127,181,ref/1000,vol()/1000]
def chest(r):
 f=r.f;j=r.J;c=r.p;siz=c.get('bust',0);local=c.get('local',0);raiseA=r.frame in [90,116]
 for s in (1,-1):
  q=r.suffix='.L' if s==1 else '.R'
  A,E,W=[r.j[n+q] for n in ['ac','elbow','wrist']]
  a,e,w=np.array(r.cfg['tr'][str(r.frame)][str(s)]) if raiseA else (A,E,W)
  U=align(E-A,e-a);lift=(a-A)[2]/46
  B=lambda x,y,z:V(s*x,y,j+z)
  ac=abs(A[0]);sc=B(11,-66,-20)
  S=rot('y',-s*lift*31)@rot('x',-lift*11)
  blade=lambda x,y,z:a+S@(B(x,y,z)-A)
  edge=blade(ac-9,-16,31);scap=blade(ac-33,20,0)
  # Maintain SC distance, bridge the AC joint to the blade.
  initial=B(ac-9,-16,31)
  C=align(initial-sc,edge-sc);insert=sc+C@(initial-sc)
  r.tube(1,'Clavicle',[sc,sc+C@(B(54,-72,-12)-sc),sc+C@(B(ac-56,-36,0)-sc),insert],[9,7,6,10],[7,7,6,5],axis=[0,0,1])
  r.tube(1,'Acromion',[insert,edge+V(0,16,4),blade(ac-25,48,4),blade(52,92-9*f,-42)],[8,13,9,5],[6,6,6,3],axis=[0,0,1])
  r.tube(1,'Glenoid',[blade(ac-34,24,-23),scap,blade(ac-33,17,16)],[6,11,5],[9,14,7])
  r.tube(1,'Scapular blade',[blade(78,91-9*f,-162),blade(80,95-10*f,-115),blade(91,86-8*f,-57),blade(96,72-6*f,-25),scap],[4,28,52,55,9],[4,6,7,9,7],axis=[1,0,.3])
  r.tube(1,'Coracoid',[scap,blade(ac-38,-4,10),blade(ac-30,-25,0)],[7,8,5],axis=[0,0,1])
  r.blob(1,'Humeral head',a,[23,23,23])
  L=np.linalg.norm(e-a);hand=lambda x,y,z:a+U@(V(s*x,y,z))
  shaft=unit(E-A)
  H=lambda t,x=0,y=0:a+U@(t*shaft+V(s*x,y,0))
  r.tube(1,'Humerus',[H(t) for t in [0,26,68,L*.55,L-44,L-9,L+9]],[22,16,11,10,14,28,18],[21,19,12,11,14,17,11],axis=U[:,0])
  for k,dx in enumerate([-10,10]):
   r.tube(1,['Ulna','Radius'][k],[e+U@V(0,dx,0),.6*e+.4*w+U@V(s*7,dx*1.5,0),w+U@V(0,dx,0)],[12,7,9],[9,7,11],axis=U[:,0])
  # broad sternocostal sheet, wrapping around ribs and converging at humeral tendon
  X,Z=np.meshgrid(np.linspace(0,1,48),np.linspace(-1,1,36));blend=smooth((X-.46)/.54)
  tip=H(77,4,-10)
  wid=77-10*f
  px=(1-X)*8+X*ac
  pz=j-111+23*X+Z*(wid*(1-X**3)+9)
  py=-91+7*f+39*X**2+5*Z**2
  p=np.stack([s*px,py,pz],-1);p+=blend[...,None]*(tip-B(ac,-43,-88))
  p-=(X**4)[...,None]*(U@V(0,25,0))
  p[:,:,2]+=lift*25*X*(1-X)
  p[:,:,1]-=7*np.sin(X*np.pi)**2
  thick=(8+11*c.get('pec',1)*np.sin(X*np.pi))*(1-.69*Z**4)
  front=p-thick[...,None]*V(0,1,0)
  r.sheet(3,'Pectoral fan',p+V(0,6,0),front)
  r.tube(3,'Clavicular fibres',[sc,(sc+insert)*.5+B(0,-21,-j-25),p[26,38],tip],[10,23,15,4],[6,12,10,4],axis=[0,0,1])
  r.tube(3,'SCM',[B(57-5*f,17,169),B(42,-9,77),sc],[9,14,8],[8,13,8])
  r.tube(3,'Infraspinatus',[blade(57,95-8*f,-100),blade(98,94-8*f,-72),blade(ac-13,45,-17),H(12,8,18)],[17,31,19,5],[10,13,12,4],axis=[0,0,1])
  r.tube(2,'Pectoral tendon',[p[18,43],p[18,-1],tip],[9,8,4],axis=U[:,2])
  for name,start,t,dx,dy,radius in [('Anterior deltoid',insert,144,16,-5,23),('Posterior deltoid',blade(ac-48,60,-5),154,17,9,26),('Middle deltoid',edge,148,22,1,25)]:
   y={'Anterior deltoid':-23,'Middle deltoid':3,'Posterior deltoid':25}[name]
   r.tube(3,name,[start,H(22,29,y),H(74,27,y*.9),H(t,dx,dy)],[8,radius-6,radius,5],[8,22,24,7],axis=U[:,1])
  r.tube(2,'Deltoid tendon',[H(130,21,1),H(160,10)],[9,4],axis=U[:,1])
  for name,y in [('Biceps',-24),('Triceps',24)]:
   r.tube(3,name,[H(14,1,y*.75),H(L*.35,4,y),H(L*.57,0,y),H(L-.1*L,0,y*.82),H(L,0,y*.6)],[6,22,30,13,5],[5,20,24,12,5],axis=U[:,0])
  r.tube(3,'Trapezius',[B(8,36,110),B(25,61,44),blade(82,82,-21),edge],[12,33,41,9],[10,23,19,7],axis=[0,0,1])
  r.tube(3,'Latissimus',[V(s*44,68,r.h+55),B(88,81,-213),B(121,52,-138),H(66,0,13)],[38,45,32,6],[14,18,19,6],axis=[1,0,.2])
  for i in range(4):
   r.tube(3,'Serratus%d'%i,[B(111-10*f,-33,-121-24*i),B(148-15*f,10,-98-25*i),blade(83,79,-90-i*18)],[7,12,5],[7,6,4],axis=[0,0,1])
  # Breast on oblique thoracic wall. Distinct taper and axillary extension of the fat compartment.
  X,Z=np.meshgrid(np.linspace(0,1,52),np.linspace(0,1,63))
  x=1.5+(ac-8)*X*(.94+.06*np.sin(Z*np.pi))+.23*lift*X*(1-X)*ac
  z=-286+268*Z+17*X+98*X**4*(1-Z)**2+33*(1-X)**5*(1-Z)**2-25*Z**4*X**5
  p=np.stack([x*s,-86+7*f+42*X**2+12*((Z-.6)*2)**2,j+z],-1)
  p[:,:,2]+=lift*(5+17*X**2)*Z
  w0=.433+.074*siz;cx=.414+.16*Z+.031*siz
  g=(np.maximum(0,1-((X-cx)/w0)**2-((Z-.402+.039*siz)/(.39+.036*siz+Z*.25))**2))**1.48
  taper=np.sin(np.pi*X)**.56*np.sin(np.pi*Z)**.7
  from scipy.interpolate import LinearNDInterpolator
  from scipy.ndimage import gaussian_filter
  q=p.copy()
  sample=front.reshape(-1,3)
  yy=LinearNDInterpolator(sample[:,[0,2]],sample[:,1],fill_value=0)(p[:,:,0],p[:,:,2])
  anchor=-98+8*f+51*X**2+35*X**5+15*(Z-.52)**2
  # Keep a clearance based on the running muscle envelope, extending coverage toward the arm.
  from scipy.ndimage import minimum_filter
  support=np.minimum(yy,anchor)
  # Broad support over the muscle edge. Convolution uses the muscle side of the taper.
  ramp=minimum_filter(support,size=(7,5))
  q[:,:,1]=np.minimum(gaussian_filter(ramp,3.1)-2,minimum_filter(support,3)) - 1.3
  q[:,:,1]+=.8*(1-Z)**4-2.2*taper
  q[:,:,2]-=(4+3*siz)*g if f else 0
  if f:
   end=q-V(0,1,0)*(.9+(21+9*siz)*g)[...,None]
   r.sheet(5,'Glandular plate',q,end)
  else:end=q
  fat=1.6+taper*(6+3*f+local+10*G(X-.74,.19)*G(Z-.52,.26))+(12+4*siz if f else 0)*g
  # Turn the lateral tail onto the chest wall instead of a straight side cut.
  end[:,:,1]-=3.2*G(X-.62,.23)*G(Z-.6,.27) if not f else 0
  r.sheet(4,'Prepectoral fat',end,end-fat[...,None]*V(0,1,0))
  r.trace['shoulder'+r.suffix]=[a,e,w,sc,insert,edge,tip,lift]
 r.suffix=''
