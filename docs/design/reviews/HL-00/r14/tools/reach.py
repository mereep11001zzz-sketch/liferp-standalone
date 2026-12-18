from kinetics import *
import trimesh as tr
def fixture(r):
 g=vec(324,-505,1704) if r.f else vec(365,-545,1800)
 b=tr.creation.box([360,160,23.99]);v=b.vertices+g+[0,-20,12.005]
 target=tr.creation.cylinder(30,.01,sections=64)
 return g,dict(v2=v,t2=b.faces,v3=target.vertices+g+[0,0,.005],t3=target.faces)
def plan(r):
 solver=r.bind[1];A,E,W=solver.a,solver.e,solver.l
 g,_=fixture(r);S0=vec(-4,-36,41);goal=g-[0,0,.16]
 b=unit(vec(0,-.70,-.715))
 hand=np.flatnonzero((r.v[:,0]>223)&(r.v[:,2]<W[2]-62))
 pt=r.v[hand[np.argmax((r.v[hand]-W)@b)]]
 f=unit(vec(1,0,0));R=np.array([f,np.cross(b,f),b])
 x,y,z=R@(pt-W)
 a=np.arctan2(*(goal-A-S0)[[1,0]])-np.arctan2(y,x)
 M=Rotation.from_rotvec(vec(0,0,a)).as_matrix()@R
 L=goal-M@(pt-W)
 a0=A+S0;d=np.linalg.norm(L-a0);u=np.linalg.norm(E-A);v=np.linalg.norm(W-E)
 J=ik((u,v,L),a0,E,unit(vec(.54,.24,-.87)))
 if d>u+v:J=a0+unit(L-a0)*u;L=J+unit(L-J)*v
 rv=align(E-A,J-a0);m=Rotation.from_rotvec(rv).as_matrix()
 rb=align(m@(W-E),L-J)
 rw=Rotation.from_matrix(M@(Rotation.from_rotvec(rb).as_matrix()@m).T).as_rotvec()
 print('reach',r.id,round(np.rad2deg(np.arccos(-unit(J-a0)[2])),2),'slack',round(u+v-d,2),'tilts',np.rad2deg([np.linalg.norm(t) for t in (rv,rb,rw)]).round(),flush=True)
 return S0,rv,rb,rw
def reach(r,t):
 if not hasattr(r,'reach'):r.reach=plan(r)
 off,rv,rb,rw=[t*u for u in r.reach];solver=r.bind[1]
 A,E,W=solver.a,solver.e,solver.l
 p=solver.place(rv,off)
 mat=Rotation.from_rotvec(rv).as_matrix()
 J=A+off+mat@(E-A)
 L=J+Rotation.from_rotvec(rb).as_matrix()@mat@(W-E)
 z=r.v[:,2];x=r.v[:,0]
 if not hasattr(r,"hands"):armzone(r)
 wt=S(x,173,223)*S(E[2]-z,-62,72)*(r.hands|(z>solver.a[2]-336))
 sel=wt>0
 p[sel]=turn(p[sel],J,rb,wt[sel])
 w2=S(x,218,286)*S(W[2]-z,-38,35);ids=w2>0
 p[ids]=turn(p[ids],L,rw,w2[ids])
 g,ext=fixture(r);dp=p-g
 inside=(abs(dp[:,0])<=180)&(dp[:,1]<=60)&(dp[:,1]>=-100)
 near=inside&(np.linalg.norm(dp[:,:2],axis=1)<=30)
 return p.astype('f'),ext,dict(goal=g,under=-dp[inside,2].max(initial=-999),gap=-dp[near,2].max(initial=-999),wrist=L,elbow=J,ac=A+off)
if __name__=='__main__':
 for k in sys.argv[1:]:
  r=getbody(k,bind=True)
  for f in [0,.55,.87,.95,1]:
   p,o,d=reach(r,f);print(k,f,d['under'],d['gap'])
   np.savez(w/k/('reach'+str(f)+'.npz'),v=p,t=r.t,**o)
