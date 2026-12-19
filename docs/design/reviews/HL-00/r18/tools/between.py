from pathlib import Path
from mathutils.bvhtree import BVHTree
import os,sys,csv,bpy,numpy as np
sys.path.insert(0,str(Path(__file__).parent))
from stage import evalv
base=Path(os.environ['HL13']);k=Path(bpy.data.filepath).stem[-1]+'z'
o=bpy.context.scene.objects[k+' | Skin'];t=np.empty(3*len(o.data.polygons),'i');o.data.loops.foreach_get('vertex_index',t);t=t.reshape(-1,3)
rows=list(csv.DictReader((base/'data/grip.csv').open()))
with (base/('data/'+k+'-half.csv')).open('w',newline='')as g:
 c=csv.writer(g);c.writerow(['frame','self','floor','leftSphere','rightSphere'])
 for i in [5,6,10,11,18,27,47,63,65,66,67,68,70,71,72,75,82,84,92,94,107,124,132,143,147,151,167]:
  bpy.context.scene.frame_set(i,subframe=.5)
  v=evalv(o);tree=BVHTree.FromPolygons(v.tolist(),t.tolist(),all_triangles=True)
  hits=sum(1 for a,b in tree.overlap(tree) if a<b and set(t[a]).isdisjoint(t[b]))
  contact=[]
  if 60<=i<80:
   for s in ['.L','.R']:
    r=next(u for u in rows if u['case']==k and u['side']==s)
    contact.append(tree.find_nearest([float(r[j])for j in 'xyz'])[3]-float(r['radius']))
  c.writerow([i+.5,hits,v[:,2].min(),*contact])
