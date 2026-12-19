from boards import *
from sections import *
import csv
rows=[]
for s in 'MF':
 k=s+'z';r=load(k)
 for q,seq,w,h,z,x,y,a in [('arm',[0,24,28,39],608,804,r.J-265,r.sp+76,-53,61),('reach',[0,6,11,19],520,505,r.J-111,120,0,28),('abdomen',[0,164,168,179],587,728,r.H+207,0,-31,59)]:
  view(s+'-drive-'+q,[(k,'tissue%d'%i if j==0 else 'poses/%03d'%i,a)for i in seq for j in [0,1]],w,h,z,338,x,y)
 # Radii along fixed rays from the humeral axis. Stop on first crossing to avoid counting an overlapping trunk.
 for suffix in ['p','pm','pf','pmf','ph','pl']:
  r=load(s+suffix)
  for site in ['25','52','78']:
   c,M,_=cut(r,site)
   for stack in ('bed','base','reduced'):
    g=np.load(r.root/(stack+'.npz'));line=plane(g['v'],g['t'],c,M)
    radii=[]
    for u in [0,.5*np.pi,np.pi,1.5*np.pi]:
     x,y=(line@np.array([[np.cos(u),-np.sin(u)],[np.sin(u),np.cos(u)]])).transpose(2,0,1)
     hit=np.where((y[:,0]>0)!=(y[:,1]>0))[0];x,y=x[hit],y[hit]
     t=x[:,0]+(x[:,1]-x[:,0])*y[:,0]/(y[:,0]-y[:,1])
     radii.append(min(t[t>0],default=np.nan))
    rows.append([r.k,site,stack,*radii])
with (base/'data/rays.csv').open('w',newline='') as file:
 wr=csv.writer(file);wr.writerow('key station surface plusX posterior minusX anterior'.split());wr.writerows(rows)
flush('linkage')
