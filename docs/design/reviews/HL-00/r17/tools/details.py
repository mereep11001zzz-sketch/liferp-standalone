from shoot import *
from grip import classify
import trimesh,csv
from scipy.spatial import cKDTree
def distance(p,i,t):
 src=p[t];dst=np.broadcast_to(p[i][:,None,:],(i.sum(),len(t),3))
 if not len(src):return np.nan
 return norm(trimesh.triangles.closest_point(np.tile(src,(i.sum(),1,1)).astype(float),dst.reshape(-1,3).astype(float))-dst.reshape(-1,3)).min()
rows=[]
for k in ('Mz','Fz'):
 d=work/k;r=load(d);v=np.load(d/'rest.npz')['v'];W=r.j['wrist.L'];ids,*_=classify(v,r.j,1)
 m=(v[:,0]>W[0]-99)&(v[:,2]<W[2]+99)
 dis={}
 for f in range(60,100):
  obj=np.load(d/'pose'/('%03d.npz'%f));t=obj['t'];p=obj['v'];part=t[m[t].all(1)]
  np.savez(d/('p%d.npz'%f),v=p[m],t=m.cumsum()[part]-1)
  if f<84:continue
  for s in (1,-1):
   ids,*_,th,ind=classify(v,r.j,s)
   q=np.zeros(len(v),bool);q[ids]=th;h=np.zeros(len(v),bool);h[ids]=ind
   a1=distance(p,q,t[h[t].all(1)]);a2=distance(p,h,t[q[t].all(1)])
   rows.append([k,s,f,a1,a2,min(a1,a2)])
 for n,active in [('palm',-105),('pinch',-47)]:
  add(k[0]+'-'+n,[(k,'p'+str(i),active) for i in [60,64,76,87,90,99]],241,283,W[2]-74,370,-34,W[0]-16)
 for n,ang in [('knee',93),('popliteal',145)]:
  add(k[0]+'-'+n,[(k,'pose/%03d'%i,ang) for i in [0,24,28,44,48,59]],694,576,459,391,-106)
 for n,ang in [('heel',91),('foot',21)]:add(k[0]+'-'+n,[(k,'pose/%03d'%i,ang) for i in [0,24,28,48]],478,262,95,415,-56)
for i in range(60,100):
 slots=[]
 for k in ['Mz','Fz']:
  W=np.array(json.loads((work/k/'parts.json').read_text())['joints']['wrist.L'])
  for angle in [-104,-52]:slots.append([k,'p'+str(i),angle,W[0]-16,-34,W[2]-74,0])
 (work/'palms').mkdir(exist_ok=True)
 jobs.append([str(work/'palms'/('%03d'%(i-60))),slots,240,282,384])
save('detail')
with (out/'data/pads.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('case side frame thumbToIndex indexToThumb upperBound'.split());w.writerows(rows)
