"""Matched internal inputs. No exterior call."""
from structure import *
from wall import abdomen,chest
from cranium import head
from extremities import legs
from display import stage,plate
from sections import section,table
import csv
samples={'U':dict(rectus=1.36,adipose=.24),'V':dict(rectus=1.36,adipose=2.3),'W':dict(rectus=1.36,adipose=2.3,redistribute=1),'Y':dict(rectus=.66,adipose=.24)}
def audit():
 jobs=[];stats=[];result={}
 for s in 'MF':
  for name,opt in samples.items():
   k=s+name;r=Body(s,**opt);abdomen(r);r.save(k)
   z,n,ref,actual=r.trace['abdomen']
   a=r.d['Subcutaneous trunk'][1].reshape(2,z,n,3)
   i=np.argmin(a[1,:,:,1]);pt=a[1].reshape(-1,3)[i]
   if name=='U':base=r
   same=[n for n,(l,v,t) in r.d.items() if not np.array_equal(v,base.d[n][1])]
   stats.append([k,opt,ref,actual,*pt,len(same),max(np.linalg.norm(v-base.j[n]) for n,v in r.j.items())])
   stage(k,1,5)
  table([[section(read(s+m)[0],2,r.h+d,[0,0],404,431) for m in 'UVWY'] for d in (65.5,190.4)],s+'-abdominal')
  for f in [1,90,116]:
   for name,opt in [('small',dict(bust=-.78)),('central',dict(bust=0)),('large',dict(bust=.8)),('local',dict(local=7))]:
    if s=='M':continue
    k=s+name;r=Body(s,f,**opt);chest(r);r.save(k)
    stage(k,f,5)
    p=r.d['Prepectoral fat.L'][1];result[k+str(f)]=dict(input=opt,front=p[p[:,1].argmin()],glandV=volume(*r.d['Glandular plate.L'][1:])/1000,localV=volume(*r.d['Prepectoral fat.L'][1:])/1000)
   if s=='F':
    for ang in [0,42,90]:
     jobs.append(plate('root%d-%d'%(f,ang),[(s+n,str(f)+'_5_all') for n in ['small','central','large','local']],558,436,r.J-106,ang,360))
  ids=[]
  for n,opt in [('orig',{}),('nose',dict(nose=3.4)),('eyes',dict(orbit=2)),('chin',dict(jaw=7)),('combo',dict(jaw=-4,nose=2,orbit=-1.4))]:
   k=s+n;r=Body(s,1,**opt);head(r);r.save(k);ids.append((k,stage(k,1,5)))
   if not opt:base=r
   diff={i:np.linalg.norm(v-base.d[i][1],axis=1).max().item() for i,(_,v,t) in r.d.items() if not np.array_equal(v,base.d[i][1])}
   result[k]=dict(input=opt,changed=diff,anchors=[i for i,v in r.j.items() if not np.array_equal(v,base.j[i])])
  jobs.append(plate(s+'-individual',ids,228,276,r.H,32,314))
  # sample the OUTER edge of the fat sheet at the midfemoral station and every compartment outside
  from scipy.spatial import ConvexHull
  def leg(k,T,F):
   r=Body(s,quad=T,thigh_fat=F);legs(r)
   b=r.j['knee.L'];z=(b[2]+r.h)/2+.01;points=[]
   for name,(_,v,t) in r.d.items():
    if not name.endswith('.L'):continue
    p=v[:,2]-z;t=t[(p[t].min(1)<0)&(p[t].max(1)>=0)]
    a=t.ravel();j=np.roll(t,1,axis=1).ravel();ix=(p[a]<0)!=(p[j]<0);a,j=a[ix],j[ix]
    points.append((v[a]+(v[j]-v[a])*(p[a]/(p[a]-p[j]))[:,None])[:,:2])
   length=ConvexHull(np.vstack(points)).area
   if k:r.save(k)
   return length
  target=leg(s+'bulk',1.33,4)
  lo=0;hi=35
  for _ in range(10):
   F=(lo+hi)/2
   if leg('',.86,F)>target:hi=F
   else:lo=F
  result[s+'thigh']=[target,leg(s+'cover',.86,F),F]
  for ang in (0,90):jobs.append(plate(s+'-thigh'+str(ang),[(k,stage(k,1,5)) for k in (s+'bulk',s+'cover')],455,686,r.h-204,ang,413))
  table([[section(read(s+n)[0],2,(r.h+r.j['knee.L'][2])/2+.01,[100,0],225,490) for n in ['bulk','cover']]],s+'-mass')
 with open(out/'data'/'wall.csv','w',newline='') as a:
  p=csv.writer(a);p.writerow(['case','inputs','ref_cc','actual_cc','x','y','z','changed_from_U','max_anchor_mm']);p.writerows(stats)
 (out/'data'/'separate.json').write_text(json.dumps(result,default=lambda a:a.tolist(),indent=1))
 (w/'var.json').write_text(json.dumps(jobs))
if __name__=='__main__':audit()
