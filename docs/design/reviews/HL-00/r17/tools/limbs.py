from forms import *
def limbs(r):
 c=r.c;f=r.f;H=r.h;M=c['upper']-1;T=c['quad']-1
 r.form(1,'Sacrum',[(H+z,0,y,rx,ry) for z,y,rx,ry in [(-37,50,8,8),(0,72,21,12),(60,62,49,19),(97,46,39,18)]],10)
 r.form(3,'Pelvic floor',[(H+z,0,y,rx,ry) for z,y,rx,ry in [(-82,5,8,12),(-71,4,27,30),(-51,6,52,56),(0,14,107,78),(61,11,113,76),(98,3,81,44)]],17)
 for s in [1,-1]:
  tag=r.tag='.L' if s>0 else '.R'
  A,E,W,U,K,D=[r.j[n+tag] for n in ['shoulder','elbow','wrist','hip','knee','ankle']]
  R=lambda p,x,y,z:p+a(s*x,y,z)
  h=lambda x,y,z:R(U,x,y,z)
  k=lambda x,y,z:R(K,x,y,z)
  b=lambda x,y,z:R(A,x,y,z)
  r.form(1,'Ilium',[(H+z,s*(abs(U[0])+x),y,rx,ry) for z,x,y,rx,ry in [(-4,-8,4,17,23),(29,-11,7,26,33),(68,-9,21,43,47),(110,10,11,34,59),(131,21,6,18,37),(139,16,6,8,9)]],9)
  r.arc(1,'Ischial ramus',[h(-11,9,4),h(-23,24,-47),h(-40,14,-62),a(s*8,-48,H-54)],[14,17,10,8],b=10)
  r.arc(1,'Pubis',[a(s*5,-53,H-51),a(s*25,-49,H-24),h(-15,-12,5)],11)
  r.oval(1,'Femoral head',U,[21]*3)
  r.arc(1,'Neck',[U,h(24,0,-13),h(37,1,-38)],[15,14,19])
  r.arc(1,'Femur',[h(42,2,-16),h(36,3,-57),h(24,-9,-154),k(7,-8,122),k(0,0,47),k(0,-3,10)],[12,18,14,13,21,30],[10,18,14,13,19,16],axis=[0,0,1])
  for l in [-1,1]:r.oval(1,'Condyle'+str(l),k(l*17,1,1),(17,24,19),10)
  pat=k(0,-36,5);r.j['patella'+tag]=pat
  r.form(1,'Patella',[(pat[2]+z,pat[0],pat[1]+y,rx,ry) for z,y,rx,ry in [(-22,4,4,3),(-9,1,16,9),(8,0,20,10),(20,4,11,6)]],12)
  # Adductor mass, gluteal fan and thigh fascicles overlap in staggered oblique sections.
  r.bundle('Gluteus medius',h(6,13,113),h(44,6,-41),31,46,(s*3,2,-1),31)
  r.form(2,'Gluteus maximus',[(H+u,s*(x+.28*c['pelvis']),y,w,dep+f*3,2.15) for u,x,y,w,dep in [(-177,99,29,13,12),(-123,88,47,45,26),(-85,72,64,63,38),(-36,69,74,66,44),(8,69,76,67,45),(56,65,70,53,34),(99,54,61,33,19),(116,48,47,13,9)]],24)
  r.form(4,'Gluteal mantle',[(H+u,s*(x+.28*c['pelvis']),y,w,dep+f*3) for u,x,y,w,dep in [(-142,77,39,27,14),(-90,69,69,58,32),(-29,65,85,61,38),(44,63,77,53,31),(92,63,60,28,17)]],22)
  r.bundle('Gluteal transition',h(-44,59,37),k(7,29,168),45,41,(s*14,10,0),31,.33)
  r.bundle('Deep rotators',a(18*s,46,H+19),h(37,25,-60),37,40,(0,11,0),16)
  r.bundle('Tensor fasciae latae',h(25,-34,89),h(54,-10,-139),20,26,(6*s,0,0),19)
  # Fan around the inferior ramus and linea aspera
  inner=c['inner']
  for n,rows in [('Adductor magnus',[(48,69,1,8,11),(111,66,0,19,26),(197,61,9,31,40),(259,60,10,38,46),(318,53,12,37,43),(359,40,17,26,34),(386,26,20,11,13)]),
                 ('Adductor longus',[(175,78,-6,8,10),(237,62,-14,26,31),(290,53,-22,34,32),(334,44,-28,30,29),(370,29,-37,16,16),(393,16,-42,7,7)]),
                 ('Gracilis', [(-32,60,-17,4,6),(47,52,-19,7,8),(140,41,-17,10,13),(244,27,-22,12,16),(306,23,-26,13,15),(356,19,-33,9,12),(382,12,-40,5,6)])]:
   r.form(2,n,[(K[2]+u*(H-K[2])/420,s*(x+(4 if f else 0)+.23*c['pelvis']),y,w+inner*G(u-262,81)*3,depth+inner*G(u-260,103)*7) for u,x,y,w,depth in rows],13)
  r.bundle('Pubic enthesis',h(-abs(U[0])+17,-51,-24),h(-abs(U[0])+41,-35,-106),9,12,(-2*s,2,0),7,.42)
  def muscle(n,rows,b):
   q=[]
   for t,x,y,w,d in rows:
    p=t*U+(1-t)*K+a(s*x,y,0)
    q.append((p[2],p[0],p[1],w*(1+.29*T),d*(1+.36*T),2.15))
   r.form(2,n,q,b)
  muscle('Vastus lateralis',[(.008,23,-6,13,18),(.17,28,-12,23,34),(.37,35,-19,30,43),(.61,41,-21,31,44),(.83,39,-16,28,39),(.96,39,-6,13,20)],24)
  muscle('Vastus medialis',[(.004,-18,-12,10,15),(.125,-20,-25,22,27),(.24,-18,-26,28,32),(.45,-13,-27,29,35),(.7,-4,-27,24,29),(.89,11,-20,12,17)],18)
  muscle('Rectus femoris',[(.08,1,-32,15,8),(.22,6,-43,20,16),(.47,7,-49,30,26),(.67,8,-51,32,27),(.87,10,-48,26,20),(1.04,15,-40,18,13),(1.21,17,-37,7,6)],18)
  muscle('Biceps femoris',[(-.06,32,14,8,9),(.12,25,21,14,17),(.38,22,29,30,31),(.62,15,28,34,39),(.84,-4,30,24,27),(.94,-16,27,11,14)],22)
  muscle('Semimembranosus',[(-.04,-28,10,8,9),(.12,-24,22,18,21),(.4,-19,26,28,36),(.62,-11,30,39,39),(.87,-16,24,26,28),(.98,-24,19,14,14)],22)
  r.arc(2,'Quadriceps tendon',[k(3,-36,82),k(0,-38,46),R(pat,0,0,11)],[21,18,16],[9,7,5],13)
  r.arc(2,'Patellar tendon',[R(pat,0,0,-13),k(0,-28,-57)],[10,7],[7,6],13)
  r.oval(3,'Infrapatellar pad',k(0,-20,-22),(33,18,31),21)
  r.oval(1,'Lateral malleolus',R(D,23,3,-7),(10,13,16),8)
  r.oval(3,'Popliteal bed',k(0,13,1),(34,23,45),20)
  r.arc(1,'Tibia',[k(0,0,-19),k(0,-1,-38),k(0,-9,-90),.44*K+.56*D+a(-5*s,-10,0),R(D,-4,0,47),D],[33,34,19,13,15,22],[23,27,19,14,16,22],12)
  r.arc(1,'Fibula',[k(34,6,-34),k(29,6,-87),R(D,18,2,33),R(D,23,2,-12)],[9,6,6,9],b=9)
  r.oval(1,'Medial malleolus',R(D,-23,-5,4),(10,13,15),7)
  for l in [-1,1]:
   r.bundle('Gastrocnemius '+str(l),k(l*22,22,19),R(D,l*6,26,94),27-2*f,29-3*f,(0,15,24),23,.30)
  r.bundle('Soleus',k(8,13,-63),R(D,1,22,39),36-3*f,23,(s*4,5,-1),20,.42)
  r.bundle('Anterior tibialis',k(23,-12,-45),R(D,0,-18,0),20,19,(s*2,-6,0),17,.36)
  r.bundle('Peroneals',k(31,8,-43),R(D,18,5,-6),15,19,(s*2,2,-1),15,.41)
  r.arc(2,'Achilles',[R(D,0,25,126),R(D,1,29,40),R(D,0,32,-39)],[14,9,12],[11,10,11],16)
  feet(r,D,s)
  # Distinct proximal insertion sheets and upper limb paths
  r.oval(1,'Humeral head',A,[23,23,24],11)
  u=unit(E-A);r.arc(1,'Humerus',[A,A+32*u,A+157*u,E-u*43,E-6*u,E+u*11],[22,17,11,15,28,17],[21,18,11,15,17,12],11)
  r.bundle('Deltoid acromial',b(-21,-8,28),A+u*165+a(s*13,-3,0),44+9*M-6*f,45+9*M-4*f,(s*25,-1,14),22,.34)
  r.bundle('Deltoid rear',b(-52,54,-6),A+u*161+a(s*12,1,0),32+9*M,37+6*M,(28*s,4,0),20,.27)
  r.bundle('Deltoid anterior',b(-41,-33,7),A+u*143,31+6*M,31+5*M,(21*s,-13,5),22,.28)
  r.arc(2,'Deltoid tendon',[A+u*122+a(s*17,0,0),A+u*166],[15,7],b=13)
  r.bundle('Biceps',b(5,-16,-15),R(E,0,-18,-17),32+8*M-4*f,28+10*M-3*f,(0,-5,-15),20,.31)
  r.bundle('Triceps',b(-6,19,-9),R(E,3,16,-11),36+9*M-5*f,27+7*M-3*f,(s*4,4,-8),22,.34)
  r.bundle('Brachialis',A+u*90,R(E,0,-4,-10),35+6*M-4*f,27+7*M,(s*4,1,0),21,.55)
  for i in [-1,1]:
   r.arc(1,'Radius' if i<0 else 'Ulna',[R(E,0,i*9,0),.55*E+.45*W+a(s*3,i*14,0),R(W,0,i*11,0)],[13,7,11],[11,7,12],11)
  r.oval(1,'Olecranon',R(E,0,14,3),(17,14,14),10)
  r.bundle('Flexors',R(E,-13,-2,14),R(W,-6,0,-13),24+5*M-2*f,32-3*f,(-5*s,2,34),25,.44)
  r.bundle('Extensors',R(E,17,0,10),R(W,5,5,-7),20+5*M,28-3*f,(1*s,0,39),24,.41)
  r.bundle('Brachioradialis',E-61*u,R(W,0,-16,-3),17,18,(6*s,-17,37),25)
  hands(r,W,s)
 r.tag=''
