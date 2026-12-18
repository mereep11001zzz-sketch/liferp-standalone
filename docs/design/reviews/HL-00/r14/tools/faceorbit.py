"""Isolate sampling across posterior orbital clearance, using unchanged authored solids."""
from facefull import *
from whole import grids
for key in sys.argv[1:]:
 r=load(w/key);c=cfg(r);H=c['H']
 x,auto,z=grids(r,'adult',3.8)
 # Rebuild the preceding unguarded Y spacing to reproduce the diagnosed failure.
 y=np.r_[np.linspace(-137,-64,58,endpoint=False),np.linspace(-64,75,57,endpoint=False)]
 x=x[(x>9)&(x<60)];y=y[(y>-108)&(y<-53)];z=z[(z>H-24)&(z<H+24)]
 grid=Field([x,y,z])
 for a in r.items.values():grid.sample(a)
 i=np.argmin(abs(y+64));y2=np.insert(y,i+1,(y[i]+y[i+1])*.5)
 sub=Field([x,[y2[i+1]],z])
 for a in r.items.values():sub.sample(a)
 grid2=Field([x,y2,z]);grid2.d=np.concatenate([grid.d[:,:i+1],sub.d,grid.d[:,i+1:]],1)
 result=[]
 for test,g in [('initial',grid),('refined',grid2)]:
  v,t=g.extract()
  e=islands(len(v),t);eye=np.array(r.j['eye.L']);d=np.linalg.norm(v-eye,axis=1)
  u=t[(d[t]>13.2).any(1)&(d[t]<13.2).any(1)]
  near=int(e[np.argmin(np.linalg.norm(v-eye+[0,12,0],axis=1))])
  result.append(dict(trial=test,counts=np.bincount(e),intersecting=len(u),frontComponent=near,componentMax=float(d[e==near].max()),lastGridY=g.coords[1][i-1:i+4]))
 print(key,result,flush=True);write(out/'face'/(key+'-orbit.json'),result)
