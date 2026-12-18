"""r14. Signed anchors in millimetres, local X points to the lateral side.
Pelvis builds from a tilted iliac ring, each femur receives four muscle paths.
The adipose layer follows its own sectional law, independent of muscle scaling.
"""
from field import *
def lower(r):
 c=r.par;female=r.f;g=r.j['root'][2];p=c['pelvis']*.5
 fat=c['fat']-1.;storage=c.get('legfat',0)+fat*13.-c['dist']*8.
 slope=np.deg2rad((12.5 if female else 10.5)+c.get('tilt',0))
 depth=c.get('pdepth',0)*.5
 # Different templates for iliac width, acetabular separation, hip-knee offset and sagittal depth.
 if female:X,Y,Z,B,E,K,A=96.,4.,g,93.,100.,459.,69.
 else:X,Y,Z,B,E,K,A=86.,5.,g,95.,105.,487.,73.
 X+=p;B+=.33*p;K+=c['leg']*.48
 pelvis=lambda x,y,z:vec(x,Y+y*np.cos(slope)-z*np.sin(slope),g+y*np.sin(slope)+z*np.cos(slope))
 r.spindle('bone','Lumbar bodies',pelvis(0,36,70),[0,39,g+245],18,16,8,shift=(0,-13))
 r.spindle('bone','Sacral wedge',pelvis(0,72,-23),pelvis(0,43,126),48,22,12)
 r.spindle('bone','Pubic arch',pelvis(0,-43,-56),pelvis(0,-55,1),39,14,9)
 r.loft('soft','Pelvic floor',[(g+h,0,y,rx,ry) for h,y,rx,ry in [(-113,-21,13,11),(-102,-10,30,32),(-79,-10,53,57),(-29,4,X-2,70),(41,9,X+15,77),(104,11,X+15,75),(147,14,46,39)]],18)
 for s,tag in [(1,'.L'),(-1,'.R')]:
  def il(x,y,z):return pelvis(s*x,y,z)
  H=vec(s*X,Y,g);D=vec(s*B,-10-(1 if female else 0),K);W=vec(s*E,8,A)
  r.j.update({'hip'+tag:H,'knee'+tag:D,'ankle'+tag:W})
  def rail(layer,name,start,end,width,deep,band,**kwargs):
   r.spindle(layer,name+tag,start,end,width,deep,band,**kwargs)
  def arc(layer,name,stations,band,skin=1.5):
   r.loft(layer,name+tag,[(z,s*x,y,a,b,pw) for z,x,y,a,b,pw in stations],band,skin)
  wing=X+(35 if female else 39)
  crest=il(wing,-28-depth,121);isch=il(.73*X,23,-52)
  rail('bone','Iliac wing',il(X-7,12,4),il(wing,5,134),22,56+depth,10,shift=(s*5,-14))
  rail('bone','Ischium',isch,H,15,19,9)
  rail('bone','Pubic ramus',il(8,-48,-35),H,13,14,9)
  rail('bone','Sacroiliac buttress',il(8,60,88),il(wing,27,82),29,21,10)
  neck=il(X+31,1,-24)
  rail('bone','Femoral neck',H-vec(16*s,0,0),neck+vec(18*s,2,-4),17,18,9)
  shaft=D+vec(s*7,0,7)
  rail('bone','Femur',neck,shaft,15,15,8,shift=(s*4,-13),profile=[(0,.47),(.06,.97),(.32,1),(.68,1),(.93,1.15),(.987,1.25),(1,1.22)])
  for i in (-1,1):
   rail('bone','Femoral condyle '+str(i),D+vec(i*s*18,-27,12),D+vec(i*s*18,32,3),24,22,9)
  tubercle=il(X+24,-7,-95)
  rail('muscle','Lateral gluteus',il(wing-15,10,119),neck+vec(s*9,0,-14),30,56,29,shift=(s*7,2))
  rail('muscle','Tensor fasciae latae',crest,tubercle,18,30,24,shift=(6*s,0))
  rail('muscle','Deep gluteus',il(.54*X,39,78),tubercle,71,57,30,shift=(s*6,2))
  # Fan of gluteus maximus sweeps down and out; left and right separate below sacrum.
  fx=(1 if female else 0);T=c['thigh'];f=storage
  def ha(z,x,y,a,b):
   return (g+z,x+.7*p,y,a,b,2.12)
  arc('muscle','Gluteus maximus',[ha(*q) for q in [(-152,110,35,25,11),(-123,105,52,45,29),(-89,84,59,65,45),(-42,70,63,70,51),(8,65,55,66,52),(69,65,45,57,42),(101,56,51,38,28),(129,56,56,22,9)]],28)
  arc('fat','Gluteal fascia',[ha(z,x,y,a+u*(7*fx+.5*f),b+u*(5*fx+.43*f)) for z,x,y,a,b,u in [(-166,107,41,31,14,.14),(-121,99,42,53,48,.82),(-67,82,54,76,59,1),(-25,76,58,75,62,1),(24,69,59,68,51,.91),(93,68,65,50,26,.32),(132,77,52,21,7,0)]],19)
  def at(t,x,y):
   return (1-t)*D+t*H+vec(s*x,y,0)
  rail('muscle','Adductor fan',il(.49*X,-23,-10),at(.04,-30,-2),35,51,19,shift=(-s*6,3))
  # Lofts follow the oblique femoral axis. Distal taper occurs at different heights for each vastus.
  def fem(layer,name,rows,band):
   arc(layer,name,[(P[2],abs(P[0]),P[1],a,b,pw) for h,x,y,a,b,pw in rows for P in [at(h,x,y)]],band)
  fem('muscle','Vastus lateralis',[(.04,22,-9,6,18,2),(.17,29,-12,18,32,2),(.32,33,-10,24+.67*T,47+.33*T,2.06),(.55,38,-8,25+.78*T,54+.31*T,2.14),(.75,40,-4,27+.55*T,51+.18*T,2.24),(.92,36,2,24,32,2),(1.01,26,0,11,14,2)],22)
  fem('muscle','Vastus medialis',[(.018,-22,-18,9,12,2),(.11,-25,-21,19+.31*T,28+.43*T,2),(.26,-21,-24,23+.47*T,37+.48*T,2.14),(.44,-15,-27,25+.36*T,42+.48*T,2.15),(.7,-8,-20,27,41,2),(.89,4,-12,9,21,2)],21)
  fem('muscle','Rectus femoris',[(.09,2,-29,14,10,2),(.21,4,-35,22,18+.23*T,2),(.46,8,-48,30+.56*T,28+.9*T,2.2),(.67,11,-51,35+.36*T,29+.78*T,2.2),(.86,12,-50,32,24+.18*T,2),(1.02,19,-43,21,16,2),(1.21,25,-39,10,9,2)],23)
  fem('muscle','Semitendinosus',[(.02,-28,22,9,10,2),(.23,-23,23,20,29,2),(.44,-18,30,30+.21*T,36+.3*T,2),(.68,-12,32,35,40,2.12),(.88,-11,27,23,32,2)],21)
  fem('muscle','Biceps femoris',[(.0,35,15,6,8,2),(.29,24,26,19,23,2),(.47,17,29,28+.11*T,32+.27*T,2),(.72,16,36,31,36,2),(.91,0,28,11,21,2)],22)
  rail('tendon','Iliotibial tract',neck+vec(23*s,-3,0),D+vec(39*s,-6,-32),7,16,16,shift=(s*5,0))
  # Fat follows superficial fascia around the tendons; broadest dorsolaterally at the upper thigh.
  fem('fat','Thigh hypodermis',[(z,x,y,a+u*(fx*5+f*1.17),b+u*(fx*6+f),pw) for z,x,y,a,b,u,pw in [
    (-.09,1,1,34,26,.04,2),(.04,-2,1,43,38,.17,2.17),(.2,-2,-2,46,47,.47,2.3),(.45,3,1,57,66,.91,2.16),(.69,6,4,65,79,1.,2.12),(.89,5,3,68,78,.84,2.11),(1.05,4,1,63,73,.58,2.12),(1.18,10,5,54,59,.17,2),(1.32,9,5,25,25,0,2)]],21)
  # Offset the patella from the trochlear axis; pose solver carries its station independently.
  apex=D+vec(s*1,-40,7);r.j['patella'+tag]=apex
  arc('bone','Patella',[(K+dz,B+du,D[1]+y,a,b,2.3) for dz,du,y,a,b in [(-17,1,-38,7,4),(-5,0,-39,18,9),(14,1,-40,21,10),(24,2,-40,19,9),(32,1,-37,10,5)]],9)
  rail('tendon','Patellar ligament',apex,D+vec(s*3,-33,-57),11,5,11)
  rail('tendon','Quadriceps tendon',apex,at(.29,5,-39),19,8,12)
  rail('soft','Infrapatellar cushion',D+vec(0,-24,11),D+vec(0,-18,-40),28,14,16)
  rail('soft','Popliteal fascia',D+vec(0,24,40),D+vec(0,22,-38),31,13,15)
  shin(r,s,tag,D,W,storage)
  foot(r,s,tag,W)
 return r