def feet(r,D,s):
 f=r.f;size=.926 if f else 1.
 def p(x,y,z):return a(D[0]+s*x*size,D[1]+y*size,z)
 r.oval(1,'Talus',p(0,-7,55),(24,33,24),15)
 r.oval(1,'Heel bone',p(0,19,36),(23,35,22),13)
 r.oval(4,'Heel pad',p(0,15,22),(27,34,19),13)
 r.arc(1,'Tarsal bridge',[p(0,-9,49),p(-5,-39,47),p(-3,-70,39)],[24,31,35],[23,23,16],16,axis=[0,-1,0])
 r.arc(2,'Plantar bed',[p(0,11,25),p(7,-57,24),p(1,-105,22),p(-3,-131,17),p(-6,-155,16)],[26,26,42,46,28],[12,13,13,13,9],10,axis=[0,-1,0])
 for i,(x,y,u) in enumerate([(-37,-192,12.8),(-12,-195,9.4),(9,-185,8.6),(28,-174,8),(45,-162,7.1)]):
  base=p(x*.83,-144+3*i,19);tip=p(x*.98,y,13 if i<2 else 11)
  r.j['toe'+str(i)+r.tag]=tip
  r.arc(1,'Metatarsal%d'%i,[p(x*.54,-46,39-i*2),p(x*.74,-96,33-1.7*i),base],[10,7,10],b=9)
  r.arc(1,'Digit%d'%i,[base,tip],[7,4],b=4)
  r.arc(3,'Digital pad%d'%i,[base+ a(0,14,1),base,(base+tip)*.5,tip+a(0,4,0),tip+a(0,-3,0)],[u*.75,u*.95,u*.75,u,3],[8,11,7,8,3],5,axis=[0,-1,0])
