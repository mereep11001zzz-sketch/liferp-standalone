"""Build standalone LOD caches. Only triangles, poses, contact state and joint coordinates leave the authoring boundary."""
from field import *
import hashlib,csv,trimesh as tr,fast_simplification as ft
from scipy.spatial import cKDTree
def stamp(a):return hashlib.sha256(a).hexdigest()
def islands(n,t):
 from scipy.sparse import coo_matrix
 from scipy.sparse.csgraph import connected_components
 i,j=t.ravel().astype(int),np.roll(t,1,1).ravel().astype(int)
 _,ii=connected_components(coo_matrix((np.ones(len(i)),(i,j)),shape=(n,n)),directed=False)
 return np.bincount(ii)[ii]>n*.5
def projection(points,v,t):
 # Closest original triangles, local barycentric binding with static offsets.
 centers=v[t].mean(1);tree=cKDTree(centers)
 indices=[];weights=[]
 for ix in range(0,len(points),1800):
  x=points[ix:ix+1800];p=x.repeat(20,axis=0)
  ix0=tree.query(x,20)[1].ravel()
  tri=v[t[ix0]].astype(float)
  q=tr.triangles.closest_point(tri,p)
  d2=((p-q)**2).sum(1)
  near=d2.reshape(-1,20).argmin(1)+np.arange(len(x))*20
  coef=tr.triangles.points_to_barycentric(tri[near],q[near])
  coef[~np.isfinite(coef)]=0
  coef=np.maximum(0,coef);coef[coef.sum(1)<.1]=[1,0,0];coef/=coef.sum(1)[:,None]
  indices.append(t[ix0[near]]);weights.append(coef)
 return np.vstack(indices),np.vstack(weights).astype('f')
def joints(d,frames,moves):
 # Common state persisted separately from the render meshes.
 table=read(d/'body.json')['j']
 ids=[k+q for k in ('ac','elbow','wrist','hip','knee','ankle') for q in ('.L','.R')]+['root','head']
 j=np.array([table[i] for i in ids])
 trace=read(d/'trace.json')
 tracks=[]
 for n,f in enumerate(frames):
  b=trace[str(f)];p=j.copy()
  if f in (10,90,116):
   for i in [0,1]:p[i:6:2]=b[str(1-2*i)]
  elif f in [420,444,468,492,544,554,596]:
   for i in [0,1]:p[6+i:12:2]=b[str(1-2*i)]
   p[12]=(p[6]+p[7])/2
   for i in [0,1,2,3,4,5,13]:
    ix=np.linalg.norm(moves[0]-j[i],axis=1)<(92 if i==13 else 72)
    p[i]+=(moves[n][ix]-moves[0][ix]).mean(0)
  elif f==768:p[:6:2]=[b['ac'],b['elbow'],b['wrist']]
  tracks.append(p)
 return np.array(tracks,'f'),np.array(ids)
def export(k):
 d=w/k;dest=out/'runtime'/k;dest.mkdir(exist_ok=True,parents=True);stats={}
 full=k.endswith('base');start=time.perf_counter()
 if full:
  orig=np.load(d/'normal.npz');V,T,frames=[orig[t] for t in ('v','t','frames')]
 else:
  frames=np.array([1,90,116,158,188,208,276,308,420,444,468,492,544,554,596])
  V=np.stack([np.load(d/'motion'/f'{f}.npy') for f in frames]);T=np.load(d/'228000.npz')['t']
 J,names=joints(d,frames,V)
 data={int(row['frame']):row for row in csv.DictReader((out/'data'/(k+'-motion.csv')).open())}
 states=['contact','drift','x','y','z','minPad','maxPad','target']
 state=np.array([[float(data[f].get(col) or -9999) for col in states] for f in frames],'f')
 np.savez_compressed(dest/'state.npz',frames=frames,joints=J,landmarks=names,fields=states,status=state)
 stats['stateBytes']=(dest/'state.npz').stat().st_size
 for tier,num in [('near',39800),('far',9800)]:
  tm=time.perf_counter()
  x,t=ft.simplify(V[0],T,target_count=num);x=x.astype('f');t=t.astype('u2')
  x[:,2]=np.maximum(0,x[:,2])
  skull=islands(len(V[0]),T);exterior=islands(len(x),t)
  ids=np.empty((len(x),3),int);bary=np.empty((len(x),3),'f')
  for m,n in [(skull,exterior),(~skull,~exterior)]:
   ids[n],bary[n]=projection(x[n],V[0],T[m[T[:,0]]])
  # The globes and the lids are separate. Never blend ocular rotation with the facial surface.

  def pack(Z,name):
   D=[]
   for i,q in enumerate(Z):
    disp=((q-V[0])[ids]*bary[:,:,None]).sum(1)
    disp[:,2]=np.maximum(-x[:,2],disp[:,2])
    if frames[i] in [544,554]:
     p=x+disp;inside=(p[:,1]>68)&(p[:,1]<510)&(abs(p[:,0])<270)&(x[:,2]>620)
     disp[inside,2]=np.maximum(disp[inside,2],405-x[inside,2])
    assert abs(disp).max()<1600
    D.append(np.rint(disp*20).astype('<i2'))
   payload=dict(vertices=x,triangles=t,delta=np.stack(D))
   np.savez_compressed(name,**payload)
   return stamp(name.read_bytes()),payload
  path=dest/(tier+'.npz');digest,arr=pack(V,path)
  elapsed=time.perf_counter()-tm
  if full:
   high=np.load(d/'dense.npz');assert np.array_equal(high['t'],T)
   dense,_=pack(high['v'],d/(tier+'-detailed.npz'))
   assert dense==digest
  m=tr.Trimesh(x[:,[0,2,1]]*np.array([1,1,-1])*.001,t,process=False)
  m.export(dest/(tier+'.glb'),include_normals=True)
  stats[tier]=dict(vertices=len(x),triangles=len(t),poseSamples=len(frames),bytes=path.stat().st_size,staticBytes=(dest/(tier+'.glb')).stat().st_size,ms=elapsed*1000,sha256=digest,detailMatch=True if full else None)
  print(k,tier,len(x),len(t),path.stat().st_size,round(elapsed,2),flush=True)
 stats['combined_s']=time.perf_counter()-start;write(out/'data'/(k+'-lod.json'),stats)
if __name__=='__main__':
 for key in sys.argv[1:]:export(key)
