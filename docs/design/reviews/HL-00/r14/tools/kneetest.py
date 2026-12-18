"""Local pilot: r13 used only for comparisons at frozen input times."""
from field import *
import lower,torso,kinetics,knee
import fast_simplification as ft
from scipy.spatial.transform import Rotation
from scipy.spatial import ConvexHull
import concurrent.futures as fu
def shinbody(s,kwargs):
 r=torso.chest(s,**kwargs)
 r.items={n:q for n,q in r.items.items() if n.startswith('Abdominal')}
 lower.lower(r)
 return r
def generate_leg(r):
 y,zs=np.arange(-245,176,2.4),np.arange(-13,1120,2.8)
 grid=Field([np.arange(-247,248,2.3),y,zs])
 for q in r.items.values():grid.sample(q)
 tension(grid,r)
 for i,z in enumerate(zs):
  if z>5:break
  np.maximum(grid.d[i],-z,out=grid.d[i])
 grid.d[-1]=1.
 v,t=grid.extract()
 r.v,r.t=ft.simplify(v,t,target_count=109000)
 r.v=r.v.astype('f');r.t=r.t.astype('i')
def simple_leg(Q,b,n,a,c):
 alpha=kinetics.sector(Q[:,2]-b[2],Q[:,1]-b[1],129)
 return Rotation.from_rotvec(a+(c-a)*alpha[:,None]).apply(Q-b)+n
def cycle(key,s,kw,solve=''):
 r=shinbody(s,kw)
 folder=w/key;folder.mkdir(exist_ok=True)
 file=folder/'1.npz'
 if not solve or not file.exists():
  generate_leg(r);np.savez(file,v=r.v,t=r.t)
 else:
  p=np.load(file);r.v=p['v'];r.t=p['t']
 r.hands=np.zeros(len(r.v),bool);r.control=np.zeros(len(r.v))
 r.j={k:np.array(q) for k,q in r.j.items()}
 b=r.j['knee.L'];g=r.j['hip.L'];h=(b[2]+g[2])*.5;ix=(r.v[:,0]>0)&(abs(r.v[:,2]-h)<2)
 thigh=r.v[ix,:2]
 rec={'id':key,'input':kw,'perimeter':ConvexHull(thigh).area,'width':float(np.ptp(thigh[:,0])),'depth':float(np.ptp(thigh[:,1])),'anchors':{k:q.tolist() for k,q in r.j.items() if k.startswith(('hip','knee','ankle','patella'))}}
 print(key,'width depth perimeter',*(round(rec[x],1) for x in ['width','depth','perimeter']),'euler',len(r.v)-.5*len(r.t),flush=True)
 if solve=='measure':return rec
 for f,action,amount,tilt in [(486,'squat',.352,None),(492,'squat',1.,None),(526,'sit',.6373012244,29.13551),(544,'sit',1.,7.),(420,'shift',1.,None)]:
  for fold,label in [(knee.bend,''),(simple_leg,'old')]:
   actual=knee.bend;knee.bend=fold
   p,B=kinetics.support(r,action,amount,tilt);knee.bend=actual
   if not label:
    a,t,c=B['1']
    flex=float(np.degrees(np.arccos(unit(t-a)@unit(c-t))))
    mid=(abs(r.v[:,2]-b[2])<89)&(r.v[:,0]>0)
    e=np.array(r.t)[mid[r.t].all(1)]
    u,v=e[:,0],e[:,1]
    scale=np.linalg.norm(r.v[v]-r.v[u],axis=1);d=np.linalg.norm(p[v]-p[u],axis=1)/np.maximum(scale,.05)
    edge=(r.v[v]+r.v[u])*.5
    vertical=(abs(r.v[v,2]-r.v[u,2])>.65*scale)&(scale>1.)
    front=float(np.median(d[vertical&(edge[:,1]<b[1]-26)]));back=float(np.median(d[vertical&(edge[:,1]>b[1]+24)]))
    rec[f]=dict(kneeFlex=flex,front=front,back=back)
   np.savez(folder/(label+str(f)+'.npz'),v=p,t=r.t)
 return rec
def one(n):
 return cycle(*n)
def run(run,keys):
 tests=[(s+run+name,s,kw,solve) for s in 'MF' for name,kw,solve in keys]
 with fu.ProcessPoolExecutor(max_workers=2) as pool: data=list(pool.map(one,tests))
 write(out/'knee'/(run+'.json'),data)
 return data
def plans(run):
 jobs=[]
 for s in 'MF':
  name=s+run
  for tag,fs,angle,cy,cz,W,H in [('rest',[1],42,0,552,615,1062),('rear',[1],165,0,552,615,1062),('squat',[492],85,-146,455,453,550),('sit',[544],82,-184,425,428,467),('fromfront',[544],30,-150,421,570,564),('seat',[544],79,-12,530,855,932),('steps',[1,486,492,526,544],90,-92,445,607,627),('foot',[1],40,-66,105,520,262)]:
   slots=[]
   for f in fs:
    options=[['../'+s+'13',f],[name,'old'+str(f)],[name,f]] if f!=1 else [['../'+s+'13',1],[name,1]]
    if tag=='steps':options=[[name,f]]
    for tag0,f0 in options:slots.append([tag0,f0,angle,0,cy,cz,0])
   jobs.append([str(out/'knee'/(name+'-'+tag)),slots,W,H,374 if tag!='steps' else 312])
 write(w/'knee.json',jobs)
if __name__=='__main__':
 name=sys.argv[1]
 run(name,[('',{},'')]);plans(name)
