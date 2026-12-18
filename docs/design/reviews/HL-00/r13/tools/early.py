from motion import *
import csv
def sequence(k):
 r=load(w/k);v,t=readmesh(w/k);attach(v,t,r)
 control=read(Path(os.environ['HL12'])/'data'/r.sex/'kinematics.json')
 ctl={a['frame']:[a.get('armL',0),a.get('plane',0)] for a in control}
 d=w/k/'motion';d.mkdir(exist_ok=True)
 poses={}
 for f in [1,10,32,*range(69,148,2),84,90,98,116]:
  if f==1:p=v
  else:p=raise2(v,r,*ctl[f])
  if f in (10,32,84,90,98,116,147):np.savez(w/k/str(f),v=p,t=t)
  np.save(d/str(f),p)
  poses[str(f)]=ctl[f]
 write(w/k/'angles.json',poses)
 a=np.array(r.j['ac.L']);e=np.array(r.j['elbow.L'])
 def measure(z):
  u=z[:,0];return [float(u[abs(z[:,2]-a[2])<65].max()*2),float(np.ptp(z[(abs((z-a)@unit(e-a)-150)<12)&(u>a[0]+8),1]))]
 print(k,measure(v),flush=True)
 write(out/'data'/(k+'-dims.json'),dict(points=r.j,section=measure(v),command=poses))
if __name__=='__main__':
 for k in sys.argv[1:]:sequence(k)
