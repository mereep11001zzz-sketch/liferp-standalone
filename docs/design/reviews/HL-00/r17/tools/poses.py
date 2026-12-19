from motion import *
from grip import gesture,classify,cKDTree
import csv
def eye(r,v):
 gaps=[];clear=[]
 for s in [-1,1]:
  q=r.p['eye'+str(s)]['offset']+720
  gaps.append(np.max(norm(v[q:q+41]-v[q+np.r_[0,79:39:-1]])))
  O=r.j['eye.L' if s==1 else 'eye.R']
  sel=norm(v-O)<24;faces=v[r.t[sel[r.t].all(1)]].astype(float)
  point=trimesh.triangles.closest_point(faces,np.tile(O,(len(faces),1)))
  clear.append(min(norm(point-O))-12.05)
 return [max(gaps),min(clear)]
def act(f):
 pulse=lambda a,b,c,d:float(S(f,a,b)*S(f,d,c))
 if f<60:return ['arm','squat','chair'][f//20],float(S(f%20,0,8)*S(f%20,19,11))
 if f<70:return 'spread',pulse(60,64,65,69)
 if f<84:return 'fist',pulse(69,76,77,83)
 if f<100:return 'pinch',pulse(83,90,93,99)
 return 'face',[pulse(108,114,119,125),pulse(100,103,104,108)+pulse(114,116,117,120),pulse(124,130,132,139)]
def gap(v):
 x,y,z=v.T
 return min(z[(abs(x)<232)&(y>=120)&(y<=450)&(z>220)],default=999)-405
def run(k):
 r=Rig(k);path=r.d/'pose';path.mkdir(exist_ok=True)
 r.seatz=533
 for _ in range(4):r.seatz-=gap(r.fold(1,True)[0])
 print(k,r.seatz,flush=True)
 rows=[];track={};cache={}
 for f in range(140):
  name,x=act(f);key=str((name,x));arm=name=='arm';bend=name in ('squat','chair')
  if key not in cache:
   if name in ('spread','fist','pinch'):
    v=gesture(r,x,name,(.54 if not r.r.f else .62) if name=='pinch' else .15 if name=='fist' else 1)
    mark={}
   else:v,mark=pose(r,name,x)
   cache[key]=(v,mark)
  v,mark=cache[key];track[f]=[name,x,mark];e=extras(r.r,x[2] if name=='face' else 0)
  err=[];pin=[]
  if arm or bend:
   for t in ['.L','.R']:
    ref=[r.j[n+t] for n in (['shoulder','elbow','wrist','SC','AC'] if arm else ['hip','knee','ankle'])]
    err.extend(abs(norm(np.diff(ref,axis=0))-norm(np.diff(mark[t],axis=0)))[[0,1,3] if arm else [0,1]])
  if bend:
   sit=name=='chair';a0=(9 if sit else 28)*x+(24 if sit else 8)*np.sin(x*np.pi)
   e['v1']=spin(e['v1'],r.j['pelvis'],a(np.radians(a0),0,0))+mark['.L'][0]-r.j['hip.L']
   if sit:
    obj=trimesh.creation.box(extents=[464,330,22]);e.update(v2=obj.vertices+[0,285,394],t2=obj.faces)
  if name=='pinch':
   for side in [1,-1]:
    ids,*_,th,ind=classify(r.v,r.j,side);p=v[ids];pin.append(min(cKDTree(p[ind]).query(p[th])[0]))
  err0=max(norm(v-r.v))
  rows.append([f,name,x,err0,max(err,default=0),gap(v) if name=='chair' else '',*(eye(r,v) if name=='face' else ['','']),*pin])
  np.savez(path/('%03d.npz'%f),v=v.astype('f'),t=r.t,**e)
 write(out/'data'/(k+'-pivots.json'),track)
 with (out/'data'/(k+'-move.csv')).open('w',newline='') as fp:
  a1=csv.writer(fp);a1.writerow('frame track command maxDelta boneErr chairGap lidGap globeClear padL padR'.split());a1.writerows(rows)
if __name__=='__main__':
 for k in sys.argv[1:]:run(k)
