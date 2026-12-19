"""Blender bvh checks on a saved or regenerated set of surface samples."""
import numpy as np,os,sys,json,csv
from pathlib import Path
from mathutils.bvhtree import BVHTree
w=Path(os.environ['HLW']);out=Path(__file__).resolve().parent.parent
def scan(k,d,label):
 m=json.loads((d/'parts.json').read_text());z=m['joints']['pelvis'][2]
 g=np.load(d/'rest.npz');t=g['t'];v=g['v']
 def surfaces(q,f):
  p=q['v'];b=BVHTree.FromPolygons(p,t,all_triangles=True)
  selfhits=np.array([(i,j) for i,j in b.overlap(b) if i<j and set(t[i]).isdisjoint(t[j])],int)
  examples=[]
  if len(selfhits):
   points=v[t[selfhits[:,0],0]]
   examples=[x.tolist() for x in np.unique(np.round(points/25)*25,axis=0)[:15]]
  other=0
  if 'v1' in q:
   extra=BVHTree.FromPolygons(q['v1'],q['t1'],all_triangles=True)
   other=len(extra.overlap(b))
  feet=(v[:,2]<2)
  return [k,f,len(selfhits),other,p[:,2].min(),np.max(np.linalg.norm(p[feet]-v[feet],axis=1)),examples]
 if label.startswith('quick'):
  return [surfaces(np.load(d/(n+'.npz')),n) for n in ['portrait','arm','squat','chair','pinch','fist','face','blink','jaw']]
 result=[];last=None
 for q in sorted((d/'pose').glob('*.npz')):
  f=int(q.stem)
  if label.startswith('mouth') and f<100:continue
  data=dict(np.load(q));result.append(surfaces(data,f))
  if last is not None and f in [4,5,6,7,8,9,10,11,17,22,24,26,28,30,40,42,44,46,48,50,59,66,67,68,69,84,85,86,87,97,99,101,114,115,116,120,123,124,125,129,131,134,135,137]:
   result.append(surfaces({n:(val+last[n])*.5 if n.startswith('v') and n in last else val for n,val in data.items()},f-.5))
  last=data
 return result
args=sys.argv[sys.argv.index('--')+1:];rows=[]
for k in args[1:]:
 a=scan(k,w/k,args[0]);rows+=a
 print(k,len(a),max(i[2] for i in a),flush=True)
with open(out/'data'/(args[0]+'.csv'),'w',newline='') as fp:
 t=csv.writer(fp);t.writerow(['case','frame','self','eyesTeeth','minZ','soleDelta','sites']);t.writerows(rows)
