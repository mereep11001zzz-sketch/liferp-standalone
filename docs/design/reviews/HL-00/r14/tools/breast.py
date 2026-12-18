"""Same chest frame and arm commands. Only the indicated tissue input changes."""
from kinetics import *
import csv
keys=['FchestS','Fbase','FchestL','Flocalfat']
jobs=[];tab=[]
from math import degrees
for key in keys:
 r=getbody(key,bind=True);d=w/key
 a=read(out/'controls'/'data'/'F'/'kinematics.json')
 for j in [1,90,116]:
  v=r.v.copy()
  if j>1:
   n=next(b for b in a if b['frame']==j)
   for s in (1,-1):v,_=arm(v,r,n['armL'],n['plane'],s)
  np.savez(d/f'upper{j}.npz',v=v,t=r.t)
  x,y,z=v.T;sec=(x>18)&(x<148)&(z>1010)&(z<1240)
  pt=v[sec][np.argmin(y[sec])]
  tab.append(dict(id=key,frame=j,bust=r.par['bust'],local=r.par['local'],fat=r.par['fat'],rib=r.par['rib'],span=r.par['span'],lateral=pt[0],front=pt[1],height=pt[2]))
for f in [1,90,116]:
 for yaw in [0,40,90]:
  jobs.append([str(out/'views'/f'tissue-{f}-{yaw}'),[[k,'upper'+str(f),yaw,0,0,1164,0] for k in keys],589,464,448])
with (out/'data'/'tissue.csv').open('w',newline='') as h:
 wr=csv.DictWriter(h,fieldnames=list(tab[0]));wr.writeheader();wr.writerows(tab)
write(w/'tissue.json',jobs)
