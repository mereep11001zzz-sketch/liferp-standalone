"""Compare isolated edits at fixed grid coordinates. Call before looking up blind-key.json."""
from facecohort import *
import secrets,csv
jobs=[];key=dest/'blind-key.json'
groups=['base socket jaw nose','base muscle dist fat','base mouth depth ear']
order=read(key) if key.is_file() else {}
for s in 'MF':
 H=cfg(Model(s))['H']
 for j,g in enumerate(groups):
  label=s+str(j+1)
  if label not in order:order[label]=[s+x for x in secrets.SystemRandom().sample(g.split(),4)]
  for yaw in [0,43,90]:
   jobs.append([str(dest/f'{label}-{yaw}'),[[x,0,yaw,0,0,H+3,0] for x in order[label]],229,274,388])
write(key,order);write(w/'face-blind.json',jobs)
rows=[]
for s in 'MF':
 H=cfg(Model(s))['H'];p=w/(s+'base')
 baseline=read(p/'parts.json');v=np.load(p/'full.npz')['v'];x,y,z=v.T;z=z-H
 places={
 'jaw':(z<-76)&(abs(x)<35)&(y<-55),
 'eye':(abs(abs(x)-31)<17)&(abs(z)<12)&(y<-53),
 'ear':(abs(x)>60)&(y>-18)&(y<35)&(z>-42)&(z<27),
 'nose':(abs(x)<16)&(z>-45)&(z<-12)&(y<-81),
 'lip':(abs(x)<26)&(z>-72)&(z<-54)&(y<-82),
 'cheek':(abs(x)>25)&(abs(x)<59)&(z<-18)&(z>-68)&(y<-43),
 'crown':z>51}
 for n,config in cases.items():
  k=s+n;part=read(w/k/'parts.json')
  D=cKDTree(np.load(w/k/'full.npz')['v']).query(v)[0]
  changed=[x for x,j in part['part'].items() if j!=baseline['part'][x]]
  delta={x:round(float(np.linalg.norm(np.subtract(j,baseline['anchors'][x]))),3) for x,j in part['anchors'].items() if j!=baseline['anchors'][x]}
  rows.append(dict(person=k,config=str(config),pivots=str(delta),changes=len(changed),max=D.max(),**{x:D[mask].max() for x,mask in places.items()},solids='|'.join(changed)))
with (dest/'edits.csv').open('w',newline='') as f:
 wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
