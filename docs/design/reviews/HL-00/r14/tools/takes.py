"""Reproducible command tracks. Integer keys use 20fps units, every other frame sampled."""
from kinetics import *
from balance13 import measure
from grip import gesture
from reach import reach
import trimesh as tr
from scipy.interpolate import PchipInterpolator
def interp(f,*vals):return float(PchipInterpolator(*np.array(vals).T)(f))
def pulse(f,a,b,c,d):return float(S(f,a,b)*(1-S(f,c,d)))
def track(r):
 yield 1,dict(kind='rest')
 data=read(Path(os.environ['HL12'])/'data'/r.sex/'kinematics.json')
 for a in data:
  i=a['frame']
  if i not in [10,32,84,90,98,116,*range(69,148,2)]:continue
  yield i,dict(kind='arm',angle=a['armL'],plane=a['plane'])
 for i in range(150,227,2):
  smile=pulse(i,150,158,163,170)+pulse(i,199,206,212,226)
  jaw=pulse(i,180,188,191,198)+.69*pulse(i,208,214,216,225)
  blink=pulse(i,168,172,175,179)+pulse(i,201,206,208,213)+.62*pulse(i,214,217,218,222)
  yield i,dict(kind='face',smile=smile,jaw=jaw,blink=blink)
 for i in range(230,261,2):
  yield i,dict(kind='hand',mode='fist',amount=pulse(i,239,247,252,260),spread=pulse(i,230,233,235,241),travel=0.,hold=False)
 for start,key in [(264,'pinch'),(296,'rod'),(328,'thick')]:
  for f in range(0,31,2):
   yield start+f,dict(kind='hand',mode=key,amount=pulse(f,1,11,19,29),spread=0.,travel=0.,hold=12<=f<=18)
 for i in range(364,401,2):
  yield i,dict(kind='hand',mode='rod',amount=pulse(i,364,372,390,400),spread=0.,travel=pulse(i,374,379,382,388),hold=372<=i<=390)
 for start,k,sg in [(410,'shift',1),(434,'shift',-1),(458,'bow',1),(482,'squat',1)]:
  for f in range(0,23,2):
   a=pulse(f,0,10,12,22)
   yield start+f,dict(kind=k,amount=a,side=sg,twist=13*a if k=='bow' else 0)
 for start,standup,key in [(510,42,'slow'),(630,24,'brisk')]:
  for f in range(0,104,2):
   rise=f>=44
   ratio=1.-float(S(f,44,44+standup))
   amount=float(S(f,0,27))*ratio
   lean=34*float(S(f,0,21))-27*pulse(f,23,34,35,46)
   lean*=float(1-S(f,44+standup*.20,44+standup))
   yield start+f,dict(kind='sit',amount=amount,lean=lean,phase=key,local=f,rise=rise)
 for i in range(740,799,2):
  yield i,dict(kind='reach',amount=pulse(i,740,764,774,798))
class Dynamics:
 def __init__(self,r):
  self.r=r;self.prev=None
  h=r.j['ac.L'][2];x,y,z=r.v.T
  self.origin=(abs(x)<19)&(abs(z-h+103)<21)&(y<-70)
  self.inhale=G(z-h+133,104)*S(-y,37,96)*S(abs(x),164,86)
  self.mobile=S(-y,81,132)*G(abs(x)-74,58)*G(z-h+177,73)*float(r.f)
 def update(self,v,f):
  center=v[self.origin].mean(0)
  if self.prev is None:self.prev=center;self.vel=np.zeros(3);self.x=np.zeros(3);self.dx=np.zeros(3)
  speed=(center-self.prev)*10
  acc=(speed-self.vel)*10;self.vel=speed;self.prev=center
  for j in range(12):
   self.dx+=(-280*self.x-21*self.dx-.22*np.clip(acc,-4500,4500))/120.
   self.x+=self.dx/120.
  breath=1.46*np.sin(f*np.pi/51.)
  lag=np.tanh(self.x/4)*4
  v[:,1]-=self.inhale*breath
  v+=self.mobile[:,None]*lag
  return v,dict(breath=float(breath),lag=float(lag[2]),amplitude=float(np.max(abs(self.mobile*lag[2]))))
def pose(r,a):
 kind=a['kind'];ext={};m={};b={};mask=None
 if kind=='rest':p=r.v
 if kind=='face':
  p=expression(r,**{k:a[k] for k in ['smile','jaw','blink']})
  ext['v4'],ext['t4']=oral(r,a['jaw'])
 if kind=='hand':
  p,q,b=gesture(r,a['mode'],a['amount'],a['spread'],a['travel'])
  if q:
   ext['v1'],ext['t1']=q
   if a['hold']:m.update(minPad=float(min(min(t['gap'][:2]) for t in b)),maxPad=float(max(max(t['gap'][:2]) for t in b)),thumbTip=float(max(t['gap'][2] for t in b)))
 if kind=='arm':
  p=r.v.copy()
  for s in (1,-1):
   p,pts=arm(p,r,a['angle'],a['plane'],s);b[str(s)]=pts
  m['actual']=float(np.degrees(np.arccos(-unit(pts[1]-pts[0])[2])))
 if kind=='reach':
  p,ext,b=reach(r,a['amount'])
  m.update(under=b['under'],target=b['gap'])
 if kind in ('sit','squat','shift','bow'):
  p,b=support(r,kind,a['amount'],a.get('lean'),a.get('twist',0),a.get('side',1))
  if kind=='sit':
   q=tr.creation.box([540,430,50]);ext.update(v2=q.vertices+[0,295,380],t2=q.faces)
   if a['local']==0:r.state=Dynamics(r)
   p,aux=r.state.update(p,a['local']);m.update(aux)
  d,mask=measure(r,p,b);m.update(d)
 return p,ext,m,b,mask
def store(outdir,frames):
 cols=list(dict.fromkeys(k for row in frames for k in row))
 with outdir.open('w',newline='') as fp:
  wri=csv.DictWriter(fp,fieldnames=cols);wri.writeheader();wri.writerows(frames)
def run(key,mode='standard'):
 r=getbody(key,bind=True);rows=[];bones={};commands={};folder=w/key
 (folder/'motion').mkdir(exist_ok=True);(folder/'props').mkdir(exist_ok=True)
 last=None;before=None
 for f,a in track(r):
  if mode=='compound' and f not in [1,10,32,84,90,98,116,147,150,158,174,188,208,214,226,240,248,276,308,340,420,444,468,486,492,496,504] and not 510<=f<=612:continue
  p,ext,m,b,mask=pose(r,a)
  if mask is not None and last is not None and (mask&last).any():m['slide']=float(np.linalg.norm((before-p)[mask&last,:2],axis=1).max())/2
  if (not a.get('amount',1) and not a.get('spread') and a['kind']!='sit') or a['kind']=='face' and not sum(a[q] for q in ['smile','jaw','blink']):m['reset']=float(np.linalg.norm(p-r.v,axis=1).max())
  before=p;last=mask
  np.save(folder/'motion'/str(f),p.astype('f'))
  if ext:np.savez(folder/'props'/str(f),**ext)
  bones[str(f)]=b;commands[str(f)]=a;rows.append(dict(frame=f,**a,**m))
  if len(rows)%40==0:print(key,len(rows),f,flush=True)
 write(folder/'trace.json',bones);write(folder/'commands.json',commands)
 store(out/'data'/(key+'-motion.csv'),rows)
 write(out/'data'/(key+'-trace.json'),bones);write(out/'data'/(key+'-commands.json'),commands)
 print(key,len(rows),flush=True)
if __name__=='__main__':run(*sys.argv[1:])
