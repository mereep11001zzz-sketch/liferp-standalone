from field import *
def lower(r):
 c=r.par;F=r.f;g=r.j['root'][2];fat=c['fat'];T=c['thigh'];fx=fat-1
 H=c['height'];L=c['leg'];W=c['pelvis']*.5
 r.spindle('bone','Lumbar spine',(0,36,g-23),(0,43,g+268),23,18,13)
 r.ball('bone','Sacrum',(0,65,g+39),(51,20,64),12)
 r.loft('bone','Pelvic ring',[(g+h,0,11,w+W,b,2.27) for h,w,b in [(-72,38,47),(-39,80,65),(6,97+10*F,70),(58,113+12*F,78),(112,128+9*F,72),(148,111,55),(156,46,34)]],18)
 r.ball('muscle','Pelvic diaphragm',(0,0,g-34),(87+4*F,82,63),23)
 for side,s in [(1,'.L'),(-1,'.R')]:
  hp=(99 if F else 89)+W;kn=(104 if F else 110)+.32*W;an=112 if F else 122
  knee=(458 if F else 488)+L*.5;ankle=74 if F else 79
  a=vec(hp*side,7,g);b=vec(kn*side,-12,knee);e=vec(an*side,9,ankle)
  r.j.update({'hip'+s:a,'knee'+s:b,'ankle'+s:e})
  def lump(k,key,x,y,z,dims,band):
   r.ball(k,key+s,(side*x,y,z),dims,band)
  lump('bone','Ilium',hp-16,24,g+75,(49,56,76),13)
  lump('bone','Trochanter',hp+23,8,g-6,(23,29,38),11)
  lump('muscle','Gluteus medius',hp+9,32,g+29,(46+F*4,52,93),22)
  lump('muscle','Gluteus maximus',hp*.84,66,g-3,(68+3*F,51+5*F,107+F*6),28)
  lump('fat','Gluteal pad',hp*.84,76,g-14,(63+F*9+8*fx,42+11*F+15*fx,84+8*F),20)
  r.spindle('bone','Femur'+s,a,b,20,21,9)
  lump('bone','Condyles',kn,-10,knee,(40-3*F,35,38),10)
  lump('bone','Patella',kn,-52,knee+4,(24,13,26),8)
  r.spindle('tendon','Patellar tendon'+s,b+vec(0,-34,31),b+vec(0,-32,-61),14,10,10)
  def centre(h):
   if h<knee:return an+(kn-an)*(h-ankle)/(knee-ankle)
   return kn+(hp-kn)*sat((h-knee)/(g-knee))
  # Medial adductors leave a free interval below the groin. Lateral head reaches the greater trochanter.
  for key,ax,ay,w,d in [('Adductors',-33,6,41,61),('Vastus lateralis',23,-14,45,63),('Rectus femoris',0,-42,46,46),('Hamstrings',5,39,56,51)]:
   shape=[]
   for q,fac in [(-.07,.20),(.016,.50),(.16,.66),(.29,.82),(.5,.96),(.72,1),(.86,.94),(1,.73),(1.15,.33),(1.22,.09)]:
    z=knee+q*(g-knee);thickness=fac*(1-.03*F)
    direction=G(q-.52,.32)
    dx=ax*fac+T*direction*(.52 if ax>0 else .17)
    dy=ay*fac-T*.19*direction*(ay<0)
    yg=-10+15*sat(q)
    bulge=T*G(q-.56,.26)
    shape.append((z,side*(centre(z)+dx),yg+dy,(w+bulge*(.72 if ax>=0 else .17))*thickness,(d+bulge*.74)*thickness))
   r.loft('muscle',key+s,shape,23)
  dr=fx*15-c['dist']*6
  for layer,name in [('muscle','Iliotibial bed'),('fat','Thigh mantle')]:
   shape=[]
   for q,u,v in [(-.10,31,37),(0,43,47),(.13,50,58),(.35,61,74),(.58,71,88),(.79,77,93),(.98,76,90),(1.14,63,77),(1.31,43,59)]:
    z=knee+q*(g-knee);gain=G(q-.70,.50);d=(F*8+dr+1 if layer=='fat' else -6)*gain
    shape.append((z,side*centre(z),-9+14*sat(q),u+d,v+d,2.05))
   r.loft(layer,name+s,shape,16 if layer=='fat' else 23)
  r.spindle('bone','Tibia'+s,b,e,18,19,8,shift=(0,-8))
  r.spindle('bone','Fibula'+s,b+vec(side*24,0,-23),e+vec(side*21,0,-6),9,10,8)
  for g0,key in [(0,'Anterior compartment'),(1,'Soleus')]:
   arr=[]
   for q,wid,dep,cy in [(-.055,28,26,12),(.11,28,29,12),(.25,29,32,14),(.43,36,42,17),(.62,47,51,14),(.73,48,50,7),(.87,42,42,-1),(.96,37,36,-9),(1.075,29,33,-6),(1.13,9,12,-8)]:
    z=ankle+q*(knee-ankle);dx=4*G(q-.62,.22)
    arr.append((z,side*(centre(z)+dx),cy+(-9 if not g0 else 11),wid*(1-.08*F),dep*(.80 if g0 else .77)))
   r.loft('muscle',key+s,arr,14)
  for fac in (-1,1):
   r.spindle('muscle','Gastrocnemius'+str(fac)+s,e+vec(0,24,(knee-ankle)*.26),b+vec(side*fac*19,24,18),22,31,17,shift=(side*fac*5,14))
   lump('bone','Malleolus'+str(fac),an+fac*25,8,ankle-8*fac,(8,12,14),7)
  r.spindle('tendon','Achilles'+s,e+vec(0,36,146),e+vec(0,32,-48),11,13,9)
  # Forefoot fan is slightly toe-out. The medial arch rises between the load pads.
  foot(r,s,side,an,ankle)