def hands(r,W,s):
 f=r.f;th=.927 if f else 1;M=coords([.155*s,-.02,-1]);U=M[2];vol=-s*M[0];Y=-M[1]
 def p(x,y,z):return W+th*(x*vol+y*Y+z*U)
 r.bundle('Carpal flexors',p(0,-4,-49),p(0,0,53),16,22,vol*2,16,.6)
 r.oval(1,'Wrist' ,p(0,0,2),(16,25,13),13)
 r.arc(2,'Interossei',[p(0,0,-11),p(0,0,21),p(1,0,48),p(0,0,76),p(1,1,93)],[13,17,15,12,9],[22,28,36,37,25],13,axis=U)
 r.bundle('Thenar',p(6,-5,9),p(16,-41,65),16,20,vol*3,13,.54)
 r.bundle('Hypothenar',p(5,8,7),p(6,25,85),12,15,5*vol,10,.57)
 for i,(y,length) in enumerate([(-30,75),(-9,82),(12,76),(32,61)]):
  z=84-6*(i==3);A=p(1,y,z);r.j['mcp'+str(i)+r.tag]=A
  r.arc(1,'Metacarpal%d'%i,[p(0,.52*y,14),A],[6,7],b=6)
  pts=[p(1+10*t*t,y*(1+.23*t),z+length*t) for t in [0,.46,.76,1]]
  for j in range(3):r.arc(1,'Phalanx%d.%d'%(i,j),pts[j:j+2],[5-j*.6,4-j*.4],b=3)
  for j,q in enumerate(pts):r.j['digit%d.%d'%(i,j)+r.tag]=q
  r.arc(3,'Finger%d'%i,[p(0,y*.91,z-13),pts[0],pts[1],pts[2],pts[3]-5*U,pts[3]],[9.5,8,7.3,6.8,6.1,2.4],[8,6.7,6.3,5.9,5.5,2],2.6,axis=U)
 pts=[p(5,-14,18),p(20,-44,56),p(27,-60,81),p(34,-66,106)]
 for i,v in enumerate(pts):r.j['thumb%d'%i+r.tag]=v
 for i in range(3):r.arc(1,'Thumb%d'%i,pts[i:i+2],[7,5],b=6)
 r.arc(3,'Thumb sleeve',pts[:-1]+[pts[-1]-U*5,pts[-1]],[12,11,9,8,3],9)
