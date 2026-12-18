"""Hold interpupillary distance fixed and vary orbital depth alone."""
from facecohort import *
if __name__=='__main__':
 rows=[];jobs=[]
 for s in ('F','M'):
  k=s+'single';a=dict(socket=1.45)
  r=one(s,a,'single');ref=w/(s+'base');v=np.load(ref/'full.npz')['v'];u=np.load(w/k/'full.npz')['v']
  D=cKDTree(u).query(v)[0];x,y,z=v.T;H=cfg(r)['H'];z=z-H
  baseline=read(ref/'parts.json')
  motions={i:round(float(np.linalg.norm(np.subtract(j,baseline['anchors'][i]))),3) for i,j in r.j.items()}
  rows.append(dict(k=k,socket=a['socket'],eye_l=motions['eye.L'],eye_r=motions['eye.R'],jawPivot=motions['jaw'],surface=D.max(),jawSurface=D[(abs(x)<35)&(z<-76)&(y<-55)].max(),eyeSurface=D[(abs(abs(x)-31)<17)&(abs(z)<12)&(y<-53)].max()))
  slots=[[name,0,u,0,0,H+3,0] for u in [35,90] for name in [s+'base',k]]
  jobs.append([str(dest/(s+'-depth-alone')),slots,230,269,360])
 write(w/'depthalone.json',jobs)
 write(dest/'depth-alone.json',rows)
