from limbs import *
from scipy.optimize import minimize
import csv,trimesh
from scipy.spatial import cKDTree
def test(k,side):
 r=load(k[:2]);d=work/k;t='.L' if side==1 else '.R'
 P=palm(side);W=r.j['wrist'+t];g=np.load(d/'skin.npz');v=g['v'];f=g['t']
 names=list(json.loads((d/'bones.json').read_text())['bones'])
 b=np.load(d/'bind.npz');groups=np.array([names[h]for h in b['indices'][:,-1]])
 def path(frame):return d/('poses/%03d.npz'%frame)
 def where(frame):return (np.load(path(frame))['v']-W)@P.T
 N=[60,64,66,68,75,79]if len(k)>2 else list(range(60,80))
 inside=np.isin(groups,[n for n in names if n.endswith(t) and n.startswith(('Digit','Palm'))])
 H=where(68);ng=[np.isin(groups,['Digit%d.%d'%(i,b)+t for b in range(3)])for i in [0,1,4]]
 if len(k)==2:
  held=[cKDTree(H[ix]) for ix in ng];allposes=cKDTree(np.vstack([where(i)[inside] for i in range(60,69)]))
  def cost(q):
   g=np.array([h.query(q)[0]for h in held]);rad=allposes.query(q)[0]
   return np.sum((g-rad)**2)+.02*(rad-17)**2
  result=min([minimize(cost,q,method='Powell',bounds=[(29,53),(-33,-10),(52,89)])for q in [[43,-21,77],[41,-28,81],[45,-15,76]]],key=lambda u:u.fun)
  center=result.x
 else:center=np.array(json.loads((r.root/('prop'+t+'.json')).read_text())['center'])
 centerWorld=W+center@P
 mask=(np.linalg.norm(v-W,axis=1)<199)&(v[:,2]<W[2]+35)
 faces=f[mask[f].all(1)];groupsFace=[faces[ix[faces].any(1)]for ix in [mask,*ng]]
 def gap(tr):
  a=trimesh.triangles.closest_point(tr,np.broadcast_to(centerWorld,(len(tr),3)))
  return length(a-centerWorld).min()
 data=[]
 for i in N:
  sample=np.load(path(i))['v'];data.append([gap(sample[t0])for t0 in groupsFace])
 if len(k)==2:
  radius=np.floor(min(q[0] for q in data)*10)*.1-.03
  save(d/('prop'+t+'.json'),dict(center=center,radius=radius))
 else:radius=json.loads((r.root/('prop'+t+'.json')).read_text())['radius']
 prop=trimesh.creation.icosphere(subdivisions=3,radius=radius);prop.apply_translation(centerWorld)
 if len(k)==2 and side==1:
  for i in N:
   np.savez(d/('grip%d.npz'%i),**dict(np.load(path(i))),v6=prop.vertices.astype('f'),t6=prop.faces.astype('i'))
 print(k,t,center.round(2),radius,(np.array(data[N.index(68)])-radius).round(3),flush=True)
 return [[k,t,i,*centerWorld,radius,*(np.array(q)-radius)]for i,q in zip(N,data)]
if __name__=='__main__':
 rows=[]
 for k in sys.argv[1:]:
  for side in [1,-1]:rows+=test(k,side)
 with (base/'data/grip.csv').open('w',newline='')as f:
  c=csv.writer(f);c.writerow('case side frame x y z radius any index middle thumb'.split());c.writerows(rows)
