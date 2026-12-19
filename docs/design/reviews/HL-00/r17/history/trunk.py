from forms import *
def trunk(r):
 c=r.c;f=r.f;J=r.joint;H=r.h;K=J-H;w=c['ribs']/2;d=c['depth']/2;g=c['upper']-1
 # Bone landmarks follow the costovertebral line and the oblique thoracic outlet.
 levels=np.linspace(H+92,r.eye-49,25)
 for i,z in enumerate(levels):
  y=44+20*G(z-J+144,124)-24*G(z-r.eye+45,83)
  b=19-.32*i
  r.form(1,'Vertebra %02d'%i,[(z-11,0,y,b,14),(z,0,y,b*.94,13),(z+10,0,y,b,14)],7,op=0)
  r.arc(1,'Spinous %02d'%i,[(0,y+7,z),(0,y+21,z),(0,y+33-i*.4,z-6)],[11,14,5],[8,8,4],op=0)
 r.arc(1,'Sternum',[(0,-63,J+3),(0,-76,J-42),(0,-80-d,J-136),(0,-79-d,J-180)],[19,14,12,6],[7,8,6,4],8)
 # Horizontal stations of the cavity and the intercostal support, not a solid bone.
 cage=([(-326,74,48,19),(-281,104,68,19),(-246,122,77,16),(-174,133,87,12),(-108,132,88,8),(-54,121,83,10),(-7,90,67,12),(21,43,41,18)] if f else
 [(-344,75,53,18),(-295,125,79,12),(-233,142,91,10),(-172,150,98,13),(-119,151,100,11),(-60,139,94,10),(-7,104,72,13),(27,47,42,19)])
 r.form(3,'Pleural compartment',[(J+z,0,y,.87*(rx+w),.87*(ry+d)) for z,rx,ry,y in cage],12,op=0)
 r.form(2,'Intercostal bed',[(J+z,0,y,rx+w,ry+d,2.19) for z,rx,ry,y in cage],31,N=64)
 # Waist bends and flares between the 10th rib and the iliac crest.
 belt=[(-80,22,24,2),(-66,66,55,8),(-38,111,77,7),(25,132,88,4),(83,126,90,4),(143,112,82,6),(190,110,81,10),(253,119,88,11),(306,112,82,12),(348,72,54,11)] if f else [(-83,27,27,4),(-67,77,58,12),(-30,114,83,7),(29,126,89,6),(100,125,92,6),(162,124,90,10),(217,129,93,10),(271,135,94,12),(330,129,88,14),(356,85,61,16)]
 def waist(z):return H+z*(K/505 if z>0 else 1)
 rows=[(waist(z),0,y,x+.42*c['pelvis']*G(z,114)+w*S(z,190,300),b+d*S(z,190,300),2.18) for z,x,b,y in belt]
 r.form(3,'Abdominal volume',[(z,x,y,.87*b,.86*t) for z,x,y,b,t,e in rows],13,op=0)
 r.form(2,'Transversus and internal obliques',rows,32,N=80)
 # Neck axis includes the cervicothoracic transition and the underside of the jaw.
 r.form(2,'Deep cervical',[(J+z,0,y,x-(5 if f else 0),b-(5 if f else 0)) for z,x,b,y in [(-92,79,67,26),(-8,69,56,18),(36,57,51,15),(74,51,47,13),(121,52,48,17),(155,47,43,19)]],19)
 for s in (-1,1):
  tag=r.tag='.L' if s==1 else '.R'
  AC=r.j['shoulder'+tag];span=abs(AC[0]);B=lambda x,y,z:a(s*x,y,J+z)
  for n in range(12):
   i=n+1;z=-22*n+6;u=np.linspace(.32,[2.54,2.63,2.68,2.66,2.59,2.53,2.48,2.33,2.16,1.97,1.61,1.34][n],16)
   x=np.interp(z-37,*[np.array(v) for v in zip(*[(k,x) for k,x,_,_ in cage])])+w-9
   dep=np.interp(z-46,*[np.array(v) for v in zip(*[(k,y) for k,_,y,_ in cage])])+d-6
   path=[B(10,43+19*G(z+130,121),z)]+[B(x*np.sin(t),9+dep*np.cos(t),z-(30+3*i)*(t/u[-1])**1.7) for t in u]
   # Each half of the rib has a distinct sweep axis so the posterior arc doubles back.
   for l,curve in enumerate([path[:9],path[8:]]):r.arc(1,'Rib %02d%s'%(i,'ab'[l]),curve,4.5,5.3,op=0,N=14)
   if i<=10:
    p=path[-1];q=B(11+max(i-7,0)*25,-67-min(i*3,14)-d+max(i-7,0)*5,-13-22*n)
    r.arc(1,'Cartilage %02d'%i,[p,.5*(p+q)+a(s*4,-3,-7),q],5,6,op=0)
  stern=B(10,-65,0);end=B(span-11,-13,25)
  r.j['SC'+tag]=stern;r.j['AC'+tag]=end
  r.arc(1,'Clavicle',[stern,B(.31*span,-72,6),B(.76*span,-37,11),end],[8,6,7,10],[9,6,5,6],9,1,axis=a(s,0,0))
  r.form(1,'Scapula',[(J+z,x*s,y-(6 if f else 0),rx,ry) for z,x,y,rx,ry in [(-158,80,91,5,6),(-116,83,92,29,8),(-51,89,84,49,10),(-20,span*.69,62,38,13),(-1,span-31,27,10,9)]],8)
  r.arc(1,'Acromial arch',[B(59,88-7*f,-40),B(span-46,62,1),B(span-14,22,27),end],[7,8,12,10],[5,6,7,6],10)
  r.bundle('Clavicular bed',B(37,-45,-20),B(span-9,-14,6),36,26,(0,1,2),32,.5)
  r.bundle('SCM',B(52-4*f,10,144),stern,11,10,(s*5,-4,0),22)
  r.bundle('Trapezius',B(13,55,93),end,28-4*f,25,(1*s,7,-14),33)
  r.bundle('Levator',B(31,43,64),B(span-69,75,-32),27,22,(s*7,-2,0),30,.63)
  r.bundle('Trapezius spinal',B(12,72,-257),B(span-31,54,5),42,24,(9*s,4,0),24)
  r.bundle('Infraspinatus',B(45,87-5*f,-84),B(span+7,22,-1),27,29,(6*s,10,1),22)
  r.bundle('Neck extensors',B(18,47,152),B(35,69,-104),29-4*f,26,(6*s,3,-1),24)
  r.bundle('Paraspinal',a(38*s,69,H-51),B(30,76,-32),34,29,(4*s,9,0),25)
  r.bundle('Latissimus',a(47*s,57,H+41),B(span-6,21,-57),37+5*g,23+5*g,(s*-8,28,6),26)
  r.bundle('Teres major',B(62,77,-114),B(span+9,8,-66),18,20,(16*s,6,3),18,.34)
  for i in range(3):
   r.bundle('Serratus %d'%i,B(81,70,-93-i*22),B(116-10*f,-28,-140-i*30),15,23,(s*35,5,-5),18)
  r.bundle('Iliocostal sheet',B(109-15*f,31,-175),a(s*99,29,H+64),30,48,(s*5,0,-1),28,.54)
  r.bundle('External oblique',B(119-14*f+w,-19,-211),a(s*(95+c['pelvis']*.39),-35,H+17),28-5*f,34,(s*1,-4,0),25)
  # Paired rectus bellies share the pubic and costal insertions. Curved tendon bands are in the muscle volume.
  line=P([z for z,*_ in rows],[y-t for z,x,y,b,t,e in rows])
  def detail(z,t):
   x=32*np.cos(t)
   return -4.7*c['abs']*sum(G(z-waist(v)-s*3-.13*x*np.cos(v),8) for v in [139,203,270])*(.5-.5*np.sin(t))
  r.form(2,'Rectus',[(waist(v),s*x,line(waist(v))+3,rx,ry*c['abs'],2.23) for v,x,rx,ry in [(-43,12,9,5),(1,25,19,8),(80,32,27,12),(162,37,32,14),(226,38,33,14),(293,37,33,13),(333,34,27,6)]],12,detail=detail,L=115,N=64)
  for i,v in enumerate([139,203,270]):
   r.arc(2,'Intersection%d'%i,[(s*x,line(waist(v))-3,waist(v)+s*3+.13*(x-35)*np.cos(v)) for x in [6,34,63]],3,5,op=0)
  # Stacked sternocostal fascicles. Sections narrow toward the anterior humeral insertion.
  frame=np.array([[0,s,0],[0,0,1],[s,0,0]])
  for idx,(origin,stop) in enumerate([(-53,-63),(-118,-74),(-166,-80)]):
   q=[]
   for t in np.linspace(0,1,11):
    x=6+(span+10)*t;y=-79+12*f-d+(47+d-12*f)*t**2.25
    depth=(7+11*np.sin(t*np.pi))*(.82 if f else 1.07)*(1+.47*g)
    q.append((x,s*(y+6*G(t,.23)),J+(1-t)*origin+stop*t,depth*(1-.66*t**5),(27+10*np.sin(t*np.pi)-25*t**4)))
   r.form(2,'Pectoralis %d'%idx,q,23,frame=frame)
  r.arc(2,'Humeral tendon',[B(span-16,-40,-75),B(span+15,-15,-72)],[7,4],[18,9],9)
  r.bundle('Clavicular portion',stern,B(span+12,-22,-65),23+6*g,29,(0,-16,-8),22)
  # Separate regional distribution of extra-mammary fat and glandular support.
  if f:
   b=c['bust'];loc=c['local']
   for k,name in [(3,'Mammary support'),(4,'Superficial breast fat')]:
    q=[];outer=k==4
    # Stations advance along the local chest-wall normal. Upper pole and inferior pole have different support lengths.
    normal=unit(a(s*(.28+.05*b),-1,-.20-.082*b))
    tang=unit(a(1,.29*s,0));up=np.cross(normal,tang)
    frame=np.stack([tang,up,normal])
    base=B(74+w*.49+3*b,-73-d,-144-10*b)
    reach=40+16*b+outer*(8+loc)
    for u in np.linspace(0,1,20):
     center=base+normal*(-19+u*(19+reach))+up*(28*(1-u)**2-(15+6*b)*u)
     x,y,z=frame@center
     span0=np.sqrt(1-u**(1.37+.11*b)+.006)
     q.append((z,x,y,(67+9*b+outer*(6+loc))*span0,(103+9*b+outer*5)*span0*(1-.32*u)))
    r.form(k,name,q,23 if outer else 20,N=64,L=53,frame=frame)
   r.bundle('Axillary fascia',B(103,-54,-133),B(span+5,-26,-57),18,15,(s*3,-3,0),26)
 r.tag=''
