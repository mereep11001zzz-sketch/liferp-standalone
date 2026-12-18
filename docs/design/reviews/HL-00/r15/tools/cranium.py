from structure import *
def head(r):
 f=r.f;h=r.H;cam=r.cfg['ctrl'].get(str(r.frame),{})
 smile=cam.get('smile',0);blink=cam.get('blink',0);open_=cam.get('jaw',0)
 W=23 if f else 25
 X=(30.7 if f else 32.4)+r.p.get('orbit',0);Y=-76.6 if f else -78
 J=r.p.get('jaw',0);N=r.p.get('nose',0)
 hinge=r.j['jaw']
 def jaw(q):return (q-hinge)@rot('x',10.8*open_).T+hinge+V(0,-2,-2)*open_
 def B(x,y,z):return V(x,y,h+z)
 # Calvaria: front retreats above brow, occipital prominence behind foramen.
 z=[-65,-50,-31,0,24,60,89,108,116] if f else [-68,-49,-34,0,26,68,94,115,123]
 rx=[19,45,57,64,67,65,54,33,4] if f else [24,49,63,69,73,69,58,36,4]
 ry=[23,49,60,67,86,88,77,48,7] if f else [26,54,66,69,89,91,79,52,8]
 t,u=np.meshgrid(np.linspace(0,2*np.pi,80,endpoint=False),np.linspace(z[0],z[-1],64))
 y=P(z,[39,44,42,29,13,15,19,15,13])(u)
 r.add(1,'Cranial vault',np.stack([P(z,rx)(u)*np.cos(t),y+P(z,ry)(u)*np.sin(t),h+u],-1),faces(64,80))
 r.tube(3,'Deep flexors',[B(0,6,-51),B(0,3,-122),B(0,14,-203)],[20,23,22],[15,18,21])
 r.tube(1,'Occipital articulation',[B(0,20,-53),B(0,20,-34)],[21,27],[25,32])
 r.tube(3,'Nuchal extensors',[B(0,40,-52),B(0,45,-97),B(0,58,-185)],[39,41,49],[17,22,23])
 r.tube(1,'Nasal bridge',[B(0,-78,20),B(0,-86,6),B(0,-97,-15)],[12,7,5],[6,6,4])
 r.tube(5,'Septal cartilage',[B(0,-95,-12),B(0,-100-N*.55,-26),B(0,-105-N,-39)],[5,6,3],[5,7,5])
 z0=-60 if f else -63
 for s in [1,-1]:
  r.suffix='.L' if s>0 else '.R'
  b=lambda x,y,z:B(s*x,y,z)
  r.j['eye'+r.suffix]=eye=b(X,Y,0)
  # flared orbital walls, open anteriorly
  t,u=np.meshgrid(np.linspace(0,2*np.pi,61),np.linspace(0,1,10))
  def socket(d):
   a=(5+16*u+d)*np.cos(t);v=(5+13*u+d)*np.sin(t)
   return np.stack([s*(X+a-7*(1-u)),Y+47-48*u+.26*a,h+v+3*(1-u)],-1)
  r.sheet(1,'Orbital walls',socket(0),socket(3.1))
  r.tube(1,'Zygomatic arch',[b(51,-65,-8),b(60,-55,-18),b(65,-25,-19),b(61,1,-9)],[9,9,4,8],[9,8,5,9])
  r.tube(1,'Maxilla',[b(46,-65,-19),b(28,-69,-32),b(20,-66,-48),b(10,-72,z0+9)],[10,15,16,12],[9,13,17,10])
  r.tube(1,'Frontal process',[b(7,-71,-28),b(11,-74,-7),b(12,-76,14),b(37,-70,21),b(56,-62,11)],[7,4,7,8,7],[7,6,8,8,7],axis=[0,1,0])
  angle=b(45+J*.6-4*f,-15,-78+3*f)
  r.tube(1,'Mandible',jaw(np.array([b(50,-3,-21),b(47+J*.4,-8,-43),angle,b(33+J*.6,-46,-83),b(17,-71,-90),b(-1,-79,-91)])),[7,9,11,10,9,9],[7,12,12,12,13,13],axis=[0,1,.42],m=22,steps=35)
  for lower in [0,1]:
   pts=[b(x,-76+.038*x*x,z0+(-9 if lower else 9)) for x in range(0,34,3)]
   row=jaw(np.array(pts)) if lower else np.array(pts)
   r.tube(1,'Dental arch '+str(lower),row,5,6,axis=[0,0,1])
   for i,x in enumerate([3.2,9.3,15.,20.,24.,27.,30.]):
    c=b(x,-78+.04*x*x,z0+(-4.6 if lower else 4.6))
    r.blob(1,'Tooth %d.%d'%(lower,i),jaw(c) if lower else c,[2.9,3.8,4.3])
  corner=b(W+smile*3.5,-85+smile*2,z0+smile*5.7-open_*2)
  r.tube(3,'Masseter',[b(54,-48,-20),b(54+J*.3,-31,-43),jaw(angle)],[7,11,7],[16,20,13])
  r.tube(3,'Zygomaticus',[b(53,-62,-17),b(43,-78-smile*2,-34+3*smile),corner],[4,6,3],[4,5,3])
  r.tube(3,'Buccinator',[b(37,-39,-51),b(34,-66,-48),corner],[9,12,5],[8,7,4])
  r.tube(4,'Malar fat',[b(48,-70,-22),b(38,-74-2*smile,-32+smile*3),b(34,-70,-51+smile)],[10,17,9],[6,12,8])
  r.tube(5,'Ala',[b(3,-105-N,-32),b(10,-101-N*.55,-35),b(15,-93,-38),b(10,-90,-41)],[4,5,4,3],[5,5,4,3],axis=[0,1,0])
  r.blob(5,'Ear attachment',b(61-3*f,2,-12),[10,8,20])
  def helix(a):return b(71-3*f+.31*13*np.cos(a),7+13*np.cos(a)+6*np.sin(a),-8+30*np.sin(a))
  r.tube(5,'Helix',[helix(t) for t in np.linspace(-1.65,3.5,24)],3.3,3.1,steps=45)
  r.tube(5,'Concha',[b(65,-1,-31),b(68,5,-8),b(69,12,14)],[4,5,3],[6,10,7])
  r.tube(5,'Antihelix',[b(69,1,-21),b(73,10,-8),b(70,7,9)],2.3)
  r.blob(6,'Globe',eye,[12.05]*3)
  # Upper / lower supports sweep over one fixed sphere. Entire margin follows the same meridians.
  x,t=np.meshgrid(np.linspace(-1,1,65),np.linspace(0,1,10))
  arch=(1-x*x)**.81;dx=x*13.4
  common=1.18*x-2.1*arch
  for sign,word in [(1,'Upper'),(-1,'Lower')]:
   lip=common+(1-blink)*arch*((7.4 if sign==1 else -2.25)+smile*(.17 if sign==1 else 1.24))
   z=lip*(1-t)+t*(sign*(13.9-5*x*x)+x)
   y=Y-np.sqrt(np.maximum(.39,12.62**2-dx**2-z**2))
   surface=np.stack([s*(X+dx),y,h+z],-1)
   r.sheet(5,word+' tarsal support',surface,surface-V(0,1,0)*(1.8+.5*t)[...,None])
   # Medial and lateral fibres follow the orbital arc. Keep a radius for the muscle belly
   # as well as the globe at every aperture, including the return phase.
   track=surface[-3,::2]-V(0,2.6,0)
   radius=np.linalg.norm(track-eye,axis=1)
   track=eye+unit(track-eye)*np.maximum(radius,15.35)[:,None]
   r.tube(3,word+' orbicularis',track,1.45,1.55,axis=[0,1,0],steps=49)
   start=b(0,-92,z0+sign*3.1)
   if sign<0:start=jaw(start)
   # One shared oral fissure in neutral. The lower insertion follows the jaw.
   xc,T=np.meshgrid(np.linspace(0,1,37),np.linspace(0,1,12))
   edge=b(0,-93,z0)
   endpoint=edge if sign>0 else jaw(edge)
   line=endpoint+xc[...,None]*(corner-endpoint)
   line[:,:,1]-=3.2*np.sin(xc*np.pi)
   line[:,:,2]+=smile*2*xc*(xc-1)
   z=sign*T*((6.4+1.2*np.sin(xc*np.pi*2))*(1-xc**2)+.48)
   surface=line+z[...,None]*V(0,0,1)-np.sin(T*np.pi)[...,None]*V(0,2.7,0)
   surface[:,:,2]+=sign*.012
   r.sheet(5,word+' vermilion',surface,surface+V(0,3.4,0))
   r.tube(3,word+' orbicularis oris',[start+V(0,5,sign*4),.5*(corner+start)+V(0,3,sign*4),corner],[3.8,4.2,2.6],axis=[0,0,1])
  for j in [-1,1]:
   r.tube(2,'Canthal '+str(j),[b(X+j*13.4,Y-.62,j*1.18),b(X+j*20,Y+j*5,j*1.1)],1.3,axis=[0,0,1])
  r.trace['face'+r.suffix]=[eye,corner,jaw(angle)]
 r.suffix=''
 r.blob(5,'Tongue',jaw(B(0,-45,z0-7)),[21,29,7])
