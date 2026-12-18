from field import *
import secrets
groups=['short base tall','longleg base torso','frame base hip','base fat muscle','base legmuscle deposit','A base B','P base Q','nose base P','muscle base legmuscle','fat base deposit']
groups+=['span deep base','forelimb base pelvis','orbit base jaw','mass nose base','slope base bias']
p=out/'data'/'order.json';order=read(p) if p.exists() else {};jobs=[]
for j,group in enumerate(groups):
 for s in 'MF':
  key=s+('%02d'%(j+1))
  if key not in order:
   ids=[s+i for i in group.split()];secrets.SystemRandom().shuffle(ids);order[key]=ids
  ids=order[key]
  for a in ([0,42,90,155] if j in (6,7,12,13) else [0,90,180]):
   W,H,Z=(243,276,1586-90*(s=='F')) if j in (6,7,12,13) else ((679,1170,993-54*(s=='F')) if j in (8,9) else (890,1990,880))
   jobs.append([str(out/'views'/('set-'+key+'-'+str(a))),[[k,228000,a,0,0,Z,0] for k in ids],W,H,486])
write(p,order)
write(w/'sets.json',jobs)
