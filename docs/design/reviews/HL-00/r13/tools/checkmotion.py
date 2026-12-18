import bpy,os,sys,csv,json,numpy as np
from pathlib import Path
from mathutils.bvhtree import BVHTree
w=Path(os.environ['HLW']);out=Path(os.environ['HL13'])
def make(v,t):return BVHTree.FromPolygons(v.tolist(),t,all_triangles=True)
def run(k):
 d=w/k;t=np.load(d/'228000.npz')['t'].tolist()
 commands=json.loads((d/'commands.json').read_text());rows=[]
 last=None;lf=None;extras={}
 for name,a in commands.items():
  if os.environ.get('HIGH') and a['kind']!='reach':continue
  if os.environ.get('FACIAL') and a['kind']!='face':continue
  f=int(name);p=np.load(d/'motion'/(name+'.npy'));file=d/'props'/(name+'.npz')
  ext=dict(np.load(file)) if file.exists() else {}
  sub=[1.]
  if lf and f-lf==2 and (f in (85,89,99,115,117,145,160,176,188,190,214,216,246,248,250,260,274,276,278,284,306,308,316,318,338,340,342,348,350,376,380,388,392,420,422,444,468,492,494,538,548,554,596,658,670,678,764,766,776,798) or a['kind']=='sit' and a['local'] in (22,24,26,28,44,46,48,50,52)):
   sub=[.25,.5,.75,1.]
  for g in sub:
   q=p if g==1 else last+(p-last)*g
   b=make(q,t)
   hits=[(i,j) for i,j in b.overlap(b) if i<j and set(t[i]).isdisjoint(t[j])]
   other={};who=[]
   for i in range(1,5):
    n='v'+str(i)
    if n not in ext:continue
    u=ext[n].copy()
    if g<1 and n in extras and extras[n].shape==u.shape:u=extras[n]*(1-g)+g*u
    if a['kind']=='sit':u[:,2]-=.20
    pairs=b.overlap(make(u,ext['t'+str(i)].tolist()))
    other[i]=len(pairs)
    if pairs:who.append(q[t[pairs[0][0]][0]].round(1).tolist())
   if hits:who.append(q[t[hits[0][0]][0]].round(1).tolist())
   row=[f-2*(1-g),a['kind'],len(hits),sum(other.values()),who]
   if hits or row[3]:print(k,row,flush=True)
   rows.append(row)
  last=p;lf=f;extras=ext
  if len(rows)%40<3:print('checked',k,f,flush=True)
 with (out/'data'/(k+('-high.csv' if os.environ.get('HIGH') else '-lip.csv' if os.environ.get('FACIAL') else '-contact.csv'))).open('w',newline='') as h:
  wr=csv.writer(h);wr.writerow(['frame','kind','self','external','first']);wr.writerows(rows)
 print('checked',k,len(rows),'failed',sum(bool(a[2]+a[3]) for a in rows))
if __name__=='__main__':
 for k in sys.argv[sys.argv.index('--')+1:]:run(k)
