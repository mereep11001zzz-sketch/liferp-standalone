"""Inter-leg contact is a topology question before it is a distance question."""
from motion import *
from shoot import add,save,jobs
from compare import plane
from PIL import Image,ImageDraw
import csv
def legs(r,i):
 v=r.v;out=v.copy();x,y,z=v.T;h=r.h-z
 open=S(i,0,9)*S(i,20,10);single=S(i,11,21)*S(i,31,23)
 for side,t in [(1,'.L'),(-1,'.R')]:
  H=r.j['hip'+t];W=r.sleeve[t];sh=r.j['shoulder'+t]
  ids=(side*x>-79)&(h>-82)&(W<.1)
  q=v[ids];xx=abs(q[:,0]);B=h[ids]
  # Release inner fascia progressively. The same triangles and attachment order are maintained.
  lateral=side*q[:,0]
  # Independent broad sagittal and coronal rotations. Share vertical motion over the pubic arch only.
  roll=S(B,-79,190)
  sagittal=roll*S(lateral,0,70)
  coronal=roll*(S(lateral,0,37)+(1-S(lateral,0,37))*S(B,104,147)*S(lateral,0,.31))
  rv=np.deg2rad([-43*single*(side>0),-side*(17*open+6*single*(side>0)),0])
  p=spin(q,H,a(rv[0],0,0),sagittal)
  delta=spin(p,H,a(0,rv[1],0),coronal)-p
  delta[:,2]=(spin(p,H,a(0,rv[1],0),sagittal)-p)[:,2]
  out[ids]+=p+delta-q
  arms=W>0
  out[arms]+=spin(v[arms],sh,a(0,-side*.26,0)*open,W[arms])-v[arms]
 # The saddle moves continuously across the midline. Below it the two opposed boundaries are separate.
 delta=out-v
 # No averaging across contacting faces.
 return v+delta
def record(k):
 r=Rig(k);d=r.d;v,t=r.v,r.t;E=extras(r.r)
 path=d/'hip';path.mkdir(exist_ok=True)
 rows=[];art=Image.new('RGB',(2160,925),'#243747');draw=ImageDraw.Draw(art)
 frames=[0,5,9,15,21,31]
 def measure(q,t,i,drawit=False):
  x=q[:,0];edges=t[(x[t].min(1)<0)&(x[t].max(1)>=0)]
  edges=edges[abs(q[edges,0].mean(1))<30]
  extent=r.h-q[edges,2].min()
  counts=[]
  for j,h in enumerate([125,160,202]):
   h1=r.h-h;cut=plane(q,t,h1)
   cut=cut[abs(cut[:,:,0].mean(1))<268]
   over=np.count_nonzero(cut[:,:,0].min(1)*cut[:,:,0].max(1)<=0)
   X=cut[:,:,0].ravel();gap=0 if over else X[X>0].min()-X[X<0].max()
   counts.extend([over,gap])
   if drawit:
    for l in cut:
     draw.line([(frames.index(i)*360+180+.642*x,151+j*306-.642*(y+83)) for x,y,z in l],fill='#F6CC87' if l[0,0]>0 else '#93DDE7',width=2)
  return [k,i,extent,len(edges[q[edges,2].max(1)<r.h-145]),*counts]
 for label in ['bed','dense','base','rest']:
  if (d/(label+'.npz')).exists():
   g=np.load(d/(label+'.npz'));rows.append(measure(g['v'],g['t'],label))
 for i in range(32):
  p=legs(r,i);rows.append(measure(p,t,i,i in frames))
  np.savez(path/('%03d.npz'%i),v=p,t=t,**E)
  if i:
   rows.append(measure((prev+p)*.5,t,i-.5))
  prev=p
 art.save(out/'views'/(k+'-innerSection.png'))
 for tag,yaw,elev in [('front',0,0),('below',27,-24)]:
  add(k+'-inner'+tag,[(k,'hip/%03d'%i,yaw) for i in frames],583,520,r.h-126,371,pitch=elev)
 return rows
if __name__=='__main__':
 keys=['Ma','Mz','Mzdeep','Fa','Fz','Fzdeep']
 if '--new-only' in sys.argv:keys=['Mz','Mzdeep','Fz','Fzdeep']
 rows=[]
 for n in keys:
  print(n,flush=True);rows.extend(record(n))
 with (out/'data/medial.csv').open('w',newline='') as f:
  w=csv.writer(f);w.writerow('case sample lowestBridge centralFaces crossings125 gap125 crossings160 gap160 crossings202 gap202'.split());w.writerows(rows)
 for n,ids in [('split',['Ma','Mz','Fa','Fz']),('below',['Mz','Mzdeep','Fz','Fzdeep'])]:
  if n=='split' and '--new-only' in sys.argv:continue
  (work/n).mkdir(exist_ok=True)
  for i in range(32):
   jobs.append([str(work/n/('%03d'%i)),[[k,'hip/%03d'%i,0 if n=='split' else 27,0,0,798 if k[0]=='M' else 736,0 if n=='split' else -24] for k in ids],576,550,389])
 save('inner')
