"""r14 • trunk. Widths and paths are specified in rib, humeral and clavicular frames."""
from field import *
defaults=dict(height=0,leg=0,span=0,pelvis=0,rib=0,depth=0,arm=0,upper=0,thigh=0,fat=1,dist=0,bust=0,local=0,nose=0,jaw=0,eye=0,ear=0,cheek=0,head=0,mouth=0,bias=0,habit=0)
def chest(sex,**kw):
 r=Model(sex,**{**defaults,**kw});c=r.par;f=int(r.f)
 j=(1304 if f else 1388)+c['height'];h=(833 if f else 887)+c['leg']
 r.j.update(root=vec(0,10,h),sternum=vec(0,-66+f*6,j-21),head=vec(0,23,j+131),neck=vec(0,32,j+42))
 R=c['rib']/2;D=c['depth']/2;u=c['upper'];F=c['fat']-1;L=c['dist'];K=c['habit']
 P=c['pelvis']*.5
 def H(a):return h+(j-h)*a
 # spine curvature through C7, kyphosis and the thoracolumbar transition
 r.loft('bone','Vertebral column',[(H(z),0,y,rx,ry) for z,y,rx,ry in [(-.07,44,16,18),(.16,48,22,20),(.32,38,20,21),(.56,58,21,23),(.78,67,18,19),(.97,44,16,16),(1.13,26,14,13),(1.29,24,12,11)]],7)
 # distinct costal sections from floating ribs to the inlet
 ribs=[(.36,21,79,56),(.457,12,117,80),(.56,10,130,92),(.668,11,135,93),(.775,14,131,85),(.88,14,117,78),(.955,10,89,62),(1.02,17,42,40)] if f else [(.329,20,87,64),(.427,14,128,86),(.515,12,144,99),(.621,10,150,107),(.734,12,154,104),(.849,13,146,97),(.937,8,110,77),(1.02,15,53,44)]
 def costal(a,T):return G(a-.65,.4)*T
 r.loft('bone','Costal cage',[(H(z),0,y,x+R,b+D,2.11) for z,y,x,b in ribs],15)
 r.loft('bone','Sternum',[(j+z,0,y+7*f-D,a,b) for z,y,a,b in [(-205,-87,3,4),(-150,-93,11,7),(-72,-82,14,8),(-33,-71,22,9),(-15,-64,15,7)]],9)
 # Oblique wrap around waist. The three stations near the iliac crest overlap pelvic tissues.
 wall=[(-.187,12,10,14),(-.095,10,93,63),(0,7,122,82),(.125,0,127,90),(.259,3,117,84),(.35,8,110,80),(.47,9,118,83),(.623,14,124,85),(.774,18,82,51)] if f else [(-.18,13,11,12),(-.075,8,94,69),(.04,6,124,90),(.145,0,131,94),(.29,4,127,89),(.393,9,129,90),(.55,10,134,93),(.73,19,109,77)]
 def belly(z,y,a,b):
  return H(z),0,y+K*G(z-.39,.18),a+P*S(z,.31,-.06)+R*S(z,.24,.55),b+D*S(z,.18,.54)
 core=[belly(*x) for x in wall]
 r.loft('soft','Abdominal cavity',[(z,0,y,a*.86,b*.91) for z,_,y,a,b in core],11)
 r.loft('muscle','Abdominal wall',[(*x,2.05) for x in core],26)
 r.loft('fat','Abdominal panniculus',[(z,0,y-3-6*L*G(z-h-89,91),a+3+f*4+F*15,b+4+4*f+F*19+9*L*G(z-h-102,126)) for z,_,y,a,b in core],19)
 r.loft('muscle','Deep neck',[(j+t,0,y,a-4*f,b-4*f) for t,y,a,b in [(-71,22,74,63),(-5,15,67,61),(51,9,56,54),(86,10,53,54),(133,20,58,57),(168,18,54,49),(197,22,34,38)]],20)
 # Loose thoracic fascia spanning the costal margin and the intermuscular spaces.
 casing=[(.09,122,87),(.25,119,88),(.39,120,90),(.51,131,94),(.67,139,99),(.79,139,96),(.92,128,88),(.99,107,64),(1.033,73,55),(1.10,48,46)] if f else [(.07,128,90),(.24,130,93),(.38,136,97),(.56,150,105),(.74,156,109),(.89,153,99),(.97,147,84),(1.014,107,63),(1.077,60,44)]
 r.loft('fat','Costal mantle',[(H(z),0,9+K*G(z-.39,.22),x+R*S(z,.23,.54)+F*9,y+D*S(z,.23,.58)+F*12,2.14) for z,x,y in casing],24)
 for s,tag in ((1,'.L'),(-1,'.R')):
  g=u+s*c['bias']
  ac=(153 if f else 180)+c['span']*.5
  def B(x,y,z):return vec(s*x,y,j+z)
  A=B(ac,5 if f else 8,0);E=A+vec(s*(89-3*f),9,-289+20*f-.51*c['arm']);W=E+vec(s*(74-6*f),-42,-249+18*f-.49*c['arm'])
  r.j.update({'ac'+tag:A,'elbow'+tag:E,'wrist'+tag:W})
  def link(layer,name,p,q,*a,**kw):r.spindle(layer,name+tag,p,q,*a,**kw)
  def m(*a,**kw):link('muscle',*a,**kw)
  # x-oriented ribbon from medial origin to lateral insertion, curving around the ribs.
  def fan(layer,name,sections,band):
   M=np.array([[0,s,0],[0,0,1],[s,0,0]])
   r.loft(layer,name+tag,[(x,s*y,j+z,b,l) for x,y,z,b,l in sections],band,basis=M)
  fan('bone','Clavicle',[(7,-64+4*f,-18,7,9),(34,-72+5*f,-13,9,7),(.48*ac,-64+5*f,-5,7,7),(.77*ac,-28,3,8,6),(ac-1,-9,16,12,7)],7)
  fan('bone','Scapula',[(35,78,-77,7,18),(56,91-7*f,-83,9,69),(87,85-5*f,-67,10,94),(ac-28,51,-27,12,49),(ac,16,11,17,16)],12)
  m('Trapezius',B(12,46,94),B(ac+6,6,6),40-3*f,35,29,shift=(4*s,-8))
  m('Supraspinatus',B(31,55,-13),B(ac+2,23,13),37,30,27)
  m('Lower trapezius',B(13,67,-246),B(ac-27,50,9),46-7*f,26,24,shift=(7*s,1))
  m('Neck extensor',B(22,48,144),B(26,81,-88),27,24,20)
  m('Sternocleidomastoid',B(52-4*f,14,136),B(17,-60,-19),13,11,10,shift=(12*s,-9))
  m('Erectors',B(37,67,-53),vec(s*42,68,h-62),40-4*f,32,26,shift=(3*s,3))
  m('Rectus',vec(31*s,-54,h-66),B(35,-78+9*f,-169),32,14,20,shift=(0,-4))
  m('External oblique',B(112-10*f+R,-20,-165),vec(s*(84+P),-43,h-16),31,28,22)
  m('Serratus',B(89,74,-40),B(111-10*f+R,-32,-207),32-5*f,24,21,shift=(13*s,0))
  # broad posterior sheet to the posterior axillary fold
  m('Latissimus',vec(67*s,57,h+18),B(ac+3,26,-72),38-5*f+5*g,29+4*g,27,shift=(5*s,10))
  m('Cuff',B(73,87-9*f,-62),B(ac+17,21,-3),33,24,22)
  m('Teres',B(84,67,-135),B(ac+11,9,-68),25,22,19)
  # sternocostal and clavicular fibres converge on one tendon.
  a=ac/180
  ribshift=12*f-D
  fan('muscle','Pectoralis',[(x*a,y+ribshift,z,th*(1-.18*f)+g*G(x-83,78)*13,w*(1-.1*f)) for x,y,z,th,w in [(4,-88,-112,7,52),(22,-92,-121,15,87),(57,-92,-126,19,89),(102,-80,-117,22,82),(133,-62,-101,21,62),(162,-42,-82,14,41),(191,-22,-65,6,17)]],26)
  link('fat','Clavipectoral fascia',B(34,-28,-35),B(ac+9,-12,4),54-6*f,43,33,shift=(-3*s,6))
  m('Clavicular head',B(19,-53+5*f,-16),B(ac+14,-21,-69),37-2*f+6*g,26+6*g,29,shift=(s*3,-13))
  link('tendon','Pectoral insertion',B(ac-27,-31,-88),B(ac+22,-5,-75),9,18,10)
  # The medial breast lies on the anterior thorax. The lateral root wraps towards the axillary tail.
  b=c['bust'];loc=c['local']
  if f:
   for layer,label,front,radius,band in [('soft','Mammary body',28,57,33),('fat','Breast envelope',32,65,40)]:
    fat=(loc+.9*F) if layer=='fat' else 0
    height=89+10*b;center=79+R*.49+b*2
    z0=-154-13*b
    cross=[]
    for t in np.linspace(-.999,.999,24):
     # crescent pole taper, narrower sloping upper root
     v=t*(1.52 if t>0 else .98)
     k=(1-t*t)**.5
     width=(radius+7*b+fat)*k*(1+.095*t)
     depth=(front+12*b+1.45*fat)*k*(1-.39*t)
     cx=center+8*t+7*t*t
     cy=-82-D-4*b+15*t+18*t*t
     cross.append((j+z0+height*v,s*cx,cy,width,depth))
    r.loft(layer,label+tag,cross,band)
    pts=r.items[label+tag]['v'];X=np.abs(pts[:,:,0]);pts[:,:,1]+= .0031*(X-center)**2+.217*(X-center)
   link('fat','Axillary tail',B(106,-70-D,-156),B(ac+6,-26,-57),26+loc,26,35)
  else:
   link('fat','Anterior covering',B(12,-82-D,-105),B(ac-42,-57-D,-88),60,16+15*F,20,shift=(3,-4))
  link('fat','Axillary cushion',B(114-12*f+R,12,-148),B(ac+10,7,-55),23+6*F,27+6*F,21)
  # Deltoid attachment covers both the clavicular ridge and the spine of the scapula.
  N=axes(E-A);xx,yy,zz=A@N.T
  r.loft('bone','Humerus'+tag,[(zz+t,xx,yy,b,h0) for t,b,h0 in [(-23,6,6),(-12,23,22),(9,24,23),(41,15,15),(153,11,12),(241-18*f,13,15),(294-20*f,28,23),(315-20*f,13,8)]],7,basis=N)
  shaft=unit(E-A)
  mid=A+shaft*156
  m('Deltoid',B(ac-31,-7,32),mid+vec(s*21,-3,4),49-6*f+10*g,54-6*f+9*g,25,shift=(s*(-28),2))
  m('Posterior deltoid',B(ac-62,57,-4),mid+vec(s*16,8,-4),36-4*f+6*g,37-4*f+5*g,23,shift=(-s*24,17))
  link('tendon','Deltoid insertion',mid+vec(s*19,1,-34),mid+shaft*28,10,10,9)
  m('Biceps',B(ac+8,-16,-16),E+vec(0,-22,-15),32-4*f+10*g,30-4*f+10*g,20,shift=(0,-8))
  m('Brachialis',A+shaft*111,E+vec(0,-7,-15),34-3*f+6*g,32-4*f+6*g,17)
  m('Triceps',B(ac-5,13,-4),E+vec(0,12,-9),37-4*f+9*g,28-3*f+10*g,20,shift=(-s*6,13))
  link('tendon','Olecranon',E-shaft*61+vec(0,28,0),E+vec(0,23,-2),14,12,9)
  thickness=(F*18-6*L)
  rr=[(-24,7,9),(2,42,39),(53,48,51),(108,47,54),(178,44,52),(238-14*f,38,42),(291-20*f,35,36),(316-20*f,33,34),(342-20*f,9,8)]
  r.loft('fat','Arm mantle'+tag,[(zz+t0,xx,yy+2,w0-4*f+thickness*G(t0-168,96),d0-4*f+thickness*G(t0-168,96)) for t0,w0,d0 in rr],22,basis=N)
 return r
