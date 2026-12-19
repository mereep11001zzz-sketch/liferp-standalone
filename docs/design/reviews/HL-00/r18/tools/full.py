import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from stage import *
def build(k):
 clear();arm,o,aux,c=make(k);d=root/k
 capture(k,arm,o,aux,range(180) if len(k)==2 else [0,6,11,28,68,83,93,108,148,168,179])
 if len(k)>2:return
 text=bpy.data.texts.new('guide.json');text.write((d/'guide.json').read_text())
 parts=json.loads(text.as_string())['parts']
 layers=[group(name,True) for name in ['01 Skeleton','02 Muscle + tendon','03 Support','04 Fat','05 Lumen']]
 with np.load(d/'internal.npz') as g:
  for n in g.files:
   l,role,blend,_=parts[n]
   if l==5:continue
   a=g[n];h,m=a.shape[:2];p=np.arange(h*m).reshape(h,m);q=np.roll(p,-1,1)
   tri=[np.stack(t,2).reshape(-1,3) for t in [(p[:-1],q[:-1],p[1:]),(q[:-1],q[1:],p[1:])]]
   i=np.arange(1,m-1);cap=np.c_[0*i,i+1,i];tri.extend([cap,cap[:,::-1]+(h-1)*m])
   ob=mesh(n,layers[l-1 if role!=-1 else -1],a.reshape(-1,3),np.vstack(tri),l);ob['blend_mm']=blend;ob['role']=role
 g=np.load(d/'bed.npz');mesh('Interface before mantle',group('06 Deep surface',True),g['v'],g['t'],3)
 from tracking import tracking
 tracking(k,arm)
 write(k[0])
for k in sys.argv[sys.argv.index('--')+1:]:build(k)
