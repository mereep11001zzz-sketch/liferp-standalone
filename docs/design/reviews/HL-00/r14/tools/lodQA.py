"""Compare the actual decoded runtime buffers against authoring triangles."""
import os,bpy,sys,csv,json,numpy as np
from pathlib import Path
from mathutils.bvhtree import BVHTree
w=Path(os.environ['HLW']);out=Path(os.environ['HL13']);catalog=out/'runtime'
def tree(v,t):return BVHTree.FromPolygons(v.tolist(),t,all_triangles=True)
rows=[]
for k in sys.argv[sys.argv.index('--')+1:]:
 d=catalog/k;s=np.load(d/'state.npz');frames=s['frames'];folder=w/k
 T=np.load(folder/'228000.npz')['t'].tolist();rates={}
 for tier in ('near','far'):
  p=np.load(d/(tier+'.npz'));assert set(p.files)=={'vertices','triangles','delta'}
  rates[tier]=p['vertices']+p['delta'].astype('f')*.05,p['triangles'].tolist()
 for j,f in enumerate(frames):
  ref=np.load(folder/'motion'/f'{f}.npy');prop=folder/'props'/f'{f}.npz'
  extra=dict(np.load(prop)) if prop.exists() else {}
  chosen=ref[::11]
  for tier,(seq,t) in rates.items():
   q=seq[j];b=tree(q,t)
   overlap=sum(i<l and set(t[i]).isdisjoint(t[l]) for i,l in b.overlap(b))
   if overlap:print(k,f,tier,'self',next(q[t[i][0]].round().tolist() for i,l in b.overlap(b) if i<l and set(t[i]).isdisjoint(t[l])),flush=True)
   samples=np.array([b.find_nearest(tuple(item))[3] for item in chosen])
   external=0
   for n in [1,2,3,4]:
    if 'v'+str(n) in extra:
     u=extra['v'+str(n)].copy()
     if f in (544,554):u[:,2]-=.2
     external+=len(b.overlap(tree(u,extra['t'+str(n)].tolist())))
   gap=''
   if f==768:
    aim=np.array([365,-545,1800] if k[0]=='M' else [324,-505,1704])
    gap=aim[2]-q[np.linalg.norm(q[:,:2]-aim[:2],axis=1)<30,2].max(initial=0)
   rows.append(dict(person=k,frame=f,tier=tier,p95=np.percentile(samples,95),maximum=samples.max(),selfHits=overlap,objectHits=external,floor=q[:,2].min(),top=q[:,2].max(),heightError=q[:,2].max()-ref[:,2].max(),target=gap))
   np.savez(w/k/(tier+str(f)+'.npz'),v=q,t=np.array(t,dtype='i'),**extra)
 print('checked',k,flush=True)
with (out/'data'/'lod.csv').open('w',newline='') as h:
 wr=csv.DictWriter(h,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
