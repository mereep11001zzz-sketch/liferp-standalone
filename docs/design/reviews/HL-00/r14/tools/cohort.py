from whole import *
from concurrent.futures import ProcessPoolExecutor
from scipy.spatial import cKDTree
import fast_simplification as ft,csv
samples={'base':{},'short':dict(height=-80,leg=-37,arm=-21),'tall':dict(height=80,leg=38,arm=21),
 'longleg':dict(leg=48),'torso':dict(leg=-48),'frame':dict(span=32,rib=20,depth=16,pelvis=-15),'hip':dict(span=-24,rib=-11,depth=-9,pelvis=24),
 'muscle':dict(upper=1.05),'legmuscle':dict(thigh=12.),'fat':dict(fat=1.62),'deposit':dict(dist=1.),
 'nose':dict(nose=3.5),'P':dict(eye=2.1,head=9,cheek=1.6,mouth=2.5,nose=-2.1,jaw=6,ear=2.1),
 'Q':dict(eye=-1.4,head=-7,cheek=-.7,mouth=-1.9,nose=3.,jaw=-6.,ear=-1.7)}
samples.update(A=dict(samples['P'],height=-63,leg=-29,arm=-13,span=22,rib=13,pelvis=6,fat=1.15,upper=.54,bias=.21,bust=-.45,habit=5),
 B=dict(samples['Q'],height=71,leg=44,arm=19,span=-8,rib=-6,pelvis=11,depth=-6,fat=.91,thigh=11.,dist=-.46,bias=-.18,bust=.47,habit=-4))
samples.update(orbit=dict(socket=2,eye=1.8),jaw=dict(jaw=6),mass=dict(masseter=3),slope=dict(tilt=3,habit=6),bias=dict(bias=.48))
samples.update(span=dict(span=26),deep=dict(depth=15),pelvis=dict(pelvis=21),forelimb=dict(arm=24))
samples.update(chestS=dict(bust=-.83),chestL=dict(bust=.79),localfat=dict(local=5))
def one(key):
 s,n=key[0],key[1:];folder=w/key;folder.mkdir(exist_ok=True)
 ti=time.perf_counter();r=body(s,**samples[n]);r.save(folder);r=load(folder)
 v,t=generate(r,'adult',3.8)
 np.savez(folder/'outer.npz',v=v,t=t)
 first=time.perf_counter()-ti
 from condition import condition
 a,b=ft.simplify(v,t,target_count=228000)
 a=a.astype('f')
 ix,b=condition(a,b)
 np.savez(folder/'228000.npz',v=a[ix],t=b.astype('i'))
 p=r.j;std=body(s);sp=std.j
 def norm(v):return float(np.linalg.norm(v))
 def ends(j):return np.array([norm(np.array(j[a+'.L'])-j[b+'.L']) for a,b in [('ac','elbow'),('elbow','wrist'),('hip','knee'),('knee','ankle')]])
 mask=lambda q:np.ptp(v[q,1])
 x,y,z=v.T;h=p['ac.L'][2];g=p['root'][2]
 ec=2*len(v)-len(t)
 info=dict(id=key,params=json.dumps(samples[n],separators=(',',':')),height=z.max(),shoulders=p['ac.L'][0]*2,hip=p['hip.L'][0]*2,leg=sum(ends(p)[2:]),arm=sum(ends(p)[:2]),fat=r.par['fat'],muscle=r.par['upper'],lower=r.par['thigh'],armAP=mask((x>p['ac.L'][0]+9)&(abs(z-(h-144))<10)),bellyAP=mask((abs(x)<90)&(abs(z-g-128)<8)),thighAP=mask((abs(x)<189)&(abs(z-g+190)<9)),headWidth=np.ptp(x[(z>p['eye.L'][2]-58)]),pivot=max(norm(np.array(sp[k])-v0) for k,v0 in p.items() if not k.startswith(('eye','tip'))),boneDiff=max(abs(ends(p)-ends(sp))),vertices=len(v),tri=len(t),euler=ec/2,generate_s=first,total_s=time.perf_counter()-ti)
 write(folder/'info.json',info);print(key,info['euler'],round(first,2),flush=True)
def record():
 tab=[];settings={}
 for s in 'MF':
  for n in samples:
   if n in ('chestS','chestL','localfat') and s=='M':continue
   d=w/(s+n);tab.append(read(d/'info.json'));spec=read(d/'body.json');settings[s+n]=dict(j=spec['j'],inputs=spec['par'])
 write(out/'data'/'inputs.json',settings)
 with (out/'data'/'measures.csv').open('w',newline='') as fp:
  wr=csv.DictWriter(fp,fieldnames=list(tab[0]));wr.writeheader();wr.writerows(tab)
if __name__=='__main__':
 if sys.argv[1]=='sum':record()
 else:
  names=[s+n for n in samples for s in ('F' if n in ('chestS','chestL','localfat') else 'MF')] if sys.argv[1]=='all' else sys.argv[1:]
  with ProcessPoolExecutor(max_workers=int(os.environ.get('JOBS',4))) as pool:list(pool.map(one,names))
