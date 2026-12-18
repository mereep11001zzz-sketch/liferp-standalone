"""r14 | adult cranium, facial buttresses, moving lids and mouth. Local heights about the orbital axis, mm."""
from field import *

across=np.array([[0.,1,0],[0,0,1],[1,0,0]])
def cfg(r):
 a=r.par;f=r.f
 return dict(H=(1503 if f else 1593)+a.get('height',0),X=(30.7 if f else 32.4)+a.get('eye',0),
 Y=(-76.6 if f else -78.)+a.get('socket',0),
 slope=(.094 if f else .046)+a.get('cant',0),
 half=(22.6 if f else 25.)+a.get('mouth',0),
 Z=-60 if f else -63)
def face(r):
 c=cfg(r);a=r.par;f=r.f;H=c['H'];Z=c['Z'];W=c['half'];X=c['X'];Y=c['Y'];L=c['slope']
 U=a.get('head',0);D=a.get('head_depth',0)-.38*U;J=a.get('jaw',0);N=a.get('nose',0)
 ear=a.get('ear',0);soft=a.get('cheek',0)+2*(a.get('fat',1)-1)-a.get('dist',0)*.9
 bite=a.get('masseter',0)
 def v(x,y,z):return vec(x,y,H+z)
 def spine(name,rows,s,kind='bone',coat=2):
  r.loft(kind,name,[(H+z,0,y,rx,ry,n) for z,y,rx,ry,n in rows],s,coat)
 # Paired frontal and temporal arcs lead into the occipital shelf.
 vault=([(-76,32,17,23,2),(-65,28,46,51,2.15),(-45,27,59,69,2.2),(-12,15,65,87,2.16),
 (17,8,67,94,2.26),(42,10,68,92,2.13),(63,12,64,84,2.19),(84,14,55,70,2.17),(102,15,39,47,2.1),(114,18,20,22,2.05),(116.6,18,8,9,2.05),(117,19,2,3,2)] if f else
 [(-80,37,19,21,2.04),(-64,33,48,54,2.23),(-40,30,63,74,2.25),(-8,16,69,92,2.22),
 (15,10,71,96,2.37),(41,12,72,95,2.21),(66,15,68,89,2.15),(86,19,61,75,2.23),(110,21,41,50,2.14),(120,22,23,27,2.1),(123.3,22,11,14,2.1),(124,22,2,2,2)])
 spine('Cranial vault',[(h,y+D*.43,x+U*.47*S(x,12,64),d+D*.46*S(d,24,63),n) for h,y,x,d,n in vault],10,coat=3.4)
 spine('Nasomaxillary pillar',[(Z+2,-54,24,23,2),(Z+11,-47,36,36,2.32),(-34,-44,47,39,2.5),(-16,-45,55,38,2.4),(-2,-43,55,37,2.4),(19,-44,40,28,2.3)],12)
 jaw=[(-100,-79,6,7),(-96,-69,20,17),(-89,-52,31,37),(-77,-35,39,49),(-65,-29,43,47),(-49,-24,38,35)] if f else [(-108,-78,6,7),(-103,-65,22,25),(-94,-49,35,43),(-83,-37,45,52),(-70,-29,51,50),(-48,-26,43,37)]
 spine('Mandibular body',[(z,y,x+J*.48*S(x,5,32),d,2.5 if not f else 2.1) for z,y,x,d in jaw],11)
 r.j['jaw']=v(0,-3,-21)
 r.spindle('muscle','Suprahyoids',v(0,-65,Z-20),v(0,9,-84),28,14,16)
 r.ball('soft','Mental pad',v(0,-83+3*f,Z-29),(18+.28*J,10,11),10,2.1)
 for s,tag in ((1,'.L'),(-1,'.R')):
  def pt(x,y,z):return v(s*x,y,z)
  def band(layer,name,p,q,h,d,m=12,**kw):r.spindle(layer,name+tag,pt(*p),pt(*q),h,d,m,**kw)
  def oval(layer,name,p,radii,b=9,coat=1.5,op=0):r.ball(layer,name+tag,pt(*p),radii,b,coat,op)
  side=61+U*.33-4*f
  ram=46+J*.46-5*f
  band('bone','Ramus',(ram,-20,Z-19),(side-6,-4,-12),9,20,11)
  band('bone','Malar arch',(side+2,3,-16),(47,-73,-14),9,9,12)
  band('bone','Infraorbital rim',(13,-79,-16),(54,-65,-13),7,8,8)
  band('bone','Superciliary ridge',(6,-84,17),(50,-69,16+3*f),6.2,7.8-f,14,shift=(-1,3))
  band('muscle','Temporalis',(side-6,-22,-37),(side-3,-9,53),14,46,17)
  band('muscle','Masseter',(side-7,-44,-15),(ram,-22,Z-19),10+bite,21,18)
  band('muscle','Buccinator',(ram,-26,-48),(W,-84,Z),15,17,15)
  band('muscle','Zygomaticus major',(49,-69,-21),(W,-87,Z+1),7,8,9)
  band('muscle','Levator labii',(22,-81,-17),(13,-92,Z+5),5,5,6)
  oval('fat','Buccal compartment',(39-2*f,-52,-46),(18+soft,26+soft,28),20)
  oval('fat','Malar compartment',(39-2*f,-65,-22),(20+soft,20+soft+f,18+soft),18)
  oval('fat','Infraorbital pad',(28,-79,-15),(18,8+.6*soft,9),8)
  oval('fat','Premasseter compartment',(38,-40,-61),(15+soft,30+soft,21),20)
  oval('fat','Nasolabial compartment',(21,-74,-42),(19+soft,16+soft,22),13)
  oval('muscle','Corrugator',(21,-80,17),(23,11-1.5*f,10),10)
  # Ear plane rotates laterally towards its posterior rim. The lobule has a different support.
  plane=side+10+ear
  r.loft('soft','Auricular plate'+tag,[(H+h,s*(plane+dx),y,u,b) for h,dx,y,u,b in
   [(-39,-2,2,2,3),(-30,0,5,6,10),(-16,2,7,8,14),(3,3,10,9,17),(15,4,13,8,15),(22,4,14,5,10),(24,4,14,1,1)]],5,.9)
  ring=r.items['Auricular plate'+tag]['v'];ring[:,:,0]+=s*.34*(ring[:,:,1]-8)
  oval('soft','Ear root',(side+4,1,-12),(9,9,24),6)
  oval('fat','Lobule',(plane-1,1,-35),(6,8,9),5)
  oval('socket','Auricular fossa',(plane+13,8,1),(8,11,17),4.5,.1,1)
  band('soft','Antihelix',(plane+2,8,-21),(plane+9,15,13),3.9,4.7,3,shift=(s*2,3),coat=.6)
  oval('soft','Tragus',(plane+4,-3,-13),(4,4,6),3,.6)
  # Lid support and periorbital soft tissues cover the globe. Subtract the aperture last.
  r.j['eye'+tag]=pt(X,Y,0)
  oval('muscle','Orbicularis oculi',(X,Y+3.2,.2),(24,15.1,19),12)
  for top in (True,False):
   sections=[]
   for dx in np.linspace(-16,16,25):
    t=dx/16; arch=1-t*t
    sections.append((s*(X+dx),Y-12*arch+1.9*t,H+L*dx+(6.4 if top else -5.8)*arch,3.8+1.3*arch,1.6+1.45*arch))
   r.loft('soft',('Upper tarsus' if top else 'Lower tarsus')+tag,sorted(sections),3.7,1.,basis=across,m=40)
  oval('soft','Medial canthus',(X-13,Y-7,-.6),(4,6,3),3)
  oval('socket','Orbit clearance',(X,Y,0),(14.4,14.4,14.4),.7,0,1)
  sections=[]
  for dx in np.linspace(-12.25,12.25,33):
   t=dx/12.25;z=(1-t*t)**.85
   sections.append((s*(X+dx),Y-14,H+L*dx+.67*z,9.8, .24+(4.46+f*.28)*z))
  r.loft('socket','Palpebral fissure'+tag,sorted(sections),1.1,0,1,across,m=64)
  r.loft('soft','Globe'+tag,[(H+12.05*np.sin(a),s*X,Y,max(.15,12.05*np.cos(a)),max(.15,12.05*np.cos(a))) for a in np.linspace(-np.pi/2,np.pi/2,23)],0,0,m=72)
 # Nasal framework, dorsum taper, paired alar cartilages and nostrils.
 spine('Nasal bones',[(-21,-90,6,8,2),(-8,-87,7,9,2),(7,-84,8,7,2),(19,-82,5,4,2)],8)
 spine('Septal support',[(-44,-94,3,5,2),(-37,-99-N*.42,6.7,8+N*.54,2),(-28,-98-N*.5,7,11.5+N*.32,2),(-10,-88,6,8,2)],8.5,'soft',1.)
 for s,tag in ((1,'.L'),(-1,'.R')):
  r.ball('soft','Dome cartilage'+tag,v(s*2.8,-102.1-N+2*f,-33+1.7*f),(5.2,6.6,5.8),7.9,1.15)
  r.ball('soft','Alar crus'+tag,v(s*(10+N*.24),-94.6,-37+1.5*f),(6.5,6.8,6.6),7,1.)
  r.ball('socket','Nostril'+tag,v(s*(8.7+N*.19),-102,-42.2+1.5*f),(3.25,5.1,2.1),1.35,0,1)
  r.spindle('muscle','Philtral column'+tag,v(s*3.4,-94,-40),v(s*6.2,-95,Z+5),3.1,4,7)
 r.ball('muscle','Oral sphincter',v(0,-81,Z),(W+6,15,19),11)
 for upper in [True,False]:
  rows=[]
  for t in np.linspace(-1,1,41):
   p=1-t*t;e=G(abs(t)-.29,.18)
   height=(p*3.56+e*.81 if upper else -p*4.1)
   rows.append((W*t,-88-9.76*p+1.1*f,H+Z+height+t*t,4+2.7*p,1.36+(3.88+.46*f)*p))
  r.loft('soft',('Upper' if upper else 'Lower')+' lip',rows,3.2,.87,basis=across)
 r.ball('socket','Vestibule',v(0,-59,Z),(31,27,22),3,.15,1)
 r.loft('socket','Interlabial slit',[((W-1)*t,-88,H+Z+t*t*1.28-.44*G(abs(t)-.47,.2),24-8*t*t,.44+.45*(1-t*t)) for t in np.linspace(-1,1,37)],.8,0,1,across)
 for row in ('Upper','Lower'):
  dz=5.7 if row=='Upper' else -5.2
  for i in range(10):
   x=(i-4.5)*3.85
   r.ball('oral',row+' tooth '+str(i),v(x,-77+.027*x*x,Z+dz),(1.82,2.6,3.8),0,0,-1)
  r.ball('oral',row+' gum',v(0,-66,Z+2*dz),(20,11,4),0,0,-1)
 r.ball('oral','Tongue',v(0,-48,Z-7),(14,8,4),0,0,-1)
 return r
