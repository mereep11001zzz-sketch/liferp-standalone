from anatomy import *
def head(r):
 f=r.f;I=r.I;J=r.j;r.tag=''
 def path(n,l,a,b=10):r.loft(n,l,[(I+z,0,y,w,d,e) for z,y,w,d,e in a],b,steps=56,count=56)
 path('Vault',1,[(-57,41,26,39,2),(-24,23,64,74,2),(13,9,71,93,2.07),(46,12,75,92,2.3),(83,18,67,77,2),(111,20,36,42,2),(118,20,16,18,2),(120,20,1,2,2)] if f else [(-56,37,35,46,2),(-22,24,66,79,2),(18,13,76,98,2.13),(52,16,78,96,2.3),(93,20,65,72,2),(118,19,40,46,2),(125,19,17,19,2),(127,19,1,2,2)],13)
 path('Maxilla',1,[(-74,-42,25,31,2),(-56,-45,43,42,2),(-29,-37,57,50,2.2),(3,-34,56,44,2.6),(21,-44,49,36,2)],15)
 path('Mandibular arch',1,[(-105+7*f,-62,12,15,2),(-99+6*f,-53,26,30,2.4),(-79,-30,42,53,2.4),(-59,-13,49,51,2.4),(-41,-5,48,36,2)],14)
 m=J['mouth'][2]-I
 path('Orbicularis oris',2,[(m+h,y,w,d,2) for h,y,w,d in [(-22,-72,20,13),(-5,-68,33,23),(9,-69,30,23),(20,-72,19,17)]],11)
 r.bulb('Mental pad',3,[0,-78,I+m-23],[21,12,13],13)
 r.rail('Nasal bridge',1,[[0,-77,I+21],[0,-84,I+2],[0,-94,I-22]],[11,7,8],[7,6,6],9)
 path('Septal cartilage',3,[(-43,-90,3,5,2),(-37,-97,7,10,2),(-31,-96,9,14+3*(1-f),2),(-17,-90,7,11,2),(8,-79,6,6,2)],7)
 for name,h in [('Upper teeth',3),('Lower teeth',-5)]:
  for i,u in enumerate(np.linspace(-1.37,1.37,14)):r.bulb(name+str(i),5,A(25*np.sin(u),-56-28*np.cos(u),I+m+h),(3.25,3.6,4.6),role=0,count=10)
 r.bulb('Tongue',5,[0,-51,I+m-9],[22,29,7],role=0)
 for s,t in [(1,'.L'),(-1,'.R')]:
  r.tag=t
  def a(x,y,z):return A(s*x,y,I+z)
  c=30 if f else 32;j=J['eye'+t]=a(c,-76 if f else -75,0)
  r.bulb('Globe',5,j,(12,12,12),role=0,count=48)
  for n in [-1,1]:
   arc=[a(c+19*np.cos(t0),-72+5*np.cos(t0),n*15*np.sin(t0)) for t0 in np.linspace(.06,3.08,13)]
   r.rail('Orbital rim'+str(n),1,arc,4.5,5,role=0,axis=[-s,0,0])
   r.rail('Tarsal support'+str(n),3,[j+a(11*np.cos(t0),-9.7,n*6*np.sin(t0))-A(0,0,I) for t0 in np.linspace(.13,3,10)],1.4,1.8,role=0,axis=[-s,0,0])
  r.belly('Brow',a(8,-80,13),a(59,-58,9),[0,-9,4],9,10,12,.52)
  r.belly('Zygomatic arch',a(26,-75,-21),a(69,-5,-16),[s*11,-5,4],14,13,12,.67,1)
  r.bulb('Malar cushion',4,a(39,-61,-28),(22,21,27),17)
  r.belly('Smile sling',a(54,-56,-22),a(23,-82,m),[s*2,-2,3],13,12,19,.64)
  r.bulb('Ala',3,a(10,-94,-35),(7,8,6),6)
  r.bulb('Vestibule',3,a(9,-100,-40),(3.2,4,2.5),2,role=-1)
  r.belly('Ramus',a(52,-1,-23),a(41,-8,-77),[s*2,2,-1],9,20,10,.7,1)
  r.belly('Masseter',a(58,-36,-24),a(40,-17,-79),[s*1,-2,3],12 if f else 14,24,17,.62)
  r.bulb('Buccal pad',4,a(40,-46,-46),(19,28,25),18)
  x=70 if f else 74
  r.loft('Pinna',3,[(I+h,s*(x+dx),y,w,d)for h,dx,y,w,d in [(-48,3,2,3,4),(-39,4,0,6,9),(-21,6,5,8,16),(-4,8,9,8,19),(10,8,10,7,14),(16,6,9,4,4)]],6)
  r.bulb('Concha',3,a(x+17,2,-18),(7,9,13),3,-1)
  r.belly('Antihelix',a(x+10,11,-29),a(x+11,2,5),[1*s,5,0],3.8,4,3,.58,3)
  r.bulb('Tragus',3,a(x+11,-6,-20),(5,4,6),4)
  r.bulb('Scapha',3,a(x+17,15,1),(5,6,11),2,-1)
 r.tag=''

