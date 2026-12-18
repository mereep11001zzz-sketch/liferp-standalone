"""Run inside Blender after breast.py. Count intersections, skipping incident triangles."""
import os, csv, numpy as np
from mathutils.bvhtree import BVHTree
from pathlib import Path
work=Path(os.environ['HLW'])
rows=[]
for k in ['FchestS','Fbase','FchestL','Flocalfat','Morbit']:
 for f in (['upper1','upper90','upper116'] if k!='Morbit' else ['outer','228000']):
  mesh=np.load(work/k/(f+'.npz'))
  v,t=mesh['v'],mesh['t']
  tree=BVHTree.FromPolygons(v,t,all_triangles=True)
  pairs=[(a,b) for a,b in tree.overlap(tree) if a<b and set(t[a]).isdisjoint(t[b])]
  row=[k,f,len(v),len(t),len(v)-len(t)//2,len(pairs),pairs[:2]]
  rows.append(row)
  print(row,flush=True)
  del tree
with (Path(os.environ['HL13'])/'data'/'tissue-check.csv').open('w',newline='') as fp:
 writer=csv.writer(fp)
 writer.writerow(['case','pose','v','t','V-T/2','intersections','examples'])
 writer.writerows(rows)