def facial_seams(grid,r):
 # 2.25-mm load sharing limited to the masseter/cheek overlap. Preserve orbital and lip boundaries.
 from scipy.sparse import csr_matrix
 x,y,z=grid.coords;H=r.j['eye.L'][2]
 lo,hi=np.searchsorted(z,[H-97,H-26]);a,b=np.searchsorted(y,[-95.,16.]);l,h=np.searchsorted(x,[-81.,81.])
 if hi-lo<4 or b-a<4 or h-l<4:return
 X=abs(x[l:h])[None,None,:];Y=y[a:b][None,:,None];Z=z[lo:hi,None,None]-H
 d=grid.d[lo:hi,a:b,l:h]
 mask=S(X,31,46)*S(X,79,66)*S(Y,-94,-72)*S(Y,14,-5)*S(Z,-96,-77)*S(Z,-27,-39)
 target=np.clip(d,-16,16)
 for axis,q in enumerate((z[lo:hi],y[a:b],x[l:h])):
  g=np.exp(-.5*((q[:,None]-q[None,:])/1.82)**2)*np.gradient(q)[None,:]
  g[g<.0003]=0
  op=csr_matrix((g/g.sum(1)[:,None]).astype('f'))
  block=np.moveaxis(target,axis,0)
  target=np.moveaxis((op@block.reshape(len(q),-1)).reshape(block.shape),0,axis)
 d+=mask*(target-d)*S(abs(d),11,5)
