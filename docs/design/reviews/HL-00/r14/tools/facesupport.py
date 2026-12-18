"""Edit tissue rings only. Two additional hypotheses for the ambiguous muscle–fat group."""
from facetest import *
from concurrent.futures import ProcessPoolExecutor
import csv,secrets
def tissue(r,variant):
 # A. Widen masseter along its fibre course, not just along the origin.
 # B. Move a fixed volume of perioral adipose tissue toward the lateral cheek.
 import trimesh as tr
 def volume(v):
  n,m,_=v.shape
  a=np.arange(n*m).reshape(n,m);i,j=a[:-1],a[1:];k,l=np.roll(i,-1,1),np.roll(j,-1,1)
  u=[np.stack(t,-1).reshape(-1,3) for t in [(i,k,l),(i,l,j)]]
  for end in [a[0,::-1],a[-1]]:u.append(np.stack([np.full(m-2,end[0]),end[1:-1],end[2:]],1))
  return abs(tr.Trimesh(v.reshape(-1,3),np.vstack(u),process=False).volume)
 def change(name,scale,local=False):
  a=r.items[name];v=a['v'];mid=v.mean(1)[:,None,:]
  t=np.linspace(0,1,len(v))[:,None,None]
  value=1+(scale-1)*np.sin(np.pi*t)**.86 if local else scale
  p=mid+(v-mid)*value
  a['v']=p.round(4)
 stats={}
 for kind in ('muscle','fat'):
  stats[kind]=sum(volume(q['v']) for q in r.items.values() if q['layer']==kind)
 for tag in ['.L','.R']:
  if variant=='power':
   change('Masseter'+tag,1.26,True)
   change('Temporalis'+tag,1.17,True)
  if variant=='upper':
   a='Premasseter compartment'+tag;b='Malar compartment'+tag
   donor=volume(r.items[a]['v']);receiver=volume(r.items[b]['v'])
   change(a,np.sqrt(.69));change(b,np.sqrt(1+.31*donor/receiver))
 for kind in ('muscle','fat'):
  stats[kind+'Change']=sum(volume(q['v']) for q in r.items.values() if q['layer']==kind)-stats[kind]
 return stats
def person(k):
 r=Model(k[0]);face(r);H=cfg(r)['H'];folder=w/k;folder.mkdir(exist_ok=True)
 if k[1:] in ('power','upper'):stat=tissue(r,k[1:])
 else:stat=tissue(r,'base')
 grid=Field([np.arange(-104,104,1.26),np.arange(-141,142,1.25),H+np.r_[np.arange(-145,-70,1.52),np.arange(-70,-53,.46),np.arange(-53,-13,1.26),np.arange(-13,13,.63),np.arange(13,147,2.)]])
 for a in r.items.values():grid.sample(a)
 facial_seams(grid,r)
 v,t=grid.extract()
 r.v,r.t=ft.simplify(v,t,target_count=62000);r.v=r.v.astype('f')
 for i,val in [(0,0),(1,1)]:np.savez(folder/f'{i}.npz',v=expression(r,smile=val),t=r.t)
 base=np.load(w/(k[0]+'base')/'full.npz')['v'];D=cKDTree(v).query(base)[0]
 x,y,z=base.T;z=z-H
 stat.update(person=k,max=D.max(),cheek=D[(z<-13)&(z>-55)&(y<-55)].max(),angle=D[(z<-55)&(z>-88)&(y>-55)&(abs(x)>30)].max(),crown=D[z>70].max())
 return stat
if __name__=='__main__':
 keys=[s+n for n in ('power','upper') for s in 'MF']
 with ProcessPoolExecutor(max_workers=2) as pool:rows=list(pool.map(person,keys))
 with (dest/'tissue.csv').open('w',newline='') as f:
  wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
 jobs=[];path=dest/'tissue-key.json';keys=read(path) if path.exists() else {}
 for s in 'MF':
  if s not in keys:keys[s]=[s+n for n in secrets.SystemRandom().sample(['power','upper','base'],3)]
  for yaw,i in [(0,0),(40,0),(0,1)]:
   jobs.append([str(dest/f'{s}-tissue-{yaw}-{i}'),[[x,i,yaw,0,0,cfg(Model(s))['H'],0] for x in keys[s]],230,280,403])
 write(path,keys);write(w/'tissue.json',jobs)
