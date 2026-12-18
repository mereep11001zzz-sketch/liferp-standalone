from structure import *
def compartments(r,s,A,B,a,b,RB,K,D,F,L):
 # Individual compartments between radial septa around the shaft. Anterior = 0.
 mass=r.p.get('quad',1)
 def bed(u,theta,mus=True):
  radius=P([0,.13,.37,.59,.76,.96],[36,42,56,62,62,37])(u)
  mid=G(u-.53,.29)
  height=mid*(9*np.cos(theta*2)+3*np.cos(theta)+3*np.sin(theta))
  ang=theta
  # anterior thigh peaks lateral to rectus, medial teardrop is lower
  bulge=sum(v*G(np.sin((ang-x)/2),.27)*G(u-h,.22) for x,h,v in [(1.1,.62,8),(-.77,.31,8),(.01,.64,8),(-1.68,.74,7),(2.36,.57,5)])
  sep=sum(3*G(np.sin((ang-x)/2),.083) for x in [-1.13,-.34,.40,1.92,3.10,4.24])
  return radius+height+(mass-1)*27*mid+bulge*(1 if mus else .48+.35*mass)-sep*mid*(1 if mus else .52*mass)
 # Re-express each medullary station in the femur frame, independent of flexion.
 v=(r.d['Femur'+r.suffix][1].reshape(-1,16,3)-b)@RB
 section=v.mean(1)
 H=((a-b)@RB)[2]
 def point(u,t,d,inner=False):
  if inner:
   # The deep face follows the asymmetric shaft, superficial septa fan out.
   tx=t+.42*np.cos(t-.32)*np.sin(u*np.pi)
   x=s*np.interp(u*H,section[::-1,2],section[::-1,0])+d*np.sin(tx)
   y=np.interp(u*H,section[::-1,2],section[::-1,1])-d*np.cos(tx)
   # undo the offset already applied by the interpolation of joint centres
   delta=(a-b)@RB;x-=s*delta[0]*u;y-=delta[1]*u
  else:
   x=12*u+d*np.sin(t);y=-3*np.sin(u*np.pi)-d*np.cos(t)
  return b+(a-b)*u[...,None]+np.stack([s*x,y,u*0],-1)@RB.T
 names=['Vastus medialis','Rectus femoris','Vastus lateralis','Biceps femoris','Semitendinosus','Adductor']
 edges=[-1.13,-.34,.4,1.92,3.1,4.24,2*np.pi-1.13]
 for i,name in enumerate(names):
  orig=[F(17,-25,-86),L(19,-49,74),F(53,-9,-32),L(-23,21,-51),L(-25,20,-51),L(-51,-35,-26)][i]
  ins=[K(-15,-37,27),K(2,-36,90),K(17,-36,30),D(35,9,-34),D(-25,0,-45),K(-22,3,67)][i]
  hi=[.74,.86,.85,.82,.81,.76][i];lo=[.118,.26,.19,.14,.135,.21][i]
  t,u=np.meshgrid(np.linspace(edges[i]+.012,edges[i+1]-.012,17),np.linspace(lo,hi,32))
  t+=.14*(u-.5)
  cap=bed(u,t)
  inside=19+5*G(u-.83,.15)+7*G(u-.14,.12)
  ring=point(u,t,cap);deep=point(u,t,inside,True)
  # Use the four corners of a curved septal section to approach the insertion.
  for mesh in [ring,deep]:
   taper=smooth((u-lo)/.115)*smooth((hi-u)/.123)
   centre=.5*(point(u,t*0+(edges[i]+edges[i+1])*.5,cap)+point(u,t*0+(edges[i]+edges[i+1])*.5,inside,True))
   muscle=.43+.57*taper
   mesh[:]=centre+(mesh-centre)*muscle[...,None]
  r.sheet(3,name,deep,ring)
  for end,anchor,n in [(0,ins,' insertion'),(-1,orig,' origin')]:
   pin=.5*(ring[end,8]+deep[end,8])
   r.tube(2,name+n,[pin,(pin+anchor)/2,anchor],[7,5,4],[5,3,4],axis=RB[:,0])
 u0=np.linspace(.085,.91,66);t,u=np.meshgrid(np.linspace(-np.pi,np.pi,101),u0)
 thick=r.p.get('thigh_fat',11+4*r.f)*(.44+.56*np.sin(np.pi*u))*(1+.19*np.sin(t)-.19*np.cos(t))
 outer=bed(u,t,False)
 r.sheet(4,'Thigh superficial layer',point(u,t,bed(u,t)+.35),point(u,t,np.maximum(outer+thick,bed(u,t)+1.15)))
