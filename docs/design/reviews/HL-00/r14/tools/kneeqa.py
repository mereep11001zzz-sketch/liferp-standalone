import bpy,os,sys,json,numpy as np
from mathutils.bvhtree import BVHTree
from pathlib import Path
w=Path(os.environ['HLW']);out=Path(os.environ['HL13'])/'knee'
def check(path):
 d=np.load(path);t=d['t'];v=d['v']
 b=BVHTree.FromPolygons(v.tolist(),t.tolist(),all_triangles=True)
 hits=[(i,j) for i,j in b.overlap(b) if i<j and set(t[i]).isdisjoint(t[j])]
 pts=v[t[np.array(hits,dtype=int).reshape(-1,2)[:,0]]].mean(1)
 info=dict(count=len(hits),first=pts[:3].round(3).tolist(),lowest=float(v[:,2].min()))
 if hits:print(str(path.parent.name),path.stem,len(hits),pts.min(0),pts.max(0),flush=True)
 return info
if __name__=='__main__':
 for tag in sys.argv[sys.argv.index('--')+1:]:
  records={}
  for root in ['M','F']:
   p=w/(root+tag)
   records[root]={q.stem:check(q) for q in p.glob('*.npz') if q.stem.isdecimal() or q.stem.startswith('old')}
  (out/('QA-'+tag+'.json')).write_text(json.dumps(records,indent=1),encoding='utf-8')