def shin(r,s,tag,D,W,storage):
 def axis(t,x,y):return (1-t)*W+t*D+vec(s*x,y,0)
 def line(k,n,start,end,a,b,w=12,**opts):
  r.spindle(k,n+tag,start,end,a,b,w,**opts)
 line('bone','Tibia',D+vec(0,-6,8),W+vec(-11*s,-3,-8),17,16,10,shift=(3*s,-11))
 line('bone','Fibula',D+vec(33*s,2,-24),W+vec(23*s,2,-14),7,7,9)
 line('bone','Tibial plateau',D+vec(-40*s,-6,-17),D+vec(43*s,-4,-18),29,18,10)
 line('bone','Medial malleolus',axis(.04,-19,-5),axis(-.046,-20,-7),9,12,7)
 line('bone','Lateral malleolus',axis(.063,21,3),axis(-.062,24,1),10,12,9)
 line('tendon','Calcaneal tendon',axis(.51,0,50),W+vec(0,41,-43),10,11,10,shift=(0,1))
 line('muscle','Tibialis anterior',axis(.94,19,-10),axis(.021,7,-21),16,19,15,shift=(-1*s,-5))
 line('muscle','Peroneals',axis(.87,26,5),axis(.011,17,6),13,19,14)
 line('muscle','Soleus',axis(.88,0,20),axis(.097,0,35),36,28,14)
 for x,name,h in [(-1,'Medial calf',.32),(1,'Lateral calf',.41)]:
  line('muscle',name,axis(1.06,19*x,21),axis(h,3*x,37),25 if x<0 else 22,32,14,shift=(x*s*9,8))
 f=storage*.28
 rows=[(q[2],q[0],q[1],a+f*u,b+f*u,pw) for z,x,y,a,b,u,pw in [(-.092,2,1,12,18,0,2),(-.002,2,8,25,35,.14,2.1),(.19,2,10,27,38,.38,2.1),(.36,2,8,31,38,.64,2.13),(.55,0,10,39,49,.92,2.15),(.71,-2,12,45,53,1,2.22),(.87,-2,5,43,46,.63,2.13),(.99,-2,1,40,36,.25,2),(1.06,0,0,31,26,0,2)] for q in [axis(z,x,y)]]
 r.loft('fat','Crural fascia'+tag,rows,14)

