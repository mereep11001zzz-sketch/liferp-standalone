from motion import *
for k in ['Mz','Fz']:
 r=Rig(k)
 for key,vals in [('newBlink',(0,1,0)),('newBoth',(1,1,0)),('newArm',None),('newHalf',None)]:
  u=r.face(*vals) if vals else r.lift(1 if key=='newArm' else .5)[0]
  np.savez(r.d/(key+'.npz'),v=u,t=r.t,**extras(r.r))
