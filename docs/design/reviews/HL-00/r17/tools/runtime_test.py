import os,numpy as np,json,csv,sys
from mathutils.bvhtree import BVHTree as Tree
from pathlib import Path
root=Path(__file__).resolve().parents[1];work=Path(os.environ['HLW'])
rows=[];bad={}
for s in 'MF':
 d=work/(s+'z');p=json.loads((d/'boundaries.json').read_text());ctrl=json.loads((d/'parts.json').read_text())
 for level in ['near','far']:
  data=np.load(root/'exports'/(s+'-'+level+'.npz'));t=data['t'];idx=data['indices']
  for f in data['f']:
   v=data['v'+str(f)];u=data['o'+str(f)]
   b=Tree.FromPolygons(v,t,all_triangles=True);oral=Tree.FromPolygons(u,data['oralT'],all_triangles=True)
   hits=[(i,j) for i,j in b.overlap(b) if i<j and set(t[i]).isdisjoint(t[j])]
   if hits:
    q=np.unique(t[np.array(hits).ravel()])
    bad.setdefault(s+level,set()).update(idx[q].tolist())
   points=np.round(v[t[[i for i,j in hits[:4]],0]],1)
   lids=[];clear=[]
   for side,tag in [(-1,'.R'),(1,'.L')]:
    a=p['eye'+str(side)]['offset']+720
    seq=np.arange(a,a+80);ii=np.searchsorted(idx,seq);assert np.array_equal(idx[ii],seq)
    lids.append(max(np.linalg.norm(v[ii[:41]]-v[ii[np.r_[0,79:39:-1]]],axis=1)))
    if f>=100:clear.append(b.find_nearest(ctrl['joints']['eye'+tag])[3]-12.05)
   full=np.load(d/'pose'/('%03d.npz'%f))['v']
   protected=max(np.linalg.norm(v[data['protected']]-full[idx[data['protected']]],axis=1))
   rows.append([s,level,f,len(hits),len(b.overlap(oral)),max(lids),min(clear,default=''),protected,v[:,2].min(),points.tolist()])
  print(s,level,max(x[3] for x in rows if x[:2]==[s,level]),flush=True)
if bad:
 for key,values in bad.items():
  path=work/(key+'.json')
  if path.exists():values.update(json.loads(path.read_text()))
  path.write_text(json.dumps(sorted(values)))
with (root/'data'/('runtime'+sys.argv[-1]+'.csv')).open('w',newline='') as s:
 w=csv.writer(s);w.writerow('case lod frame self auxiliary lids clear protectedError minZ examples'.split());w.writerows(rows)
