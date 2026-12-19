from shoot import *
from decimate import envelope,aperture
import trimesh,shutil
from scipy.spatial import cKDTree
frames=[0,4,8,19,24,28,44,48,64,76,90,103,116,130,139]
def export(k):
 d=work/k;src=np.load(d/'rest.npz');root=out/'exports'
 r=load(d);v,t=src['v'],src['t'];tree=cKDTree(v);stats=[]
 for tag,n in [('near',51000),('far',15800)]:
  start=time.perf_counter();lo,tri,indices,protect=envelope(v,t,n,r)
  dest=root/(k[0]+'-'+tag)
  p,j=tree.query(lo,k=4);p=1/np.maximum(p,.001)**2;wt=(p/p.sum(axis=1,keepdims=True)).astype('f')
  npz=dict(f=np.array(frames),t=tri,v=lo,pivot=np.stack(list(r.j.values())),names=np.array(list(r.j)))
  scene=trimesh.Scene()
  scene.add_geometry(trimesh.Trimesh(lo[:,[0,2,1]]*[.001,.001,-.001],tri,process=False),node_name='Envelope')
  g=np.load(d/'pose/000.npz');select,at=aperture(r,tag);aux=g['v1'][select]
  scene.add_geometry(trimesh.Trimesh(aux[:,[0,2,1]]*[.001,.001,-.001],at,process=False),node_name='EyesOral')
  scene.export(dest.with_suffix('.glb'))
  x=trimesh.load_scene(dest.with_suffix('.glb'));assert len(x.geometry)==2
  report=[];npz['oralT']=at;npz['indices']=indices;npz['protected']=protect
  for f in frames:
   q=np.load(d/'pose'/('%03d.npz'%f));a=q['v']
   b=lo+np.einsum('ijk,ij->ik',(a-v)[j],wt);b[protect]=a[indices[protect]];npz['v'+str(f)]=b;npz['o'+str(f)]=q['v1'][select].astype('f')
   ctr=b[tri].mean(1)
   probe=a[::11].astype(float)
   inds=cKDTree(ctr).query(probe,k=9)[1]
   pp=np.repeat(probe,9,axis=0)
   pt=trimesh.triangles.closest_point(b[tri[inds.ravel()]].astype(float),pp)
   error=norm(pt-pp).reshape(-1,9).min(1)
   x,y,z=b.T
   report.append(dict(frame=f,p95=np.percentile(error,95),max=error.max(),floor=z.min(),seat=min(z[(abs(x)<232)&(y>120)&(z>220)])-405 if f==48 else None))
   if f in [0,8,48,103]:np.savez(d/(tag+str(f)+'.npz'),v=b,t=tri,v1=q['v1'][select],t1=at)
  np.savez_compressed(dest.with_suffix('.npz'),**npz)
  stats.append(dict(key=tag,vertices=len(lo),tris=len(tri),total=len(tri)+len(at),auxiliary=len(at),points=len(r.j),glbBytes=dest.with_suffix('.glb').stat().st_size,cacheBytes=dest.with_suffix('.npz').stat().st_size,secondsWithChecks=time.perf_counter()-start,report=report))
 for f in [0,8,48,103]:
  add(k[0]+'-lod'+str(f),[(k,name,27 if f!=48 else 69) for name in ['pose/%03d'%f,'near'+str(f),'far'+str(f)]],274 if f==103 else 1810 if f==8 else 938,315 if f==103 else 2070,r.eye-12 if f==103 else 930,511)
 write(out/'data'/(k+'-lod.json'),stats)
for k in ['Mz','Fz']:export(k)
save('lod')
