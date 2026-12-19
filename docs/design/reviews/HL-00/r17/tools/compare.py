from shoot import *
import csv
from scipy.spatial import ConvexHull
def plane(v,t,h,dim=2):
 x=v[:,dim]>h;t=t[x[t].any(1)&(~x[t]).any(1)]
 i=t.ravel();j=t[:,[1,2,0]].ravel();b=x[i]!=x[j];a=v[i[b]];d=v[j[b]]-a
 return (a+((h-a[:,dim])/d[:,dim])[:,None]*d).reshape(-1,2,3)
def series():
 rows=[];pairs={}
 for s in 'MF':
  k=s+'z';ref=load(work/k)
  for d in sorted(work.glob(k+'*')):
   if d.name.endswith(('zd','-copy')) or not (d/'portrait.npz').exists():continue
   r=load(d);x=np.load(d/'rest.npz');v=x['v'];t=x['t']
   H=.5*(r.h+r.j['knee.L'][2])
   sect=plane(v,t,H).reshape(-1,3);sect=sect[(sect[:,0]>0)&(sect[:,0]<219)]
   per=ConvexHull(sect[:,:2]).area
   info=json.loads((d/'result.json').read_text())
   joints={n:float(norm(j-ref.j[n])) for n,j in r.j.items() if n in ref.j and norm(j-ref.j[n])>.0001}
   rows.append([d.name,*[info[n] for n in ['height','duration','ref_cc','actual_cc']],H,per,len(joints),max(joints.values(),default=0)])
   pairs[d.name]=dict(inputs=r.c,changed=joints,points={n:r.j[n] for n in ['AC.L','shoulder.L','elbow.L','hip.L','knee.L','ankle.L','eye.L']})
  for grp,arr in dict(stature=['short','','tall','longleg'],mass=['build','','frame'],waist=['covered','low','lean'],leg=['fit','thigh',''],bust=['small','','large'],people=['','mix','build']).items():
   if not all((work/(k+a)/'portrait.npz').exists() for a in arr):continue
   for y in [0,90]:
    add(s+'-'+grp+str(y),[(k+a,'portrait',y) for a in arr],907,1940,930,463)
    if grp=='waist':add(s+'-abs'+str(y),[(k+a,'portrait',y) for a in arr],496,525,ref.h+170,519)
   if grp=='bust':
    for y in [0,40,90]:add(s+'-chest'+str(y),[(k+a,'portrait',y) for a in arr],610,504,ref.joint-107,548)
 with (out/'data/compare.csv').open('w',newline='') as f:
  w=csv.writer(f);w.writerow('case stature buildSeconds depotReferenceCC depotResultCC cutZ convexTape movedJoints largestDelta'.split());w.writerows(rows)
 write(out/'data/presets.json',pairs)
 save('compare')
if __name__=='__main__':series()
