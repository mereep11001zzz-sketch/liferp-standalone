from anatomy import *
def core(r):
 H,J,f,c=r.H,r.J,r.f,r.p;B,R,D=r.B,r.rib,r.D
 # Longitudinal stations tied to both pelvic brim and thoracic inlet.
 z=lambda u:H+u*((J-H)/500 if u>0 else 1)
 def spinal(t):return 47+G(t-326,132)*20-G(t-111,100)*13
 for i,t in enumerate(np.linspace(38,604,26)):
  y=spinal(t);a=17-t/110
  r.loft('Centrum%02d'%i,1,[(z(t)+dz,0,y,w*a,w*a*.88) for dz,w in [(-10,1),(-3,.9),(9,1)]],6,role=0)
  r.rail('Neural arch%02d'%i,1,[(0,y+7,z(t)),(0,y+24,z(t)),(0,y+35,z(t)-5)],[10,9,4],role=0)
 # Depth and width evolve independently. The abdominal cavity stays fixed in composition trials.
 rib=[(-314,.52,.54,22),(-260,.83,.81,19),(-202,.963,.977,11),(-142,1,1,7),(-83,.963,.973,5),(-36,.86,.87,6),(0,.69,.74,9),(23,.41,.43,11)] if f else [(-336,.49,.51,19),(-275,.86,.86,14),(-224,.955,.95,10),(-153,1,1,6),(-105,.991,.992,6),(-53,.945,.938,10),(-4,.72,.73,14),(20,.36,.46,14)]
 r.loft('Thoracic space',3,[(J+t,0,y,w*R*.88,d*D*.89) for t,w,d,y in rib],12,role=0)
 r.loft('Costal wall',2,[(J+t,0,y,w*R,d*D,2.16) for t,w,d,y in rib],29,count=64)
 r.rail('Sternum',1,[(0,-64,J+10),(0,-76,J-35),(0,-D+12,J-140),(0,-D+14,J-191)],[17,14,12,7],[8,7,5,3],9)
 belt=[(-92,23,24,0),(-60,78,61,-1),(0,114,82,0),(53,126,89,0),(98,119,85,1),(161,106,79,3),(205,107,82,9),(279,119,86,15),(339,99,68,13)] if f else [(-100,26,28,-5),(-69,85,63,2),(0,114,85,3),(69,120,90,5),(144,119,88,10),(208,122,91,12),(263,130,96,11),(338,106,74,15)]
 side=np.array([z(t) for t,*_ in belt])
 rows=[(z(t),0,y,w+c['basin']*.52*G(t-39,105),d+c['depth']*S(t,143,261),2.2) for t,w,d,y in belt]
 front=P(side,[y-d for _,_,y,_,d,_ in rows])
 r.loft('Abdominal cavity',3,[(h,0,y,.90*w,d*.88) for h,_,y,w,d,_ in rows],11,role=0)
 r.loft('Transversus',2,rows,26,count=76)
 r.loft('Neck core',2,[(J+t,0,y,w-4*f,d-5*f) for t,w,d,y in [(-50,79,64,19),(12,61,55,13),(54,50,47,14),(92,49,44,21),(123,52,45,23),(150,47,44,21)]],24)
 r.loft('Pelvic diaphragm',3,[(H+t,0,y,w,d) for t,y,w,d in [(-86,1,11,13),(-53,1,59,44),(0,7,89,68),(65,8,68,59)]],13)
 for s in [1,-1]:
  t=r.tag='.L' if s==1 else '.R';A0=r.j['shoulder'+t];E=r.j['elbow'+t];W=r.j['wrist'+t]
  C=r.j['SC'+t];Q=r.j['AC'+t];ax=unit(E-A0);sp=r.sp
  def tr(x,y,h):return A(x*s,y,J+h)
  def shift(p,x,y,h):return p+A(s*x,y,h)
  r.rail('Clavicle',1,[C,tr(47,-70,9),tr(100,-57,13),tr(sp-38,-26,25),Q],[9,7,6,7,11],b=10,axis=A(s,0,0))
  r.loft('Scapular blade',1,[(J+h,x*s,y,w,d) for h,x,y,w,d in [(-152,78,83,6,4),(-120,80,88,20,8),(-66,97,83,40,10),(-30,103,69,42,9),(-7,sp-40,34,24,9),(3,sp-29,18,12,8)]],10)
  r.rail('Acromion',1,[tr(56,82,-30),tr(sp-40,50,13),Q],[8,10,9],b=7)
  for a in range(12):
   h=-4-22*a;w=R*np.interp(h-48,*[np.array(u) for u in zip(*[(e[0],e[1]) for e in rib])])-8
   d=D*np.interp(h-46,*[np.array(u) for u in zip(*[(e[0],e[2]) for e in rib])])-6
   theta=np.linspace(.15,2.93-.9*S(a,7,11),20)
   path=[tr(w*np.sin(i),9+d*np.cos(i),h-12*np.sin(i)-(32+2*a)*i/2.94) for i in theta]
   path[0]=tr(11,61,h)
   for j,part in enumerate([path[:11],path[10:]]):r.rail('Rib%02d.%d'%(a,j),1,part,4.6,5.3,b=6,role=0,axis=part[-1]-part[0],count=12)
  r.belly('SCM',tr(46,2,r.I-J-60),C,(s*5,-1,-6),12,11,23,.45)
  r.belly('Cervical fascia',tr(33,26,116),tr(55,21,-31),(4*s,1,-2),27-4*f,40,26,.31,3)
  r.belly('Trapezius upper',tr(17,48,123),Q,(6*s,1,-21),29-5*f,21,34,.37)
  r.belly('Trapezius middle',tr(16,71,-192),tr(121,80,-11),(s*7,0,0),45,18,27,.42)
  r.belly('Erector spinae',A(31*s,68,H-16),tr(29,81,-42),(s*9,0,0),29,29,30,.54)
  r.belly('Infraspinatus',tr(59,83,-78),tr(sp+3,19,3),(6*s,13,4),30,21,24)
  r.belly('Latissimus',A(s*62,65,H+59),tr(sp-1,21,-64),(s*4,27,11),36,22,26,.36)
  r.belly('Teres major',tr(84,86,-127),tr(sp+11,18,-68),(13*s,-1,2),19,20,19)
  r.belly('External oblique',tr(R-22,-18,-201),A(s*(B+5),-24,H+10),(4*s,-8,3),28,32,30,.6)
  r.belly('Thoracolumbar fascia',tr(R-48,54,-187),A(s*(B-5),50,H+14),(1*s,-1,1),34,38,27,.68,3)
  r.belly('Serratus',tr(R-45,29,-61),tr(R-38,-50,-224),(s*23,13,18),26,22,21)
  depth=1+(.56*c['rectus'])
  def inscription(h,p):
   return -(2.8+1.7*c['rectus'])*sum(G(h-z(q)-s*2-(np.cos(p)*3),8.2) for q in [128,194,251])*(.5-.5*np.sin(p))
  r.loft('Rectus abdominis',2,[(z(q),s*x,front(z(q))+4,w,b*depth,2.5) for q,x,w,b in [(-43,14,11,7),(10,23,20,11),(71,31,27,11),(128,33,29,12),(188,34,30,14),(251,36,33,14),(308,41,33,11),(332,46,20,5)]],16,mod=inscription,steps=121,count=56)
  for j,h in enumerate((128,194,251)):r.rail('Rectus intersection%d'%j,2,[A(s*x,front(z(h))-4,z(h)+s*2+.1*(x-30)) for x in [6,36,62]],2.2,4,role=0)
  for j,origin in enumerate([-55,-102,-151,-185]):
   path=[]
   for v in np.linspace(0,1,17):
    x=9+(sp+14)*v;y=-D+11+v*v*(D-30)-6*np.sin(np.pi*v)
    path.append((x,y*s,J+origin*(1-v)+(-62-4*j)*v,(8+11*np.sin(np.pi*v))*(1-.48*v**4)*(.74 if f else 1),30+4*np.sin(np.pi*v)-25*v**3))
   r.loft('Pectoral fan%d'%j,2,path,21,np.array([[0,s,0],[0,0,1],[s,0,0]]))
  r.belly('Subclavius',C,Q,(0,-11,-2),29,24,26,.52)
  r.belly('Clavicular pec',C,tr(sp+20,-27,-64),(s*7,-18,-8),26,23,27,.38)
  r.rail('Pectoral tendon',2,[tr(sp-24,-46,-72),tr(sp+22,-16,-76)],[8,5],[17,10],9)
  # Oblique support footprint and independent superficial compartment.
  if f or c['chest']>0:
   k=c['chest'] if f else -1.25+.32*c['chest']
   for extra in [0,1]:
    n=unit(A(s*(.28+.052*k),-1,-.21-.096*k));lat=unit(A(1,s*(.28+.052*k),0));up=np.cross(n,lat);M=np.stack([lat,up,n])
    foot=tr(75+4*k,-D+13,-145-11*k) if r.k[1]=="p" else tr(69+3*k,-D+15,-138-10*k);rows=[]
    for u in np.linspace(0,1,25):
     t0=foot+n*(-22+(65+18*k+extra*(9+3*k))*u)+up*(29*(1-u)**2-(14+5*k)*u)
     x,y,h=M@t0;v=np.sqrt(1.003-u**(1.94+.10*k))
     rows.append((h,x,y,(67+10*k+extra*7)*v,((108+13*k+4*extra)*v*(1-.34*u) if r.k[1]=="p" else (91+13*k+6*extra)*v*(1-.25*u))))
    r.loft('Mammary cushion' if not extra else 'Mammary fat',3+extra,rows,25 if r.k[1]=="p" else 27,M,count=52)
   r.belly('Anterior axillary fascia',tr(98,-61,-125),tr(sp+8,-25,-60),(3*s,-2,0),22,15,21,.53,3)
  r.bulb('Humeral head',1,A0,(22,22,24),10)
  def arm(x,y,t):return A0+(E-A0)*t+A(s*x,y,0)
  r.rail('Humerus',1,[arm(x,y,u) for u,x,y in [(0,1,0),(.12,3,-1),(.47,0,3),(.81,-2,4),(.94,0,5),(1,0,1)]],[21,14,11,14,22,25],[19,15,11,13,16,14],9)
  r.belly('Middle deltoid',tr(sp-19,-8,23),arm(12,-2,.51),((21 if r.k[1]=="p" else 17)*s,1,6),(40 if r.k[1]=="p" else 36)-3*f,(41 if r.k[1]=="p" else 39)-4*f,26,.40)
  r.belly('Posterior deltoid',tr(sp-45,53,0),arm(10,11,.47),(s*27,3,3),29,34,21,.43)
  r.belly('Anterior deltoid',tr(sp-44,-34,13),arm(6,-11,.46),(s*19,-14,7),34,32,21,.36)
  # Only these three fascicles respond to flex / left. Their tendinous ends retain their radii.
  for group,xy,thick,shift in [('Biceps long',(8,-24),(20,24),.54),('Biceps short',(-12,-20),(19,23),.48),('Brachialis',(-3,-7),(25,18),.63)]:
   mag=c['flex']+(s==1)*c['left']
   x,y=xy;w,d=thick;u=np.linspace(0,1,19)
   p=([tr(sp-18,-16,10),shift] if group=='Biceps long' else [tr(sp-37,-28,0),shift] if group=='Biceps short' else [arm(1,-4,.31),shift])
   stop=shift_end=shift
   end=E+(W-E)*(.075 if group=='Brachialis' else .126)+A(s*(2 if group=='Brachialis' else -6),-7,1)
   v=.2+.8*G(u-shift,.31)*S(u,0,.28)*S(u,1,.82)
   q=np.outer(1-u,p[0])+np.outer(u,end)
   target=arm(x,y,shift);q+=np.outer(np.sin(np.pi*u),target-((1-shift)*p[0]+shift*end))
   gain=(1-.086*f)*(1+.57*mag*np.sin(np.pi*u)**2)
   r.rail(group,2,q,v*w*gain,v*d*gain,13,axis=end-p[0])
   r.rail(group+' tendon',2,q[-4:],np.linspace(6,3,4),b=6,role=0)
  r.belly('Triceps long',tr(sp-27,22,-9),arm(-4,17,1.035),(s*-1,16,4),28-3*f,24-2*f,19,.28)
  r.belly('Triceps lateral',arm(10,12,.18),arm(8,16,1.028),(s*10,13,2),22,22,16,.34)
  r.belly('Triceps deep',arm(-6,6,.23),arm(-8,14,1.03),(-3*s,13,1),24,20,21,.33)
 r.tag=''

