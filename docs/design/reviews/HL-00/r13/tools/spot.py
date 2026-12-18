from takes import *
for k in sys.argv[1:]:
 r=getbody(k)
 for f,a in track(r):
  if f in [206,420,442,444,468,492,510,536,542,554]:
   if f==510:r.state=Dynamics(r);continue
   p,e,m,*_=pose(r,a)
   if f==442:print(k,'Margin',m['total'])
   np.savez(w/k/('zz'+str(f)+'.npz'),v=p,t=r.t,**e)
