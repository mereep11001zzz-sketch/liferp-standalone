import os,sys,bpy,numpy as np,csv,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from collide import test
w=Path(os.environ['HLW']);out=Path(os.environ['HL13'])
rows=[]
for k in ['M','F']:
 t=np.load(w/k/'outer.npz')['t']
 root=w/k/'motion'
 for i in sorted(int(p.stem) for p in root.glob('*.npy')):
  v=np.load(root/f'{i}.npy');cases=[(i,v)]
  if i in [83,89,97,115,116,117,145]:
   nextv=np.load(root/f'{i+1 if i in (83,89,97,115,116) else i+2}.npy')
   cases.extend([(i+(1 if i in (83,89,97,115,116) else 2)*a,v*(1-a)+nextv*a) for a in [.25,.5,.75]])
  for f,q in cases:
   n,p=test(q,t);rows.append([k,f,n,p])
   if n:print('ISSUE',k,f,n,p[:1],flush=True)
 for x in (['u','f','d','l','s'] if k=='F' else ['u','f','d']):
  m=np.load(w/(k+x)/'outer.npz');n,p=test(m['v'],m['t']);rows.append([k+x,1,n,p])
  if n:print('ISSUE',k+x,n,p[:1],flush=True)
with (out/'data'/'gate.csv').open('w',newline='') as file:
 writer=csv.writer(file);writer.writerow(['id','frame','pairs','location']);writer.writerows(rows)
print(len(rows),sum(q[2] for q in rows))
