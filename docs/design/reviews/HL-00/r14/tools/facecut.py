"""Measured sagittal cuts through the delivered heads. Use body scratch directory as HLW."""
from head import *
from facefull import islands
import trimesh as tr
def cut(p,t,x):
 m=tr.Trimesh(p,t,process=False)
 q=m.section(plane_origin=[x,0,0],plane_normal=[1,0,0])
 return [] if q is None else [u[:,1:].round(4) for u in q.discrete if len(u)>2]
def tri(v):
 n,m,_=v.shape;ix=np.arange(n*m).reshape(n,m);a,b=ix[:-1],ix[1:];c,d=np.roll(a,1,1),np.roll(b,1,1)
 parts=[np.stack(u,-1).reshape(-1,3) for u in [(a,b,c),(b,d,c)]]
 for end in [ix[0,::-1],ix[-1]]:parts.append(np.stack([np.full(m-2,end[0]),end[1:-1],end[2:]],1))
 return np.vstack(parts)
def sample(s):
 p=w/(s+'base');r=load(p);c=cfg(r);H=c['H'];d=np.load(p/'228000.npz')
 neutral=d['v'];t=d['t'];g=islands(len(neutral),t);main=np.bincount(g).argmax()
 out=[]
 for j,x in enumerate([1.83,c['X']+.019,c['X']+.019]):
  row=[]
  for name,a in r.items.items():
   if j==2:continue
   v=a['v']
   if not (v[:,:,0].min()<x<v[:,:,0].max() and v[:,:,2].max()>H-105 and v[:,:,1].min()<-42):continue
   if a['op']==1 or name.startswith('Globe'):continue
   layer=a['layer']
   for line in cut(v.reshape(-1,3),tri(v),x):row.append((layer,name,line-[0,H]))
  body=t[g[t[:,0]]==main];eye=t[g[t[:,0]]!=main]
  if j==2:
   q=np.load(p/'motion/174.npy')
   for line in cut(neutral,body,x):row.append(('rest','F150',line-[0,H]))
  else:q=neutral
  for cls,indices in [('skin',body),('eye',eye)]:
   for line in cut(q,indices,x):row.append((cls,'skin',line-[0,H]))
  out.append(row)
 return out
write(w/'face-cuts.json',[sample(s) for s in 'MF'])
