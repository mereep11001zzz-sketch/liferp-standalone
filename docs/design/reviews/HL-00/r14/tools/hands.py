"""Forearm and hand. Stations run from the elbow to the fingertips.
The radial border is toward -Y. In each mirrored hand -u is volar."""
from field import *

def hands(r):
 c=r.par;female=r.f;sc=.924 if female else 1.
 fat=c.get('fat',1.)-1.;dist=c.get('dist',0.)
 for sign,tag in [(1,'.L'),(-1,'.R')]:
  E=np.array(r.j['elbow'+tag]);W=np.array(r.j['wrist'+tag])
  L=E[2]-W[2];sx=sign*sc
  def pt(u,y,d):return W+vec(sx*u,sc*y,-sc*d)
  def path(k,name,rows,band,coat,shift=False):
   g=[]
   for d,x,y,a,b,*power in rows:
    if shift:
     v=E+(W-E)*d
     v[:2]-=(W-E)[:2]*max(0,d-1.)
     q=pt(x,y,0)+(v-W)
    else:q=pt(x,y,d)
    g.append((q[2],q[0],q[1],a*sc,b*sc,*(power or [2.])))
   r.loft(k,name+tag,g[::-1],band*sc,coat*sc,m=40)
  def shaft(k,name,rows,b=12.,f=1.1):path(k,name,rows,b,f,True)
  def bone(name,A,B,rad):
   # Epiphyses broaden beyond the shaft. Do not count the contact pad twice.
   r.spindle('bone',name+tag,A,B,rad*sc,rad*sc*.9,2.5*sc,[(0,.22),(.07,.96),(.18,.92),(.48,.72),(.69,.79),(.90,1.),(1,.2)],coat=.55)
  # At the distal end the radius fans out toward the thumb. The ulna carries the olecranon.
  shaft('bone','Radius',[(.02,3,-10,3,2),(.08,3,-10,11,10),(.26,2,-13,8,7),(.6,0,-16,9,8),(.91,0,-14,14,14),(.99,1,-12,13,14),(1.03,1,-17,2,6)],6)
  shaft('bone','Ulna',[(-.084,4,15,5,6),(-.01,6,15,17,13),(.29,4,16,10,9),(.72,2,16,7,6),(.95,1,17,8,9),(1.,0,18,8,7),(1.02,0,17,3,4)],6)
  # Different compartments run around the two bones and converge independently into the wrist.
  fore=c.get('forearm',0.)+c.get('bias',0.)*sign*.2
  for volar in [True,False]:
   h=-1 if volar else 1
   profile=[(-.055,9,-5*h,10,11),(.06,12,-6*h,18,28),(.21,16,-7*h,21,33),(.38,17,-7*h,19,31),(.62,13,0,14,25),(.82,11,1,8,19),(.98,10,1,5,14),(1.12,8,0,4,10)]
   shaft('muscle','Deep flexors' if volar else 'Common extensor',[(a,x*h,y,u*(1-.07*female)+5*fore*G(a-.28,.26),v+4*fore*G(a-.3,.3)) for a,x,y,u,v in profile],17)
  shaft('muscle','Brachioradialis',[(-.16,8,-17,3,6),(-.04,1,-21,12,10),(.18,-3,-29,19+3*fore,15),(.35,-2,-29,15,13),(.58,0,-24,10,8),(.88,0,-23,3,3),(.96,0,-22,1,1)],14)
  shaft('muscle','Pronator teres',[(-.04,-12,16,3,4),(.08,-19,8,10,17),(.23,-20,-10,12,15),(.4,-14,-18,8,7),(.53,-7,-21,1,2)],12)
  shaft('muscle','Flexor carpi ulnaris',[(-.05,-10,18,5,7),(.06,-13,20,13,14),(.25,-11,26,16,13),(.48,-10,24,12,11),(.75,-8,21,8,7),(1.13,-9,18,2,2)],14)
  coat=3.2*fat-1.05*dist
  shaft('fat','Antebrachial cover',[(a,x,y,u+coat*G(a-.34,.32),v+coat*G(a-.34,.32)) for a,x,y,u,v in [(-.13,0,2,8,11),(-.02,0,3,32,31),(.18,-2,0,34,37),(.42,0,0,32,37),(.70,0,0,23,31),(.95,0,0,18,29),(1.08,0,0,14,26),(1.24,0,0,1,9)]],11)
  path('bone','Carpal arch',[(-11,0,0,5,16),(2,0,1,13,28),(15,1,0,15,31),(30,2,1,12,30),(38,2,0,4,18)],7,1)
  path('tendon','Palmar aponeurosis',[(-8,-9,-2,2,9),(9,-10,0,5,19),(38,-9,2,4,27),(66,-8,1,5,37),(85,-6,0,4,39),(98,-4,0,1,24)],8,1)
  path('muscle','Hypothenar',[(-4,-8,18,4,6),(22,-10,23,10,12),(48,-10,29,11,14),(68,-8,33,10,11),(86,-5,34,6,8),(95,-2,34,1,4)],8,1.25)
  path('fat','Palm cushion',[(9,-2,0,5,13),(29,-1,0,13,31,2.4),(60,0,1,14,41,2.8),(80,1,0,13,41,3.),(92,1,-3,10,36,2.6),(104,1,-8,4,21)],8,1.3)
  # Two independent digit-length tables. MCPs form an arch. Tips narrow in width and have a separate pulp.
  layout=[(-33,95,78,8.8),(-10,99,84,8.9),(13,95,79,8.45),(34,87,63,7.45)] if female else [(-33,94,80,9.),(-10,99,88,9.3),(13,95,82,8.8),(34,87,65,7.85)]
  for i,(y,d,length,radius) in enumerate(layout):
   name=str(i)
   x=(4.5,6,5,1.5)[i]
   def finger(h):return pt(x-4*h*h,y+(i-1.5)*1.8*h,d+length*h)
   r.j['digit'+name+tag]=finger(0);r.j['tip'+name+tag]=finger(1.)
   bone('Metacarpal '+name,pt(2,y*.63,20),finger(.03),8.6)
   for j,(a,b) in enumerate([(0,.46),(.46,.738),(.738,.958)]):bone('Phalanx '+name+'.'+str(j),finger(a),finger(b),5.8-j*.7)
   if i!=3:
    path('muscle','Interosseous '+name,[(23,3,y*.64+8,3,4),(44,5,y*.8+9,10,9),(69,4,y*.93+10,9,8),(d+7,3,y+11,4,3)],8,1)
   for j in [-1,1]:
    path('tendon',('Digital flexor ' if j<0 else 'Dorsal hood ')+name,[(-51,-14+8*j,8+y*.44,2,2),(-1,9*j,y*.54,2.3,2.8),(42,3+j*9,y*.79,2,2.9),(d,x+j*6,y,1.6,3),(d+.36*length,x-1+j*5,y,1.3,2.6),(d+.77*length,x-3+j*4,y+(i-1.5),1,2)],3,.62)
   path('fat','Metacarpal pad '+name,[(d-33,-4,y*.81,4,6),(d-15,-5,y*.97,8,10),(d,-3,y,7,10.2),(d+12,0,y,4,8),(d+18,1,y,2,3)],5,1.4)
   sections=[(-.27,1.),(-.12,1.25),(.01,1.14),(.17,.96),(.32,.91),(.45,.926),(.52,.855),(.65,.796),(.74,.806),(.81,.754),(.907,.755),(.969,.644),(1.,.28)]
   path('soft','Digit sheath '+name,[(d+length*h,x-4*h*h,y+(i-1.5)*1.8*h,radius*k*(1-.14*S(h,.71,.94)),radius*k*.94,2.25+.42*S(h,.7,.94)) for h,k in sections],3.7,1.)
   path('fat','Pulp '+name,[(d+length*h,x-4*h*h-offset,y+(i-1.5)*1.8*h,radius*k,radius*k*1.1) for h,offset,k in [(.741,3,.22),(.83,3.6,.48),(.91,3.4,.59),(.97,2.6,.5),(1.,2,.24)]],3.7,.97)
  # CMC first ray. First web and thenar are attached to the metacarpal, independently from thumb pulp.
  A=pt(-7,-17,24);B=pt(-21,-48,62);C=pt(-25,-59,88);D=pt(-24,-62,110)
  r.j['thumb'+tag]=A;r.j['opposition'+tag]=B;r.j['thumbtip'+tag]=D
  bone('Pollex metacarpal',A,B,8.)
  bone('Pollex proximal',B,C,6.3);bone('Pollex distal',C,D,5.8)
  path('muscle','Thenar fan',[(0,-8,-11,2,7),(17,-12,-17,10,15),(34,-14,-25,13.2,19),(46,-15,-30,12.3,19),(63,-16,-35,9.2,14),(76,-12,-32,3,4)],10,1.3)
  path('muscle','Adductor pollicis',[(35,-5,0,2,3),(49,-8,-11,7,15),(62,-12,-25,8,18),(75,-14,-35,4,11),(84,-12,-36,2,4)],8,1.1)
  path('soft','Pollex sheath',[(30,-13,-24,5,9),(51,-19,-39,12.1,15),(64,-21,-49,11,12.8),(75,-23,-55,9.6,10.4),(88,-25,-59,9.3,10.3),(101,-25,-61,8.8,9.3),(108,-24,-62,6,6),(111,-24,-62,2,3)],4,1.15)
  path('fat','Pollex pulp',[(86,-28,-58,2,4),(97,-29,-58,6,8),(104,-28,-59,6,7),(110,-25,-61,2,3)],4,1.)
 return r
