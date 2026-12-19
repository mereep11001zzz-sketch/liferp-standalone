from boards import *
def loc(k,i,n,a=35):
 r=R[k];J=r.J
 x=y=0;pitch=0;f='poses/%03d'%i
 if n=='face':x=0;y=-4;z=r.I-18;a=31
 elif n=='grip':
  f='grip'+str(i);x,y,z=r.j['wrist.L']+[-21,-23,-65];a=-52
 elif n=='shoulder':x=146;z=J-57;a=-17
 elif n=='reach':z=1040;a=12
 elif n=='flex':x=r.sp+127;y=-117;z=J-349;a=67
 elif n=='hips':z=873;a=31
 elif n=='knees':z=565;y=-35;a=85
 elif n=='spine':z=r.H+245;a=63
 return [k,f,a,x,y,z,pitch]
R={k:load(k)for k in ['Mz','Fz']}
for name,lo,hi,w,h,px in [('face',80,120,238,312,422),('grip',60,80,212,253,376),('reach',0,20,1736,2220,462),('shoulder',0,20,518,566,402),('flex',20,60,605,997,366),('hips',120,160,966,1878,358),('knees',140,160,787,1222,388),('spine',160,180,695,1005,378)]:
 out=work/'frames'/name;out.mkdir(exist_ok=True,parents=True)
 for i in range(lo,hi):jobs.append([str(out/('%03d'%(i-lo))),[loc(k,i,name) for k in R],w,h,px])
flush('movie')