def foot(r,s,side,an,ankle):
 F=r.f;L=.935 if F else 1.;D=1-.07*F
 def f(x,y,z):return vec(side*(an+x-y*.042),y*L,z*L)
 def pad(k,key,center,span,bend):
  r.ball(k,key+s,center,np.array(span)*D,bend)
 pad('bone','Talus',f(0,-5,64),(26,32,28),11)
 pad('bone','Calcaneus',f(0,22,36),(26,31,26),10)
 pad('fat','Heel pad',f(-1,20,23),(32,38,25),13)
 r.spindle('tendon','Plantar fascia'+s,f(13,15,21),f(18,-147,14),13,12,9)
 # Y cuts, X=medial/lateral, Z=dorsal. Local cross-sections are actual closed solids.
 mat=np.array([[side,0,0],[0,0,side],[0,-1,0]])
 arr=[]
 for y,x0,z,rx,rz in [(47,-2,38,16,21),(29,0,44,30,39),(4,1,48,34,45),(-30,4,50,34,36),(-60,7,41,34,28),(-95,5,31,43,26),(-131,1,23,49,22),(-148,-3,19,46,19),(-165,-9,17,35,12),(-171,-10,17,27,6)]:
  arr.append((-y*L,an+x0-y*.042,z*L*side,rx*D,rz*L,2.3))
 r.loft('muscle','Dorsum'+s,arr,10,basis=mat)
 pad('fat','Metatarsal pad',f(1,-130,11),(49,31,13),8)
 pad('fat','Outer edge',f(23,-61,18),(15,64,16),12)
 for j,(x,end,radius) in enumerate([(-36,205,10.7),(-11,204,7.5),(9,197,7.15),(27,187,6.55),(44.5,174,5.22)]):
  x*=D;y=-145+3*j
  start=f(x,y,16);tip=f(x+(j-1)*.89+2.2*(j==4),-end,11)
  r.spindle('bone',f'Metatarsal{j}'+s,f(x*.53,-56,30),start,6,6,4)
  r.spindle('bone',f'Toe{j}'+s,start,tip,radius*.45,radius*.45,3,coat=.8)
  r.spindle('soft',f'Digit pad{j}'+s,start,tip,radius*D,radius*D+.65,2.4,profile=[(0,.78),(.19,1),(.59,.8),(.78,1),(.92,.84),(1,.18)],coat=1.12)
  pad('fat','Toe tip'+str(j),tip+vec(0,9, -3 if j<2 else -4),(radius*.86,10,7.6),2.5)
