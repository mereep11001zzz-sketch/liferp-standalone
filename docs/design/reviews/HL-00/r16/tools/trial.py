from motion import *
from grip import gesture,classify,cKDTree
def run(k):
 r=Rig(k)
 ids,*_,thumb,index=classify(r.v,r.j,1)
 mask=np.zeros(len(r.v),bool);mask[ids]=True;sub=r.t[mask[r.t].all(1)]
 q={'t':np.searchsorted(ids,sub)}
 for mode in ('pinch','fist','spread'):
  for scale in ([.29,.34,.39,.41,.43,.45,.46,.47,.48,.49,.5,.51,.52,.53,.54,.56,.58,1] if mode!='spread' else [1]):
   v=gesture(r,1,mode,scale)
   p=v[ids];d=cKDTree(p[index]).query(p[thumb])[0].min()
   q[mode+'_'+str(scale)+'_'+str(round(float(d),2))]=p
   if scale==1:np.savez(r.d/(mode+'.npz'),v=v,t=r.t)
 np.savez(work/(k+'hands.npz'),**q)
for k in ['Mz','Fz']:run(k)
