from build import *
from head import head
from limbs import appendages
from face import finish
from rig import bind
def resample(k):
 r=Study(k,json.loads((base/'data/inputs.json').read_text())['z']);core(r);appendages(r);head(r)
 dump=Path(os.environ['DUMP'])/k
 settings=json.loads((dump/'parts.json').read_text());count=0
 with np.load(dump/'sculpt.npz')as g:
  for n in g.files:
   l,role,b,M,v=r.m[n];new=g[n].reshape(v.shape)
   db,dr=settings[n]
   if abs(new-v).max()>.001 or b!=db or role!=dr:
    count+=1
    r.m[n]=(l,dr,db,M,new)
 previous=np.load(r.root/'skin.npz')['v'] if (r.root/'skin.npz').exists() else None
 generate(r);finish(k);bind(k)
 same=previous is not None and np.array_equal(previous,np.load(r.root/'skin.npz')['v'])
 print('Regenerated',k,'changed tissue objects',count,'same skin bytes as prior',same,flush=True)
if __name__=='__main__':
 for k in sys.argv[1:]:resample(k)
