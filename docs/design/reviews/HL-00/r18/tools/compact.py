from pathlib import Path
import sys,time,csv
sys.path.insert(0,str(Path(__file__).parent))
from stage import *
from mathutils.bvhtree import BVHTree
def test(k,kind):
 clear();n=k+kind;d=root/n
 arm,o,aux,c=make(n)
 frames=[0,3,6,9,11,19,24,28,39,48,60,64,66,68,75,79,83,93,108,125,133,144,148,159,168,179]
 capture(n,arm,o,aux,frames)
 bpy.context.scene.frame_set(0)
 fn=out/'exports'/(n+'.blend');bpy.ops.wm.save_as_mainfile(filepath=str(fn),compress=True)
 rows=[];source=root/k
 rev=np.load(d/'map.npz')['rev'];j=json.loads((source/'border.json').read_text())
 A=np.load(d/'anchors.npz');B=np.load(source/'anchors.npz')
 eyes=[list(A['names']).index('Eye'+s) for s in ['.L','.R']]
 for a,i in enumerate(frames):
  g=np.load(d/('poses/%03d.npz'%i));v=g['v'];t=g['t'];big=np.load(source/('poses/%03d.npz'%i))['v']
  tree=BVHTree.FromPolygons(v.tolist(),t.tolist(),all_triangles=True)
  dist=[tree.find_nearest(u)[3]for u in big[::19]]
  close=[tree.find_nearest(A['v'][a,h,0])[3]-12 for h in eyes]
  small=np.linalg.norm(big-v[rev],axis=1)
  watch=(big[:,2]<6) if i not in [125,133] else (big[:,2]<0)
  blink=[]
  for s in ['.L','.R']:
   off=j['eye'+s]+800;p=np.arange(41)
   blink.append(np.linalg.norm(v[rev[off+p]]-v[rev[off+(-p)%80]],axis=1).max())
  hits=sum(1 for h,l in tree.overlap(tree) if h<l and set(t[h]).isdisjoint(t[l]))
  rows.append([n,i,len(t),len(g['t1']),len(t)+len(g['t1']),fn.stat().st_size,*np.percentile(dist,[95,100]),np.max(abs(A['v'][a]-B['v'][i])),max(blink),min(close),max(small[watch],default=0),hits])
 return rows
with (out/'data/compact.csv').open('w',newline='')as f:
 c=csv.writer(f);c.writerow('name frame skin ocularOral total bytes p95mm peakmm boneMax lidMax eyeClearance soleDelta selfPairs'.split())
 for k in ['Mz','Fz']:
  for kind in ['Near','Far']:c.writerows(test(k,kind));f.flush()
