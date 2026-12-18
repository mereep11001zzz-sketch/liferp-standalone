from forms import *
def skull(r):
 f=r.f;h=r.eye;A=r.c;N=A['nose']
 X,Y,W,Z=(30.2,-74.2,22,-61) if f else (32.9,-75.2,26.4,-64)
 def p(x,y,z):return a(x,y,h+z)
 r.j.update(jaw=p(0,0,-21),mouth=p(0,-89,Z))
 vault=([(-72,34,14,21),(-56,39,44,48),(-31,28,59,68),(-1,16,65,82),(22,8,68,92),(43,9,69,94),(70,14,63,88),(93,17,50,68),(109,20,32,44),(116,22,17,22),(119,22,3,4)] if f else [(-75,31,19,23),(-54,33,52,54),(-27,25,63,73),(0,14,69,85),(21,10,71,95),(45,11,72,96),(74,17,66,87),(94,20,51,71),(112,19,33,45),(119,19,14,17),(121,18,1,2)])
 r.form(1,'Cranium',[(h+z,0,y,x,d,2.15) for z,y,x,d in vault],12,1,N=96)
 r.form(1,'Maxilla',[(h+z,0,y,x,d,2.4) for z,x,y,d in [(-57,26,-57,17),(-40,40,-49,27),(-24,49,-46,30),(-9,48,-42,28),(11,35,-36,33),(26,23,-29,29)]],11)
 lower=[(-103,5,-76,7),(-99,17,-69,18),(-92,28,-53,34),(-83,39,-39,44),(-70,43,-36,41),(-54,38,-36,35)] if f else [(-112,7,-74,7),(-106,22,-62,24),(-98,36,-47,39),(-87,45,-37,46),(-75,49,-34,42),(-55,44,-33,37)]
 r.form(1,'Mandibular arch',[(h+z,0,y,x,d,2.53) for z,x,y,d in lower],12)
 r.bundle('Digastric',p(0,-64,Z-24),p(0,-7,Z-46),31,19,(0,-2,1),14,.63)
 r.oval(3,'Mental pad',p(0,-80,Z-29),(22,8,12),12)
 for s in [1,-1]:
  r.tag='.L' if s==1 else '.R';b=lambda x,y,z:p(x*s,y,z);D=42 if f else 49
  r.arc(1,'Ramus',[b(D,-19,-77),b(D+2,-14,-54),b(54,-3,-19)],[9,10,8],[18,16,8],11)
  r.arc(1,'Zygoma',[b(59,1,-15),b(60,-32,-15),b(50,-65,-17),b(21,-75,-17)],[7,6,10,6],[6,6,9,6],9,axis=[1*s,1,0])
  r.arc(1,'Supraorbital margin',[b(4,-82,15),b(27,-80,16),b(50,-69,11),b(56,-56,-3)],[6,9,8,6],[7,7,7,6],8,axis=[s,0,0])
  r.bundle('Masseter',b(53,-43,-20),b(D,-19,-76),10-1*f,20,(s,0,0),12,.58)
  r.bundle('Temporal',b(49,-24,-39),b(57,-3,57),14,45,(s*1,0,0),13,.3)
  r.bundle('Buccinator',b(39,-30,-45),b(W,-81,Z),17,15,(s*2,-4,1),11,.35)
  r.bundle('Zygomaticus',b(49,-68,-25),b(W,-84,Z),8,8,(2*s,-4,1),10,.47)
  r.oval(4,'Cheek pad',b(38-3*f,-55,-45),(19+2*f,28+3*f,29+f),18)
  r.oval(4,'Malar pad',b(38,-66,-24),(21,18+f,19),13)
  r.oval(3,'Infraorbital tissue',b(30,-74,-15),(19,10,10),11)
  r.oval(2,'Corrugator',b(20,-79,15),(21,10,11),10)
  r.j['eye'+r.tag]=b(X,Y,0)
  r.oval(1,'Orbital hollow',b(X,-87,0),(17,10,10),5,0,-1)
  r.oval(3,'Globe',b(X,Y,0),[12.05]*3,0,0,0,64)
  for sign,name in [(1,'Superior'),(-1,'Inferior')]:
   path=[b(X+13*x,Y-12*(1-x*x),x+sign*7*(1-x*x)) for x in np.linspace(-1,1,21)]
   r.arc(3,name+' tarsus',path,2.,2.3,op=0,axis=[s,0,0])
   r.arc(2,name+' orbicularis',[b(X+19*x,-74-9*(1-x*x),x+sign*13*(1-x*x)) for x in np.linspace(-1,1,21)],3.5,3.,op=0,axis=[s,0,0])
  for x in [-1,1]:r.arc(2,'Canthus'+str(x),[b(X+12*x,-79,x),b(X+18*x,-75,x)],1.8,op=0)
  # Root is buried along the temporal line. Rim folds back, then narrows to lobe.
  l=73 if f else 76
  r.oval(3,'Ear base',b(l-9,1,-12),(9,12,23),9)
  r.form(3,'Auricle',[(h+z,s*(l+dx),y,x,d) for z,dx,y,x,d in [(-42,-2,-1,2,3),(-35,-2,1,6,9),(-18,0,3,7,13),(0,1,9,8,17),(14,1,13,7,15),(22,0,13,4,8),(24,0,13,1,2)]],4)
  ear=r.parts['Auricle'+r.tag]['v'];ear[:,:,0]+=.31*s*(ear[:,:,1]-6)
  r.oval(3,'Concha',b(l+10,7,-6),(12,11,20),3,0,-1)
  r.oval(3,'Meatus',b(l+5,0,-12),(6,4,6),2,0,-1)
  r.oval(3,'Tragus',b(l,-5,-12),(5,5,6),3)
  r.oval(4,'Lobule',b(l-2,-1,-33),(6,7,9),4)
  r.oval(3,'Ala',b(11-f,-94-N*.3,-37),(6.5,7.6,6.2),6)
  r.oval(3,'Naris',b(8.3,-102-N*.3,-41),(3.3,5.4,2.45),1.4,0,-1)
  r.oval(2,'Philtrum',b(4.5,-87,-49),(4.5,6,10),6)
  for u in [1,-1]:
   for i,x in enumerate([3,9,15,20,24,27,30]):
    r.oval(5,('Upper' if u>0 else 'Lower')+' tooth '+str(i),b(x,-78+.042*x*x,Z+u*4.4),(2.8,3.7,4),op=0,N=16)
 r.tag=''
 r.form(1,'Nasal bridge',[(h+z,0,y,x,d) for z,y,x,d in [(-28,-89,8,10),(-18,-88,7,11),(2,-84,6,8),(19,-78,10,6)]],7)
 r.form(3,'Nasal cartilage',[(h+z,0,y+N*(-.7),x,d) for z,y,x,d in [(-45,-97,2,4),(-40,-99,5,8),(-35,-100+f,8-f*.7,10-f),(-30,-99,8,10),(-22,-95,6,8),(-11,-90,5,6)]],6)
 r.oval(2,'Orbicularis oris',p(0,-75,Z),(30,10,18),14)
 for sign in [1,-1]:
  q=[]
  for i in np.linspace(-1,1,37):
   crest=(1-i*i)**.6
   q.append((i*W,-89+6*i*i,h+Z+sign*(3.3+.7*G(abs(i)-.3,.17))*crest-.6*i*i,1.8+5*crest,.4+3.6*crest))
  r.form(3,'Upper lip' if sign>0 else 'Lower lip',q,4,frame=np.eye(3)[[1,2,0]],N=32)
 r.oval(5,'Tongue',p(0,-46,Z-9),(22,32,7),op=0)
 r.oval(3,'Larynx',p(0,-28,-127),(18,15,31),15)
