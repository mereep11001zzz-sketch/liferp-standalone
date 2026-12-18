"""Independent adult frame tables. No vertex cache is an input to construction."""
from field import *
defaults=dict(height=0,leg=0,span=0,pelvis=0,rib=0,depth=0,arm=0,upper=0,thigh=0,fat=1,dist=0,bust=0,local=0,nose=0,jaw=0,eye=0,ear=0,cheek=0,head=0,mouth=0,bias=0,habit=0)
def chest(sex,**kw):
 c={**defaults,**kw};r=Model(sex,**c);F=r.f;M=not F
 H=c['height'];G0=c['leg'];R=c['rib']*.5;D=c['depth']*.5;W=c['span']*.5
 J=(1304 if F else 1388)+H
 hip=(833 if F else 887)+G0
 def z(t):return J+t+(G0-H)*sat(-t/(J-H-hip+G0))
 r.j.update(sternum=[0,-62,J-6],root=[0,10,hip],neck=[0,12,J+53],head=[0,4,J+98])
 r.spindle('bone','Thoracic spine',[0,54,z(-366)],[0,21,J+100],17,16,6,shift=(0,14))
 specs=([(-431,3,12,88,63),(-319,0,9,101,74),(-260,0,6,112,86),(-197,0,4,129,92),(-137,0,4,135,93),(-65,0,8,131,86),(-18,0,11,98,69),(13,0,17,48,39)] if F else
 [(-442,0,12,88,65),(-342,0,10,106,79),(-273,0,9,131,94),(-203,0,6,147,103),(-130,0,7,153,105),(-64,0,11,146,95),(-12,0,14,101,74),(21,0,16,49,43)])
 r.loft('bone','Costal cage',[(z(t),0,y,rx+R,ry+D,2.22) for t,_,y,rx,ry in specs[2:]],19)
 r.spindle('bone','Sternum',[0,-88+10*F-D,z(-175)],[0,-62+7*F-D,J-8],13,6,12)
 # Transversus and obliques wrap the cavity. The upper rim nests inside the rib envelope.
 belly=([(-601,20,87),(-547,115,97),(-496,137,105),(-435,132,101),(-379,116,91),(-327,107,84),(-283,111,88),(-223,121,89),(-160,110,77)] if F else
 [(-635,19,88),(-570,105,101),(-507,131,111),(-442,131,111),(-389,127,104),(-345,125,98),(-288,130,99),(-235,137,99),(-171,121,88)])
 def waist(t):return hip+(t+(471 if F else 501))*(J-hip)/(471 if F else 501)
 fat=c['fat'];dist=c['dist'];u=c['upper']
 r.loft('soft','Viscera',[(waist(a),0,4,b*.84,d*.85) for a,b,d in belly],15)
 r.loft('muscle','Abdominal wall',[(waist(a),0,6+6*G(a+355,60)-6*G(a+451,67)+c['habit']*G(a+345,135),b+.36*c['pelvis']*S(-a,310,490)+R*S(a,-409,-262),d+D*S(a,-400,-260),2.17) for a,b,d in belly],24)
 r.loft('fat','Waist mantle',[(waist(a),0,6+6*G(a+355,60)-6*G(a+451,67)-dist*5*G(a+398,85),b+.36*c['pelvis']*S(-a,310,490)+R*S(a,-409,-262)+fat*(10+5*F)-7,d+D*S(a,-400,-260)+fat*(12+6*F)-7+dist*9*G(a+398,93),2.1) for a,b,d in belly],20)
 # Deep neck and strap muscles
 r.loft('muscle','Deep cervical',[(J+t,0,y,a-5*F,b-5*F) for t,y,a,b in [(-78,16,90,78),(0,16,72,65),(64,9,57,57),(116,6,54,56),(153,4,57,58),(183,3,42,47),(199,1,30,33)]],23)
 for sign,tag in [(1,'.L'),(-1,'.R')]:
  def V(x,y,h):return vec(sign*x,y,J+h)
  U=sign*(c['bias'])+u
  A=V((153 if F else 180)+W,5 if F else 8,0);E=A+vec(sign*(86+3*M),9,-(269+20*M)-.51*c['arm'])
  L=E+vec(sign*(68+6*M),-42,-(231+18*M)-.49*c['arm'])
  r.j.update({'ac'+tag:A,'elbow'+tag:E,'wrist'+tag:L})
  a=abs(A[0]);q=a/180
  def line(group,name,start,end,x,y,band=14,**kw):r.spindle(group,name+tag,start,end,x,y,band,**kw)
  line('bone','Clavicle',V(5,-55-D,-6),V(a+10,-9,18),9,9,12,shift=(0,-10))
  line('bone','Scapula',V(84*q,78+D,-162),V(a-6,25,15),42,14,15)
  line('muscle','Trapezius',V(3,38,99),V(a+24,11,-1),36,43,36,shift=(6*sign,5))
  line('muscle','Cervical strap',V(22,-53,-14),V(45-4*F,4,132),12,14,15)
  line('muscle','Rhomboid',V(20,67+D,-200),V(122*q,64+D,-27),50,30,26)
  line('muscle','Latissimus',V(48*q,55,z(-355)-J),V(a-22,48,-65),38-4*F+U*4,26+U*5,20,shift=(-8*sign,8))
  # Supraspinatus bed and subclavian fascia fill the shoulder girdle to the AC joint.
  line('muscle','Cuff',V(42,12,-7),V(a+39,4,-46),51-5*F,52-6*F,34)
  line('muscle','Clavicular fan',V(14,-37,-52),V(a+36,-15,-62),46-5*F,35-4*F,27,shift=(18*sign,-3))
  line('muscle','Posterior cuff',V(31,62,-71),V(a+18,19,-38),48-6*F,35-4*F,34)
  # Broad sternal fan, narrowing into the humeral insertion. Stations run from medial to lateral.
  pec=[(-204,52,-70,10,6),(-186,61,-79,37,15),(-158,72,-81,61,21),(-123,84,-78,77,25),(-91,95,-73,85,26),(-63,97,-69,87,25),(-37,92,-60,82,20),(-18,83,-51,66,17),(-4,72,-41,38,10),(10,70,-27,6,6)]
  r.loft('muscle','Pectoralis'+tag,[(z(t)+F*5,sign*(cx*q),cy+10*F-D*.79,rx*q,ry+U*11*G(t+116,60)-F*2,2.18) for t,cx,cy,rx,ry in pec],27)
  # Curve lateral fibres around the barrel before the short tendon converges.
  vv=r.items['Pectoralis'+tag]['v']
  vv[:,:,1]+=36*S(abs(vv[:,:,0])/q,72,190)-3
  line('muscle','Humeral tendon',V(76*q,-64-D*.8,-104),V(a+27,-27,-95),16,16,25)
  line('fat','Axillary pad',V(86*q,-51,-40),V(a-19,-16,-140),17*fat,20*fat,18)
  # A separate breast pad. Width, drop, footprint and outer/inner offset depend on volume.
  if F:
   b=c['bust'];local=c['local']
   for layer,label,add,bd in [('soft','Mammary body',0,38),('fat','Superficial breast',3+local+.8*(fat-1),27)]:
    samples=[(-268,61,-53,10,5),(-231,68,-78,42,20),(-207,71,-88,59,28),(-178,77,-88,60,37),(-149,79,-82,65,34),(-108,83,-69,65,24),(-75,85,-61,56,20),(-43,92,-49,38,13),(-26,95,-43,11,5)]
    r.loft(layer,label+tag,[(z(t)-b*11*S(-t,75,244),sign*(cx+R*.46+3*b),cy-D-5*b*G(t+178,59),rx+add*(.95 if t<-70 else .42)+9*b*G(t+174,88),ry+add+10*b*G(t+194,62)) for t,cx,cy,rx,ry in samples],bd)
    vv=r.items[label+tag]['v']
    vv[:,:,1]+=15*S(abs(vv[:,:,0]),87,157)
  # Humeral axis and periarticular muscle paths
  line('bone','Humerus',A+vec(0,0,26),E+vec(0,0,-14),14,15,9)
  r.ball('bone','Humeral head'+tag,A,(23,25,24),12)
  mat=axes(E-A);cx,cy,cz=mat@A;scale=np.linalg.norm(E-A)/300
  def shaft(layer,name,samples,band):
   r.loft(layer,name+tag,[(cz+t*scale,cx-sign*off,cy+fwd,rx,ry) for t,off,fwd,rx,ry in samples],band,basis=mat)
  d=1-.146*F
  shaft('muscle','Deltoid',[(-51,3,1,7,8),(-36,2,1,35*d,33*d),(-17,1,1,53*d,52*d),(10,4,0,60*d+U*7,62*d+U*7),(42,6,-1,54*d+8*U,61*d+10*U),(85,11,1,37*d+9*U,49*d+8*U),(135,24,2,17*d,22*d),(176,33,3,3,4)],20)
  shaft('muscle','Brachialis',[(18,0,0,31,36),(67,1,0,48*d,49*d),(125,4,0,41*d,46*d),(190,0,0,41*d,42*d),(270,0,1,33*d,34*d),(318,0,0,29*d,28*d)],16)
  for key,fac in [('Biceps',-1),('Triceps',1)]:
   shaft('muscle',key,[(t,off,fac*y,(a1+U*8*G(t-148,78))*d,(a2+U*10*G(t-148,71))*d) for t,off,y,a1,a2 in [(4,-10,17,13,9),(62,-4,20,33,24),(118,3,24,40,30),(162,3,26,38,31),(203,0,25,36,26),(263,-2,24,17,15),(309,0,19,6,6)]],18)
  thick=(fat-1)*19+dist*-6
  shaft('fat','Arm fascia',[(t,3,0,d*(x+thick*G(t-172,111)),d*(y+thick*G(t-172,111))) for t,x,y in [(2,39,45),(65,47,54),(123,47,57),(163,47,56),(215,45,52),(264,38,39),(305,33,36),(326,29,30)]],15)
  r.ball('bone','Epicondyles'+tag,E,(32*d,28*d,27*d),14)
  line('muscle','Extensor origin',E+vec(0,0,56),L+vec(0,0,9),43*d,44*d,23,profile=[(0,.05),(.11,.62),(.23,.91),(.36,1),(.52,.92),(.77,.7),(.95,.54),(1,.3)])
 return r
