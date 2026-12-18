"""LOD-only validation bake. No edits to the master or per-person correction tables."""
import os,sys,bpy,numpy as np,json,hashlib
from pathlib import Path
from mathutils.bvhtree import BVHTree
w=Path(os.environ['HLW']);out=Path(os.environ['HL13'])
def pairs(q,t):
 b=BVHTree.FromPolygons(q.tolist(),t.tolist(),all_triangles=True)
 return [(i,j) for i,j in b.overlap(b) if i<j and set(t[i]).isdisjoint(t[j])]
def resolve(q,t,v):
 # A thin triangle may pass through a lip opening. Search quantised minimum translations along separating axes.
 conflicts=pairs(q,t)
 for i,j in conflicts:
  a,b=q[t[i]],q[t[j]]
  A=a-np.roll(a,1,axis=0);B=b-np.roll(b,1,axis=0)
  axes=np.vstack([np.eye(3),np.cross(A[0],A[1]),np.cross(B[0],B[1]),np.cross(A[:,None,:],B[None,:,:]).reshape(-1,3)])
  axes/=np.maximum(1.e-7,np.linalg.norm(axes,axis=1))[:,None]
  axes=np.vstack([axes,-axes])
  dist=(a@axes.T).max(0)-(b@axes.T).min(0)+.085
  for ix in np.argsort(dist):
   if dist[ix]>.72:break
   m=q.copy()
   step=np.rint(axes[ix]*dist[ix]*10)*.05
   m[t[i]]-=step;m[t[j]]+=step
   if len(pairs(m,t))<len(conflicts):return m
 return q
def project(q,t,c,r,v,wrist,scale,side):
 # Distance from a free hand surface to the analytical grip, sampled on the triangle, not just at vertices.
 ball=r==7
 local=q-c
 ids=np.unique(t[(np.linalg.norm(local[t],axis=2)<(29 if ball else 64)).any(1)])
 if not len(ids):return
 inside=np.zeros(len(q),bool);inside[ids]=True
 tri=t[inside[t].all(1)]
 local=(v-wrist)/(scale*np.array([side,1,1]))
 finger=(local[:,2]<(-122 if ball else -112))&(local[:,1]>-46)
 sideA=finger[tri].sum(1)>=2
 u,h=np.triu_indices(25);h=h-u;W=np.stack([u,h,24-u-h],1)/24.
 for _ in range(6):
  A=q[tri]-c
  test=W@A;Z=test.copy()
  if not ball:Z[:,:,1]=0.
  d=np.linalg.norm(Z,axis=2)-r
  if not ball:
   cap=abs(test[:,:,1])-42*scale
   Z[cap>d]=np.stack([np.zeros_like(cap),np.sign(test[:,:,1]),np.zeros_like(cap)],2)[cap>d]
   d=np.maximum(d,cap)
  gap=d.min(1);near=gap<.155
  for area in [sideA,~sideA]:
   if area.any():
    index=np.argmin(np.where(area,gap,np.inf))
    if .27<gap[index]<3.5:near[index]=True
  if not near.any():return
  ii=tri[near];x=Z[near,d[near].argmin(1)]
  motion=x/np.maximum(.1,np.linalg.norm(x,axis=1))[:,None]*(.217-d[near].min(1))[:,None]
  move=np.zeros_like(q);np.add.at(move,ii,motion[:,None,:])
  q+=move/np.maximum(1,np.bincount(ii.ravel(),minlength=len(q)))[:,None]
def fix(q,t,ref,stage,trace,v):
 if 'seat' in stage:
  inside=(q[:,1]>=80)&(q[:,1]<=510)&(abs(q[:,0])<270)
  covered=np.zeros(len(q),bool);covered[t[inside[t].any(1)]]=True
  ix=covered&(v[:,2]>580)&(q[:,2]<405.08)
  q[ix,2]=405.08
 if 'aim' in stage:
  g=np.array(trace['goal'])
  d=np.linalg.norm(q[:,:2]-g[:2],axis=1)
  ix=(d<25)&(q[:,2]>g[2]-20)
  err=g[2]-.16-q[ix,2].max()
  q[ix,2]+=err
 if 'prop' in stage:
  for hand in trace:
   s=hand['side'];project(q,t,np.array(hand['point']),stage['prop'],v,stage['joint']['wrist.L' if s>0 else 'wrist.R'],stage['scale'],s)
