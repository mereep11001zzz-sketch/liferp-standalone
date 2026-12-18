"""Measure globe, projected aperture and expression continuity on the generated body.
Run from tools with HLW pointing to the root of the body folders, not the face trials.
Aperture is the maximum vertical unoccluded band through the centre of the globe
in a frontal orthographic section. It is not a collision test.
"""
from facemotion import *
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
import csv

def islands(n,tri):
 i=tri.ravel();j=np.roll(tri,1,axis=1).ravel()
 return connected_components(coo_matrix((np.ones(len(i),'i1'),(i,j)),shape=(n,n)),directed=False)[1]
def span(v,t,center):
 # Intersect the skin polygons with a vertical plane at fixed X. Merge projected Z intervals.
 x,y,z=center
 a=v[t].astype(float)-center
 b=np.roll(a,-1,axis=1)
 forward=((a[:,:,0]<=0)&(b[:,:,0]>0))|((a[:,:,0]>0)&(b[:,:,0]<=0))
 u,h=a[forward],b[forward]
 p=u+u[:,0:1]/(u[:,0:1]-h[:,0:1])*(h-u)
 lines=p.reshape(-1,2,3)
 visible=lines[:,:,1].mean(1)<-4
 lo=np.maximum(lines[visible,:,2].min(1),-9.)
 hi=np.minimum(lines[visible,:,2].max(1),9.)
 valid=hi>lo
 a,b=lo[valid],hi[valid]
 if not len(a):return -9.,9.,18.
 order=a.argsort();a,b=a[order],b[order]
 edges=np.r_[-9.,np.maximum.accumulate(b)]
 end=np.r_[a,9.]
 j=np.argmax(end-edges)
 return float(edges[j]),float(end[j]),float(max(0.,end[j]-edges[j]))
def sample(key,root,save=True):
 d=root/key;spec=read(d/'body.json');r=Model(spec['sex'],**spec['par']);r.j=spec['j'];data=np.load(d/'228000.npz')
 r.v=data['v'];r.t=data['t'];ids=islands(len(r.v),r.t);skin=np.bincount(ids).argmax()
 rows=[];both=[];c=cfg(r)
 for s,tag in [(1,'.L'),(-1,'.R')]:
  pivot=np.asarray(r.j['eye'+tag]);x,y,z=(r.v-pivot).T;x=s*x
  nearest=np.argmin(np.abs(y+12)+abs(x)+abs(z));eid=ids[nearest];eye=np.flatnonzero(ids==eid)
  if skin==eid:eye=np.zeros(0,dtype=int)
  mask=(abs(x)<22)&(abs(z)<22)&(y<-2)&(ids==skin)
  t=r.t[mask[r.t].any(1)]
  t=t[(ids[t]==skin).all(1)];lo,hi,gap=span(r.v,t,pivot)
  eyelid=(abs(x)<6)&(abs(z-lo)<1.65)&(y<-13)&(ids==skin)
  cheek=(abs(x-5)<8)&(abs(z+23)<6)&(y<-1)&(ids==skin)
  lip=(abs(x+c['X']-c['half'])<3.2)&(abs(z-c['Z'])<3.65)&(y<-6)&(ids==skin)
  both.append((tag,pivot,eid,eye,t,eyelid,cheek,lip))
 if (d/'commands.json').exists():
  commands=[(int(f),a) for f,a in read(d/'commands.json').items() if a['kind']=='face']
 else:commands=[]
 if not commands:
  def pulse(i,a,b,c,d):return float(S(i,a,b)*(1-S(i,c,d)))
  for i in range(150,227,2):
   commands.append((i,dict(smile=pulse(i,150,158,163,170)+pulse(i,199,206,212,226),jaw=pulse(i,180,188,191,198)+.69*pulse(i,208,214,216,225),blink=pulse(i,168,172,175,179)+pulse(i,201,206,208,213)+.62*pulse(i,214,217,218,222))))
 last=None
 for f,a in commands:
  params={k:a[k] for k in ['smile','jaw','blink']}
  q=expression(r,**params);src=d/'motion'/f'{f}.npy'
  err=float(np.linalg.norm(q-np.load(src),axis=1).max()) if src.exists() else ''
  samples=[(float(f),q,err)]
  if last is not None and f-last[0]==2 and f in (158,166,172,176,190,208,214,226):
   samples=[(f-2+h*2,(1-h)*last[1]+h*q,'') for h in (.25,.5,.75)]+samples
  for i,p,e in samples:
   for tag,o,eid,eye,t,lid,cheek,lip in both:
    lo,hi,gap=span(p,t,o)
    def dz(x):return float(np.mean(p[x,2]-r.v[x,2])) if np.any(x) else ''
    rows.append(dict(person=key,frame=i,side=tag,island=int(eid),separate=bool(len(eye)>0 and both[0][2]!=both[1][2]),globeVertices=len(eye),maxGlobeMotion=float(np.linalg.norm(p[eye]-r.v[eye],axis=1).max()) if len(eye) else '',lidLower=lo,lidUpper=hi,visibleGap=gap,lidDelta=dz(lid),cheekDelta=dz(cheek),cornerDelta=dz(lip),recoveryError=float(np.linalg.norm(p-r.v,axis=1).max()) if i in (150,226) else '',recordedError=e))
  last=f,q
 return rows
def table(name,rows):
 with (out/'face'/name).open('w',newline='') as file:
  wr=csv.DictWriter(file,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
if __name__=='__main__':
 rows=[]
 for key in (sys.argv[1:] or ['Mbase','Fbase','MA','MB','FA','FB']):
  tab=sample(key,w)
  print(key,len(tab),'islands',all(x['separate'] for x in tab),'sample',[(x['frame'],round(x['visibleGap'],3),x['lidDelta']) for x in tab if x['frame'] in [150,158,174,208,226] and x['side']=='.L'],flush=True)
  rows.extend(tab)
 table('full-facial.csv',rows)
