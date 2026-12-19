from limbs import *
def finishWeights(weights,v,r,s,t,w):
 j=r.j;W=j['wrist'+t];x,y,z=v.T
 m,b,d=((v-W)@palm(s).T).T
 hand=w*S(d,-18,19);weights['Twist'+t]*=1-S(d,-18,19)
 thumb=hand*S(-b+.42*m,34,56)*S(d,22,55)*S(d,113,84)+hand*S(-b+.42*m,51,60)*S(d,84,113)
 rest=hand-thumb;tot=0;last=0
 for g,h in enumerate([-18,2,21,120,0]):
  Q=[j['f%d.%d'%(g,i)+t] for i in range(4)]
  ray=unit(Q[-1]-Q[0]);u=v@ray
  if g==4:local=thumb
  else:
   zone=S(b,h*(1+.26*S(d,80,154))+3,h*(1+.26*S(d,80,154))-3)
   local=rest*(zone-last);last=zone
  mix=0
  for i in [2,1,0]:
   a=13 if i else 18;tau=S(u-Q[i]@ray,-a,a)
   weights['Digit%d.%d'%(g,i)+t]=local*(tau-mix);mix=tau
  tot+=local*mix
 weights['Palm'+t]=hand-tot
 depth=r.H-z;leg=S(depth,-78,189)*S(abs(x),222,190)
 cut=S(depth,108,195)
 leg*=S(s*x,-71,71)*(1-cut)+cut*(s*x>0)
 K=j['knee'+t];cap=G(z-K[2],37)*S(-y,22,55)*.73
 calf=S(z-K[2],85,-92);ft=S(z,162,56);toe=S(-y,116,160)
 weights['Thigh'+t]=leg*(1-cap)*(1-calf)
 weights['Patella'+t]=leg*cap
 weights['Shin'+t]=leg*(1-cap)*calf*(1-ft)
 weights['Foot'+t]=leg*ft*(1-toe);weights['Toe'+t]=leg*ft*toe

