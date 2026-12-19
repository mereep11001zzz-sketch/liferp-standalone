from motion import *
from poses import eye,act
import csv
from shoot import add,save,jobs
for k in ['Mz','Fz']:
 r=Rig(k);d=work/k
 fpath=out/'data'/(k+'-move.csv')
 grid1=list(csv.reader(fpath.open()))
 for i in range(100,140):
  name,q=act(i);v=r.face(*q);u=extras(r.r,q[2])
  np.savez(d/'pose'/('%03d.npz'%i),v=v,t=r.t,**u)
  grid1[i+1]=[i,'face',q,max(norm(v-r.v)),0,'',*eye(r,v)]
 with fpath.open('w',newline='') as fp:csv.writer(fp).writerows(grid1)
 # 0.1-frame samples around closing, opening and smile overlap.
 s=k[0];add(s+'-eyelids',[(k,'pose/%03d'%i,0) for i in [100,102,103,114,115,116,119,120]],167,88,r.eye,434)
save('lids')