def foot(r,s,tag,W):
 # Local +Y is forward here. Column stations are transverse XZ sections, aligned to the toe-out angle.
 E=abs(W[0]);t=.935 if r.f else 1.
 a=.077 if r.f else .093
 c=np.cos(a);q=np.sin(a)
 basis=np.array([[s*c,q,0],[0,0,1],[s*q,-c,0]])
 base=W@basis.T
 def loc(x,y,z):return np.array([base[0]+x*t,z*t,base[2]+y*t])@basis
 def arch(k,name,rows,w,coat=1.55):
  r.loft(k,name+tag,[(base[2]+y*t,base[0]+x*t,z*t,rx*t,rz*t,p) for y,x,z,rx,rz,p in rows],w,coat,basis=basis,m=48)
 def span(k,name,u,v,a,b,bw=7):
  r.spindle(k,name+tag,loc(*u),loc(*v),a*t,b*t,bw)
 span('bone','Talus',(0,-17,68),(-7,40,46),21,16)
 span('bone','Calcaneus',(0,-47,23),(1,23,39),23,19)
 arch('fat','Calcaneal cushion',[(-56,1,20,8,6,2),(-47,1,24,25,22,2),(-21,0,22,31,24,2.36),(9,0,19,29,20,2.3),(39,2,17,21,13,2),(59,2,17,8,6,2)],9)
 arch('soft','Dorsal tendinous bed',[(-32,2,48,18,12,2),(-9,0,52,27,23,2.14),(18,-1,53,31,26,2.27),(44,-4,47,35,24,2.24),(82,0,36,42,22,2.17),(125,-1,23,43,16,2.22),(146,-3,19,36,10,2),(154,-5,20,21,6,2)],13)
 arch('tendon','Medial plantar aponeurosis',[(-22,-9,20,15,11,2),(10,-12,23,15,12,2),(58,-19,29,17,8,2),(98,-24,22,18,10,2),(145,-28,13,10,8,2)],8)
 arch('muscle','Abductor digiti minimi',[(-36,8,18,7,6,2),(18,18,20,13,13,2),(66,25,17,14,12,2),(112,29,13,16,11,2),(145,33,12,11,9,2)],8)
 arch('fat','Forefoot plantar pads',[(67,10,19,20,8,2),(93,3,17,36,12,2),(123,0,16,48,17,2.5),(141,-4,17,45,16,2.25),(154,-15,16,34,12,2.2),(161,-24,16,18,7,2)],8)
 for i,(x,end,h,root) in enumerate([(-37,206,10.7,150),(-11,204,8.1,148),(11,197,7.3,144),(30,186,6.7,139),(47,171,5.55,132)]):
  name=str(i+1)
  span('bone','Metatarsal '+name,(x*.47,48,37),(x*.95,root,18),6,7,4)
  span('bone','Phalanges '+name,(x*.90,root,15),(x,end-4,h),h*.62,h*.59,3)
  arch('soft','Toe pulp '+name,[(root-7,x*.88,16,h*.93,h*.9,2),(root+5,x*.97,15,h*.94,h,2.21),(.43*root+.57*end,x,12 if i==0 else 9.5,h*.84,h*.97,2.2),(end-11,x,h*.9,h*.94,h,2.31),(end-5,x,h,h*.81,h*.91,2),(end,x,h,h*.18,h*.27,2)],1.9,.84)
