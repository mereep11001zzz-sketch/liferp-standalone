from field import *
def face(r):
 c=r.par;F=r.f;H=c['height'];eyeZ=(1503 if F else 1593)+H
 A=c['head'];N=c['nose'];J=c['jaw'];C=c['cheek'];E=c['eye'];M=c['mouth'];K=c['ear'];b=1 if F else 0
 def Z(t):return eyeZ+t
 def P(x,y,z):return [x,y,Z(z)]
 def oval(k,n,rows,width,power=2.,op=0,cover=1.55):
  r.loft(k,n,[(Z(t),0,y,a,d,power) for t,y,a,d in rows],width,cover,op)
 # Occiput, temporal squama, frontal eminence, sphenoid and orbit rims.
 vault=[(-80,19,20,27),(-59,18,49,57),(-40,16,59,75),(-16,13,65,86),(15,9,70,94),(47,8,70,95),(75,9,64,86),(98,11,50,65),(112,12,29,40),(117,13,12,16),(118,14,3,5)] if F else [(-83,18,22,28),(-58,21,49,58),(-29,19,64,81),(3,11,71,92),(36,9,75,99),(61,10,73,96),(86,12,65,84),(106,14,51,65),(119,15,31,40),(124,16,13,18),(125,17,2,3)]
 oval('bone','Cranial vault',[(t,y,w+A*.5*S(w,5,55),d-A*.32*S(w,5,55)) for t,y,w,d in vault],13,2.23)
 oval('bone','Maxilla',[(-74,-49,28,29),(-58,-50,43,36),(-34,-45,60-3*b,41),(-15,-40,63-3*b,43),(10,-43,61-3*b,38),(38,-44,52,35)],11,2.35)
 jaw=[(-99,-75,6,6),(-95,-65,19,24),(-87,-47,37,43),(-74,-31,47,58),(-57,-25,51,55),(-44,-21,50,45)] if F else [(-106,-74,6,8),(-101,-62,28,30),(-90,-44,44,49),(-73,-30,54,59),(-56,-22,57,58),(-44,-20,50,45)]
 oval('bone','Mandible',[(t,y,a+J*.45*S(a,7,38),d) for t,y,a,d in jaw],11,2.48 if not F else 2.12)
 r.j['jaw']=P(0,-6,-25)
 r.ball('soft','Chin pad',P(0,-85+4*F,-89+6*F),(23+J*.38,10,12),10)
 # Soft volume under the mandible. The rear edge merges with the neck.
 r.ball('muscle','Floor of mouth',P(0,-31,-80),(40,42,20),17)
 r.ball('muscle','Orbicularis oris',P(0,-80,-56),(42-3*b+M,17-1*b,28),13)
 for side,tag in [(1,'.L'),(-1,'.R')]:
  def p(x,y,z):return P(side*x,y,z)
  def band(k,n,a,b0,u,v,width,**kw):r.spindle(k,n+tag,p(*a),p(*b0),u,v,width,**kw)
  band('bone','Mandibular ramus',(48+J*.4,-8,-76),(53,-5,-12),11,18,7)
  band('muscle','Masseter',(50+J*.4,-20,-72),(55,-39,-9),10-2*F,19,12)
  band('bone','Zygoma',(24,-70,-23),(64,-26,-11),16,12,8)
  band('muscle','Zygomaticus',(19,-81,-62),(54,-55,-18),8,10,8)
  r.ball('fat','Malar fat'+tag,p(36+A*.32,-64-C,-23),(26+C*.5,22+F+C,22+2*F),13)
  r.ball('fat','Buccal fat'+tag,p(42+A*.26,-46,-46),(18+C,29+C,28),14)
  band('bone','Supraorbital rim',(7,-81,10),(57,-64,15),11-b,11-b,12,shift=(0,4))
  band('muscle','Temporalis',(56,-24,-23),(58+A*.5,-12,64),11,34,19)
  # Attachment at the tragus, superior helix swept posteriorly, free lobe below.
  xc=66-3*F+A*.44
  ear=[(-46,xc+3,-2,2,4),(-40,xc+6,-2,5,8),(-32,xc+6,1,6,9),(-16,xc+9,4,6,14),(-3,xc+10,5,6,15),(9,xc+11,8,5,12),(14,xc+10,8,2,4)]
  r.loft('soft','Auricular cartilage'+tag,[(Z(z),side*(x+K*S(z,-43,0)),y,a,d) for z,x,y,a,d in ear],4,1.1)
  band('soft','Ear root',(xc-8,-6,-35),(xc+6,0,2),8,10,6)
  r.ball('fat','Lobule'+tag,p(xc+4,-1,-38),(5,7,8),4,1)
  r.ball('socket','Concha'+tag,p(xc+14+K,0,-14),(6.5,9,17),2,.1,1)
  band('soft','Antihelix',(xc+9+K,2,-24),(xc+10+K,7,4),2.6,2.2,2,coat=.65)
  # Upper and lower tarsal margins follow arcs in front of a globe.
  ex=31+E+F;ey=-74.9-.63*F+.21*A
  r.j['eye'+tag]=p(ex,ey,0)
  r.ball('muscle','Orbicularis oculi'+tag,p(ex,-73,0),(25,11,21),10)
  r.ball('socket','Orbital hollow'+tag,p(ex,ey-17,0),(18,11,9.6),4,.3,1)
  r.ball('soft','Globe'+tag,p(ex,ey,0),(12.1,12,12),2,.45)
  mat=np.array([[0,1,0],[0,0,side],[side,0,0]])
  for top in (True,False):
   path=[]
   for dx in np.linspace(-16,16,19):
    bend=1-(dx/16)**2
    y=ey-6.9*bend+1.2+dx*.19+.79*(not top)
    cz=(7.0 if top else -6.1)*bend+(.95+.45*E+1.16*b)*dx/14
    path.append((ex+dx,y,side*Z(cz),6+1.96*bend,2.05+1.17*bend))
   r.loft('muscle',('Upper lid' if top else 'Lower lid')+tag,path,2.1,.78,basis=mat,m=32)
  r.ball('soft','Canthus'+tag,p(ex-13,ey-3,-1),(4,7,3),3,.65)
 # Bridge, paired lower lateral cartilage, septal support and alae.
 oval('bone','Nasal root',[(-19,-88,7,8),(-9,-85,8,8),(9,-80,9,7),(21,-76,6,5)],6)
 oval('soft','Septal cartilage',[(-43,-92,3,4),(-38,-96,9,10),(-33,-99-N*.55,9,11+N*.35-F),(-25,-96-N*.48,8,10),(-14,-92-N*.29,7,9),(5,-84,6,6)],5)
 r.ball('soft','Tip cartilage',P(0,-105-N+2*F,-32+1.7*F),(8,7,7),7,1.1)
 for side,tag in [(1,'.L'),(-1,'.R')]:
  r.ball('fat','Nasolabial'+tag,P(side*15,-82,-33),(16,13,22),10)
  r.ball('soft','Ala'+tag,P(side*(9+N*.22),-95,-37),(7,7,6),6.7,1.1)
  r.ball('socket','Naris'+tag,P(side*8,-102,-41.8),(2.8,3.35,1.9),1.5,.1,1)
 # Double curved lip rims. Negative oral lumen, dental arcs and tongue.
 width=24+M-1.4*b
 B=Z(-61)
 mat=np.array([[0,1,0],[0,0,1],[1,0,0]])
 for top in (1,0):
  path=[]
  for t in np.linspace(-1,1,29):
   h=1-t*t;cz=(3.3+1.1*G(abs(t)-.27,.2) if top else -4.1)*h
   path.append((t*width,-88-9*h+F,B+cz+1.0*t*t,3.5+2.65*h,1.15+(3.45+.61*b)*h))
  r.loft('soft',('Upper' if top else 'Lower')+' lip',path,5,1.,basis=mat)
 r.ball('socket','Oral cavity',P(0,-61,-61),(30,26,20),3,.5,1)
 r.loft('socket','Lip opening',[(t*(width-1),-89.,B+1.38*t*t-.38*G(abs(t)-.55,.22)+.37*G(t,.16),21.6*(1-.51*t*t),.22+.68*(1-t*t)) for t in np.linspace(-1,1,35)],.78,.04,1,mat)
 for jaw in ('Maxillary','Mandibular'):
  top=jaw=='Maxillary'
  for i in range(10):
   u=(i-4.5)/5
   r.ball('oral',jaw+str(i),P(20*u,-79+11*u*u,-56.5 if top else -66),(2.,3.,3.9),0,0,-1)
  r.ball('oral',jaw+' gingiva',P(0,-66,-51 if top else -71),(21,12,4.7),0,0,-1)
 r.ball('oral','Tongue',P(0,-53,-63),(16,11,3.4),0,0,-1)
 return r
