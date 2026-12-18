from field import *
def hands(r):
 for sign,s in [(1,'.L'),(-1,'.R')]:
  a=np.array(r.j['elbow'+s]);b=np.array(r.j['wrist'+s])
  def pt(x,y,z):return b+vec(x*sign,y,z)*L
  L=.924 if r.f else 1.
  for i,tag in enumerate(['Radius','Ulna']):
   n=1 if i else -1
   r.spindle('bone',tag+s,a+vec(0,6*n,-4),pt(0,18*n,-7),10,10,8)
   r.spindle('tendon','Flexor'+str(i)+s,pt(-5,n*12,115),pt(-6,n*12,-66),7,8,9)
  r.spindle('muscle','Pronator'+s,a+vec(-sign*16,-15,10),pt(-10,-3,5),22*L,24*L,12,shift=(sign*6,-7))
  # Separate carpus, thenar eminence, ulnar support and metacarpals
  r.ball('bone','Carpus'+s,b,(18*L,25*L,16*L),8)
  r.loft('soft','Palmar fascia'+s,[(b[2]+z*L,b[0]+sign*x*L,b[1]+y*L,w*L,d*L,2.48) for z,x,y,w,d in [(-109,6,-1,5,19),(-99,6,-3,12,38),(-77,6,-2,14,42),(-44,4,0,16,37),(-17,1,0,16,28),(3,0,1,19,27),(32,-10,7,21,28),(65,-19,11,22,28),(98,-27,18,18,23)]],11)
  r.spindle('muscle','Thenar'+s,pt(-6,-4,-17),pt(-19,-29,-79),14*L,18*L,8)
  r.spindle('muscle','Hypothenar'+s,pt(-6,9,-23),pt(-5,25,-95),11*L,14*L,7)
  for i,(y,length,rad) in enumerate([(-33,76,9.1),(-10,86,9.3),(13,79,8.7),(34,64,7.75)]):
   dz=[-94,-99,-95,-87][i]
   start=pt(5,y,dz);end=pt(2,y+y*.14,dz-length)
   r.j['digit'+str(i)+s]=start;r.j['tip'+str(i)+s]=end
   r.spindle('bone','Metacarpal'+str(i)+s,pt(1,y*.4,-9),start,7*L,7*L,5)
   r.ball('fat','MCP pad'+str(i)+s,pt(-1,y,dz+5),(10*L,10*L,14*L),5)
   for j,(lo,hi) in enumerate([(0,.46),(.46,.74),(.74,1)]):
    r.spindle('bone',f'Phalanx{i}.{j}'+s,start+(end-start)*lo,start+(end-start)*hi,rad*.55,rad*.49,2,coat=.85)
   r.spindle('soft','Finger'+str(i)+s,start-vec(0,0,-9),end,rad*L,rad*.92*L,3.6,profile=[(0,.89),(.13,1.03),(.36,.9),(.49,.94),(.66,.83),(.78,.86),(.91,.79),(.98,.43),(1,.14)],coat=1.)
  t=pt(-11,-18,-44);mid=pt(-27,-53,-78);end=pt(-35,-65,-115)
  r.j['thumb'+s]=t;r.j['opposition'+s]=mid;r.j['thumbtip'+s]=end
  for i,(p,q) in enumerate([(t,mid),(mid,end)]):
   r.spindle('bone','Thumb ray'+str(i)+s,p,q,6.1,6.1,3)
   r.spindle('soft','Thumb pad'+str(i)+s,p,q,12.9*L if i==0 else 10.5*L,10*L,6 if i==0 else 4,profile=[(0,.88),(.34,1),(.75,.92),(1,.21 if i else .89)],coat=1.)
 return r
