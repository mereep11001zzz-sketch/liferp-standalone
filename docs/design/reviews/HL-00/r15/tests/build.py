from structure import *
from cranium import head
from wall import abdomen,chest
from extremities import legs,hands
def make(s,frame=1,**params):
 r=Body(s,frame,**params)
 spines(r);abdomen(r);chest(r);head(r);hands(r)
 if frame in [420,492,544]:
  delta=np.array(r.cfg['tr'][str(frame)]['1'][0])-r.j['hip.L'];root=r.j['root']
  lean={420:0,492:26,544:7}[frame]
  for name,(k,v,t) in r.d.items():
   r.d[name]=(k,((v-root)@rot('x',lean).T+root+delta).astype('f'),t)
 legs(r);return r
if __name__=='__main__':
 for s in 'MF':
  for f in sys.argv[1:]:
   r=make(s,int(f));r.save(s);print(s,f,len(r.d),flush=True)
