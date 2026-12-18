"""Same-direction bent knee internal and skin projections. No edits to the skin."""
from kneetest import *
from motion import align
def form(r):
 jobs=[];results={}
 for f,act,t,lean in [(1,'squat',0,None),(486,'squat',.352,None),(492,'squat',1,None),(526,'sit',.6373012244,29.13551),(544,'sit',1.,7.)]:
  sid=r.sex+'reference';model=np.load(w/sid/'1.npz')
  r.v=model['v'];r.t=model['t'];r.hands=np.zeros(len(r.v),bool);r.control=np.zeros(len(r.v))
  r.j={k:np.array(q) for k,q in r.j.items()}
  posed,bones=kinetics.support(r,act,t,lean)
  h,b,c=bones['1'];H,B,C=[r.j[k+'.L'] for k in ('hip','knee','ankle')]
  a=align(B-H,b-h);u=align(C-B,c-b)
  mark=r.j['patella.L'][None,:]
  track=knee.bend(mark,B,b,a,u)
  v0=mark[0]-B;v1=Rotation.from_rotvec(-a).apply(track[0]-b)
  results[f]=dict(flex=float(np.degrees(np.arccos(unit(b-h)@unit(c-b)))),knee=b,patella=track[0],travel_femoral=v1-v0,glide_design=float(knee.glide(max(0,u[0]-a[0]))))
  if f not in (1,492,544):continue
  solids={}
  pick={'Femur.L','Femoral condyle -1.L','Femoral condyle 1.L','Patella.L','Quadriceps tendon.L','Patellar ligament.L','Tibia.L','Fibula.L','Tibial plateau.L','Popliteal fascia.L'}
  for n,q in r.items.items():
   if n not in pick:continue
   idx=3 if n=='Patella.L' else 6 if q['layer']=='tendon' else 7 if q['layer']=='soft' else 5
   x=q['v'];points=x.reshape(-1,3)
   if n=='Patella.L':v=track+Rotation.from_rotvec(.37*a+.63*u).apply(points-mark)
   elif q['layer']=='bone':
    rigid=a if n.startswith('Fem') else u
    v=Rotation.from_rotvec(rigid).apply(points-B)+b
   else:v=knee.bend(points,B,b,a,u)
   t0=rings(*x.shape[:2])
   tris=np.array([[tr[0],tr[j],tr[j+1]] for tr in t0 for j in range(1,len(tr)-1)])
   k='v'+str(idx);j='t'+str(idx)
   if k in solids:
    solids[j]=np.vstack([solids[j],tris+len(solids[k])]);solids[k]=np.vstack([solids[k],v])
   else:solids[k]=v;solids[j]=tris
  idx=r.v[:,0]>0
  np.savez(w/sid/('int'+str(f)+'.npz'),**solids)
  np.savez(w/sid/('skin'+str(f)+'.npz'),v=posed,t=r.t[idx[r.t].all(1)])
  jobs.extend([[sid,k+str(f),83,95,b[1]+48,b[2]+10,0] for k in ['int','skin']])
 return [str(out/'knee'/('glide-'+r.sex)),jobs,343,454,340],results
jobs=[];data={}
for s in 'MF':
 j,data[s]=form(shinbody(s,{}));jobs.append(j)
write(out/'knee'/'glide.json',data);write(w/'knee-internal.json',jobs)
