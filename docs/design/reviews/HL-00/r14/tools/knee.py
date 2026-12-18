"""Posed patellar glide and posterior compression in the knee's bisector frame."""
from field import *
from scipy.spatial.transform import Rotation

def glide(theta):
 # Superior pole moves distally along the trochlea with flexion. This amount and
 # support radius are design variables, independent of the frame number.
 return 8.4*np.sin(theta*.55)

def bend(P,b,knee,rb,rc):
 q=P-b
 X,Y,H=q.T
 theta=max(0.,rc[0]-rb[0])
 slide=glide(theta)
 h=H-slide*S(-Y,2,39)*G(X,35)*G(H,51)
 # Skin on the convex side moves with the tendon: the front bevel of the patella
 # turns less sharply than the tibial tuberosity or the shaft of the femur.
 hinge=(rb+rc)*.5;delta=(rc-rb)*.5
 u=np.clip(h/124.,-1.,1.)
 f=u*(1.5-.5*u*u)
 p=Rotation.from_rotvec(hinge-f[:,None]*delta).apply(np.stack([X,Y,h],axis=1))
 if theta<1.e-8:return p+knee
 frame=Rotation.from_rotvec(hinge)
 F=frame.inv().apply(p)
 a=theta*.5
 co=np.cos(a);si=np.sin(a)
 front=S(-Y,-8,34)
 pat=S(108.-abs(h),0,76)*front
 # Anterior glide in a shallow groove; a small cap is supported by the kneecap.
 F[:,1]+=pat*(4.0*S(abs(h),8,32)-1.9*G(X,22)*G(h-3,21))*si
 # Posterior stations ray out from the crease between distal thigh and proximal calf.
 # Preserve a strictly increasing profile even near the flexion limit.
 v=np.clip(H/128.,-1.,1.)
 a0=abs(v);t=v*(1.22-.22*v*v)
 Z=H*co-np.minimum(Y,68)*si*t
 Y0=Y*(1+.82*(1/max(co,.55)-1))
 Y1=Y*co+abs(H)*si
 fossa=S(Y,-2,23)*S(abs(H),128.,100.)*S(theta,.0,1.)
 Yp=Y0+(Y1-Y0)*S(a0,-.09,.90)
 F[:,1]+=(Yp-F[:,1])*fossa
 F[:,2]+=(Z-F[:,2])*fossa
 return frame.apply(F)+knee
