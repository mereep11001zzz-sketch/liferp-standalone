from pathlib import Path
from mathutils.bvhtree import BVHTree
import numpy as np,os,sys,json,csv
w=Path(os.environ['HLW']);out=Path(os.environ['HL13'])
def inspect(k):
 d=w/k
 j=json.loads((d/'guide.json').read_text())['joints']
 ring=json.loads((d/'border.json').read_text())
 q=np.load(d/'anchors.npz');bones=q['v'];A={s:i for i,s in enumerate(q['names'])}
 rest=np.load(d/'poses/000.npz')['v']
 H=j['root'][2];J=j['shoulder.L'][2];E=j['eye.L'][2]
 rows=[];fingers=[]
 for u,i in enumerate(q['frames']):
  if i not in [0,3,6,9,11,15,19,24,28,33,39,48,59,63,66,68,74,79,82,83,91,93,99,104,108,119,125,130,133,139,144,148,153,159,168,179]:continue
  g=np.load(d/('poses/%03d.npz'%i));v=g['v'];t=g['t']
  tree=BVHTree.FromPolygons(v.tolist(),t.tolist(),all_triangles=True)
  bad=[(a,b)for a,b in tree.overlap(tree)if a<b and set(t[a]).isdisjoint(t[b])]
  z=[rest[t[a,0],2] for a,b in bad]
  counts=np.histogram(z,[-100,H-170,H+100,J-172,J+73,E+222])[0].tolist()
  xr=rest[t[:,0]]
  lids=[];gap=[]
  for tag in ['.L','.R']:
   n='eye'+tag
   h=ring[n]+800
   ids=np.arange(41);lids.append(np.linalg.norm(v[h+ids]-v[h+(-ids)%80],axis=1).max())
   gap.append(tree.find_nearest(bones[u,A['Eye'+tag],0])[3]-12)
  a,b=bones[u,A['Arm.L']];angle=np.degrees(np.arccos((a-b)[2]/np.linalg.norm(a-b)))
  lens=np.linalg.norm(np.diff(bones[[0,u]],axis=2),axis=3)
  toe=rest[:,2]<2
  leg=rest[t,2].max(1)<H-154
  cross=np.count_nonzero(leg&(rest[t,0].min(1)<0)&(rest[t,0].max(1)>0))
  rows.append([k,int(i),angle,abs(lens[1]-lens[0]).max(),len(bad),*counts,cross,max(lids),min(gap),v[:,2].min(),np.linalg.norm((v-rest)[toe],axis=1).max(),np.linalg.norm(v-rest,axis=1).max()])
  if bad:print(k,i,len(bad),counts,rest[t[bad[0][0],0]].round(2),flush=True)
 with (out/'data'/(k+'-test.csv')).open('w',newline='') as f:
  c=csv.writer(f);c.writerow('id frame angle lengthError crossings distal pelvisHand middle shoulder face bridges lidMax globeMin floor soleDelta maxChange'.split());c.writerows(rows)
for k in sys.argv[sys.argv.index('--')+1:]:inspect(k)
