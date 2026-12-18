from structure import *
from cranium import head
from wall import abdomen,chest
from extremities import legs,hands
def make(s,frame=1,**params):
 r=Body(s,frame,**params)
 if frame in [90,116,492,544,420] and 'amount' in params:
  u=params['amount']
  for tag,idx in [('.L','1'),('.R','-1')]:
   arm=frame in [90,116]
   a,b,c=[r.j[x+tag] for x in (('ac','elbow','wrist') if arm else ('hip','knee','ankle'))]
   A,B,C=np.array(r.cfg['tr'][str(frame)][idx]);a1=a+u*(A-a)
   if arm:
    R=Rotation.from_matrix(align(b-a,B-A)).as_rotvec()
    rmat=Rotation.from_rotvec(u*R).as_matrix()
    b1=a1+rmat@(b-a);c1=a1+rmat@(c-a)
   else:
    c1=c+u*(C-c);axis=unit(c1-a1);l1=np.linalg.norm(b-a);l2=np.linalg.norm(c-b)
    d=np.linalg.norm(c1-a1);along=(l1*l1-l2*l2+d*d)/(2*d)
    pole=b+u*(B-b)-a1
    b1=a1+axis*along+unit(pole-axis*(axis@pole))*np.sqrt(max(0,l1*l1-along**2))
   r.cfg['tr'][str(frame)][idx]=[a1,b1,c1]
 spines(r);abdomen(r);chest(r);head(r);hands(r)
 if frame in [420,492,544]:
  delta=np.array(r.cfg['tr'][str(frame)]['1'][0])-r.j['hip.L'];root=r.j['root']
  lean={420:0,492:26,544:7}[frame]*params.get("amount",1)
  for name,(k,v,t) in r.d.items():
   r.d[name]=(k,((v-root)@rot('x',lean).T+root+delta).astype('f'),t)
 legs(r);return r
if __name__=='__main__':
 for s in 'MF':
  for f in sys.argv[1:]:
   r=make(s,int(f));r.save(s);print(s,f,len(r.d),flush=True)
