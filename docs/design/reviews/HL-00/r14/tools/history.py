from takes import *
for key in ('Mbase','Fbase'):
 r=getbody(key);rows=[]
 for f,a in track(r):
  if a['kind']!='sit':continue
  p,e,m,b,_=pose(r,a)
  err=float(np.linalg.norm(p-np.load(w/key/'motion'/(str(f)+'.npy')),axis=1).max())
  rows.append(dict(f=f,phase=a['phase'],repeat=err,**m))
 store(out/'data'/(key+'-replay.csv'),rows)
 print(key,max(row['repeat'] for row in rows),flush=True)
