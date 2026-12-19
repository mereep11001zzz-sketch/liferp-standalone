from anatomy import *
def palm(s):
 d=unit(A(s*.18,-.033,-1));p=unit(np.cross(d,A(0,1,0)))*-s;y=unit(np.cross(d,p))*s
 return np.array([p,y,d])
def appendages(r):
 f=r.f;H=r.H;j=r.j
 r.loft('Sacral plate',1,[(H+i,0,y,w,d) for i,y,w,d in [(-51,75,5,4),(0,66,26,9),(86,51,49,19)]],role=0)
 for s,t in [(1,'.L'),(-1,'.R')]:
  r.tag=t
  U,E,W,O,K,L=[j[n+t] for n in ('shoulder','elbow','wrist','hip','knee','ankle')]
  def a(x,y,z):return A(x*s,y,z)
  def pelvis(x,y,z):return O+a(x,y,z)
  r.loft('Iliac wing',1,[(H+h,s*(r.B+x),y,w,d) for h,x,y,w,d in [(-35,-14,38,12,15),(0,-7,10,23,32),(33,0,3,25,49),(74,-5,21,32,68),(103,-18,22,30,52),(121,-28,40,17,21)]],12,role=0)
  r.rail('Pubic ramus',1,[O,A(s*40,-58,H-26),A(s*4,-63,H-32)],[20,10,12],role=0)
  r.rail('Ischium',1,[O,A(s*58,38,H-69),A(s*15,-31,H-56)],[15,19,7],axis=[-s,0,-.16],role=0)
  r.bulb('Femoral head',1,O,(24,24,24),role=0)
  r.rail('Femur',1,[O,pelvis(31,-2,-28),pelvis(29,-8,-98),K+a(12,-6,164),K+a(1,0,53),K],[19,21,15,14,19,32],[18,21,16,14,22,29])
  for x in [-18,18]:r.bulb('Condyle'+str(x),1,K+a(x,5,2),(19,26,22))
  C=j['kneeCap'+t]=K+a(0,-32,5)
  r.bulb('Patella',1,C,(19,10,23),13)
  r.rail('Patellar tendon',2,[C,K+a(0,-33,-19),K+a(0,-27,-53)],[17,14,10],[7,7,6],12)
  r.belly('Gluteus medius',pelvis(-12,14,106),pelvis(32,3,-78),a(10,3,3),26,50,32,.48)
  r.belly('Gluteus maximus',pelvis(-66,55,49),pelvis(26,32,-146),a(-18,11,-3),66+4*f,46,37,.43)
  r.belly('Seat cushion',pelvis(-45,59,36),pelvis(-7,43,-138),a(-9,25,-9),59,34+4*f,30,.4,4)
  r.loft('Thigh septum',3,[(K[2]+(H-K[2])*q,s*(r.B*q+abs(K[0])*(1-q)+x),y,w,d) for q,x,y,w,d in [(-.04,0,-17,34,31),(.14,2,-15,47,48),(.35,6,-12,56,61),(.65,6,-4,63,75),(.88,0,-4,65,73),(1.05,-15,-3,48,55)]],26)
  for n,u,v,b,w,d in [
   ('RF',(-5,-42,70),(0,-35,18),(11,-30,2),34,26),('Vastus lateralis',(30,-8,-49),(13,-22,23),(22,-24,4),38,43),
   ('Vastus medialis',(2,-19,-96),(-14,-24,9),(-31,-21,-30),34,37),('Semitendinosus',(-45,38,-61),(-29,-2,-34),(-6,30,3),32,34),
   ('Biceps femoris',(-37,41,-48),(29,8,-23),(29,28,13),35,35),('Adductor magnus',(-71,-13,-47),(-16,9,62),(-16,12,2),32,46),
   ('Adductor longus',(-79,-52,-29),(-14,-4,122),(-9,-7,2),30,39)]:
   r.belly(n,pelvis(*u),K+a(*v),a(*b),w-2*f,d-2*f,25,.38)
  r.belly('Trochanteric fascia',pelvis(-6,2,94),K+a(32,-3,110),a(28,0,7),31,53,34,.35,3)
  r.belly('Pes anserinus',K+a(-41,1,113),K+a(-25,-13,-55),a(0,10,1),11,17,16,.56)
  r.rail('Tibia',1,[K,K+a(-1,1,-28),K+a(-3,-1,-67),L+a(-2,1,98),L,L+a(-21,-1,-9)],[30,34,23,12,21,8],[25,29,22,15,17,8],axis=L-K)
  r.rail('Fibula',1,[K+a(30,7,-20),K+a(26,10,-63),L+a(21,6,92),L+a(25,5,-10),L+a(24,4,-19)],[11,7,7,10,6])
  r.belly('Popliteal pad',K+a(0,11,59),K+a(0,8,-82),a(0,6,0),31,24,18,.55,3)
  r.rail('Crural fascia',3,[K,K+a(3,6,-58),K+a(2,19,-135),L+a(0,9,140),L+a(0,4,62),L],[34,39,42,32,25,24],[32,39,43,36,28,23],21)
  for x,h in [(17,0),(-15,26)]:r.belly('Gastrocnemius'+str(x),K+a(x,16,14),L+a(2,39,90-h),a(x*.34,26,16),27-f,32-f,22,.31)
  r.belly('Soleus',K+a(2,14,-69),L+a(1,43,-24),a(2,13,3),34,26,20)
  r.rail('Achilles',2,[L+a(0,37,135),L+a(0,37,61),L+a(0,41,14),L+a(0,47,-40)],[16,9,7,13],[13,8,6,11],13)
  r.belly('Anterior tibialis',K+a(19,-9,-32),L+a(-13,-19,-20),a(8,-4,4),18,24,16)
  r.belly('Peroneals',K+a(30,9,-35),L+a(20,13,-18),a(9,5,0),15,20,16)
  X=L[0];q=.915 if f else 1.
  j['ball'+t]=A(X+s*14,-131*q,24)
  def foot(u,x,z):return A(X+s*(x-u*.108),u*q,z)
  r.bulb('Calcaneus',1,foot(32,0,32),(23,26,21))
  r.bulb('Talus',1,foot(-6,0,51),(20,25,18))
  r.bulb('Heel pad',4,foot(36,0,21),(27,29,19),13)
  r.rail('Instep',3,[foot(y,0,z) for y,z in [(60,22),(29,36),(1,44),(-38,39),(-83,30),(-122,23),(-140,20),(-151,19)]],[14,27,30,33,38,45,43,29],[16,34,43,36,25,20,15,9],17,axis=[0,-1,0])
  for i,(dx,m,w) in enumerate([(-32,57,13),(-9,58,9),(10,51,8),(27,42,7),(42,28,6.2)]):
   r.rail('Metatarsal%d'%i,1,[foot(-23,.39*dx,39),foot(-96,.86*dx,25),foot(-133,dx,17)],[9,5,8])
   r.rail('Toe phalanges%d'%i,1,[foot(-128,dx,17),foot(-153,dx,16),foot(-128-m,dx,14)],[6,5,3],role=0)
   r.rail('Toe pad%d'%i,3,[foot(-128-m*u,dx,15-.9*u) for u in [0,.3,.62,.84,1]],w*A(.75,1,.95,.9,.39),A(9,10,9,10,5),4)
  for n,h in [('Ulna',11),('Radius',-11)]:r.rail(n,1,[E+a(1,h,7),E+a(0,h,-52),W+a(0,h,67),W+a(0,h,0)],[13,10,7,11])
  r.bulb('Elbow sheath',3,E+a(0,5,2),(31,31,52),19)
  r.rail('Antebrachial fascia',3,[E+(W-E)*u for u in (0,.17,.35,.69,.93,1.07)],[27,32,31,24,17,15],[26,35,35,28,23,22],22,axis=W-E)
  for n,x,y,b,c in [('Brachioradialis',12,-15,15,17),('Extensor group',12,12,21,22),('Flexor group',-15,-6,23,20)]:
   r.belly(n,E+a(x,y,24),W+a(x*.44,y,0),a(x*.35,y*.49,17),b,c,18,.41)
  P=palm(s)
  def hand(h,y,m):return W+A(m,y,h)@P
  r.rail('Metacarpal bed',3,[hand(h,0,0) for h in [-10,9,34,62,78,88]],[16,16,15,14,12,6],[22,27,36,39,38,31],10,axis=P[2])
  r.belly('Thenar',hand(4,-11,5),hand(63,-36,9),P[0]*6,12,17,11,.55)
  r.belly('Hypothenar',hand(9,14,5),hand(72,28,5),P[0]*3,10,13,9,.5)
  for i,(dx,h,m,w) in enumerate([(-28,78,75,8.2),(-8,82,82,8.3),(12,78,76,7.9),(31,70,62,7),( -31,31,67,10)]):
   def at(u):return hand(h+m*u*(.93 if f else 1),dx*(1+.27*u),1.5+5*u) if i<4 else hand(29+54*u,-26-45*u,9+19*u)
   r.rail('Ray%d'%i,1,[hand(4,dx*.5,1),at(0)],[6,6],role=0)
   for b,u in enumerate([0,.456,.76,1]):
    j['f%d.%d'%(i,b)+t]=at(u)
    if b:r.rail('Digit%d-%d'%(i,b),1,[prev,at(u)],[4,3],role=0)
    prev=at(u)
   r.rail('Pulp%d'%i,3,[at(u) for u in [-.05,.13,.42,.61,.76,.91,1.04,1.08]],w*A(.94,1,.94,.84,.88,.91,.69,.28),w*A(.95,1,.98,.84,.86,.89,.64,.22),4)
 r.tag=''