def bake(v,t,P,frames,trace):
 p=P.copy()
 for i,f in enumerate(frames):
  q=v+p[i].astype('f')*.05
  stage={'joint':joint,'scale':.924 if k[0]=='F' else 1.}
  if f in (276,308,340):stage['prop']={276:7,308:17,340:19}[f]
  if f in (544,554):stage['seat']=1
  if f==768:stage['aim']=1
  best=None
  from collections import deque
  if f in (158,174,188,208):
   # Constrain independently simplified ocular shells to their rest transform.
   if 'eye' not in locals():
    neighbors=[[] for _ in v]
    for tri in t:
     for a,b in zip(tri,[tri[1],tri[2],tri[0]]):neighbors[a].append(b);neighbors[b].append(a)
    seen={int(v[:,2].argmin())};queue=list(seen)
    for n in queue:
     for b in neighbors[n]:
      if b not in seen:seen.add(b);queue.append(b)
    eye=~np.isin(np.arange(len(v)),list(seen))
   q[eye]=v[eye]
  for j in range(9):
   fix(q,t,None,stage,trace[str(f)],v)
   if f in (158,174,188,208):q[eye]=v[eye]
   p[i]=np.rint((q-v)*20).astype('i2');q=v+p[i].astype('f')*.05
   if j==0 and f in (1,10,798,596):break
   fail=pairs(q,t)
   if not fail:break
   if best is None or len(fail)<best[0]:best=len(fail),p[i].copy()
   # Redistribute only the ring around a fold introduced by simplification.
   bad=np.unique(t[np.ravel(fail)]);rows=t[np.isin(t,bad).any(1)]
   for n in bad:
    ix=np.unique(rows[(rows==n).any(1)])
    q[n]+=.42*(q[ix].mean(0)-q[n])
  if j==8 and fail:
   p[i]=best[1];candidate=resolve(v+p[i].astype('f')*.05,t,v)
   if f in (158,174,188,208):candidate[eye]=v[eye]
   p[i]=np.rint((candidate-v)*20).astype('i2');print(f,'residual',len(pairs(candidate,t)))
   # When a coarse eyelid crosses its support, keep the largest safe fraction
   # of the blink, interpolating from the same pose with the eyes open.
   if f in (174,208) and pairs(v+p[i].astype("f")*.05,t):
    q=v+P[i].astype("f")*.05;q[eye]=v[eye]
    start=v.copy() if f==174 else v+p[list(frames).index(158)].astype('f')*.05
    ok=0.;bad=1.;m=start
    for _ in range(8):
     trial=(ok+bad)/2
     tmp=v+np.rint((start-v+(q-start)*trial)*20)*.05
     if pairs(tmp,t):bad=trial
     else:ok=trial;m=tmp
    print(k,tier,'blink',f,ok,flush=True)
    p[i]=np.rint((m-v)*20).astype("i2")
 return p
for k in sys.argv[sys.argv.index('--')+1:]:
 joint=json.loads((w/k/'body.json').read_text())['j']
 d=out/'runtime'/k;frames=np.load(d/'state.npz')['frames']
 file=out/'data'/(k+'-lod.json');stats=json.loads(file.read_text());trace=json.loads((w/k/'trace.json').read_text())
 for tier in ['near','far']:
  import time
  start=time.perf_counter();f=d/(tier+'.npz')
  z=dict(np.load(f));t=z['triangles'].astype(int);initial=z['delta']
  alt=w/k/(tier+'-detailed.npz')
  if k.endswith('base'):assert f.read_bytes()==alt.read_bytes()
  z['delta']=bake(z['vertices'],t,initial,frames,trace)
  h=stats[tier];h['changedSamples']=int(np.sum((z['delta']!=initial).any(axis=-1)))
  np.savez_compressed(f,**z)
  h['guard_ms']=(time.perf_counter()-start)*1000
  h['bytes']=f.stat().st_size;h['sha256']=hashlib.sha256(f.read_bytes()).hexdigest()
  if k.endswith('base'):
   other=dict(np.load(alt));other['delta']=bake(other['vertices'],t,other['delta'],frames,trace)
   np.savez_compressed(alt,**other);assert f.read_bytes()==alt.read_bytes()
  print(k,tier,h['changedSamples'],flush=True)
 file.write_text(json.dumps(stats,indent=1))
