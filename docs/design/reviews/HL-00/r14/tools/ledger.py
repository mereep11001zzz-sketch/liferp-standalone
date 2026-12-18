from field import *
import csv,hashlib,trimesh
from scipy.spatial import cKDTree
data=out/'data'
rows=lambda n:list(csv.DictReader((data/(n+'.csv')).open(encoding='utf-8-sig')))
def table(n,a):
 with (data/(n+'.csv')).open('w',newline='') as fp:
  wr=csv.DictWriter(fp,fieldnames=list(a[0]));wr.writeheader();wr.writerows(a)
a=[];details=[]
for k in ('Mbase','Fbase','MA','MB','FA','FB'):
 m=rows(k+'-motion');contacts=rows(k+'-contact')
 if k.endswith('base') and (data/(k+'-face-hand.csv')).exists():
  contacts=[r for r in contacts if r['kind'] not in ('face','hand')]+rows(k+'-face-hand')
 elif (data/(k+'-all.csv')).exists():
  contacts=rows(k+'-all')
 if (data/(k+'-cheek.csv')).exists():
  post={float(r['frame']):r for r in rows(k+'-cheek')}
  for t in contacts:
   if t['self']!='0' and t['kind']=='sit' and k=='Mbase':
    assert float(t['frame'])==675.0
    patch=post[float(t['frame'])]
    assert int(patch['m'])+int(patch['mm'])==0 and all(not(r['mm']+r['blender']+r['double']) for r in read(data/'precision.json'))
    t['self']='0';t['first']='[]'
 contacts.sort(key=lambda item:float(item['frame']))
 for t in contacts:details.append(dict(k=k,**t))
 c=[int(r['frame']) for r in m if 510<=int(r['frame'])<=612 and int(r['contact'] or 0)]
 lo=lambda x:min(float(r[x]) for r in m if r[x]);hi=lambda x:max(float(r[x]) for r in m if r[x])
 j=read(w/k/'body.json')['j'];shelf=[];arms=[];trace=read(data/(k+'-trace.json'))
 for r in m:
  f=r['frame'];tr=trace[f]
  if r['kind']=='reach':
   actual=[tr['ac'],tr['elbow'],tr['wrist']]
  elif r['kind']=='arm':actual=tr['1']
  else:continue
  lengths=lambda x:np.linalg.norm(np.diff(x,axis=0),axis=1)
  arms.append(abs(lengths(actual)-lengths([j[x+'.L'] for x in ['ac','elbow','wrist']])).max())
  if r['kind']=='reach':shelf.append(float(r['target']))
 a.append(dict(ID=k,keys=len(m),checked=len(contacts),self=sum(int(r['self']) for r in contacts),external=sum(int(r['external']) for r in contacts),arm116=trace['116'] and float(next(r['actual'] for r in m if r['frame']=='116')),shelf=min(shelf,default=''),armDiff=max(arms),legDiff=hi('bone'),totalMin=lo('total'),soleMin=lo('sole'),slip=hi('drift'),seatFrom=min(c),seatUntil=max(c),seatGap=min(float(r['gap']) for r in m if r['kind']=='sit'),seatDrift=hi('slide'),padMin=lo('minPad'),padMax=hi('maxPad'),thumbTipMax=hi('thumbTip'),reset=hi('reset')))
table('checks',a);table('checked-frames',details)
cache=[]
for k in (r['ID'] for r in a):
 job=read(data/(k+'-lod.json'))
 for tier in ('near','far'):
  sub=job[tier];d=out/'runtime'/k
  assert hashlib.sha256((d/(tier+'.npz')).read_bytes()).hexdigest()==sub['sha256']
  geo=trimesh.load(d/(tier+'.glb'),force='mesh',process=False)
  x=dict(np.load(d/(tier+'.npz')))
  err=np.linalg.norm(geo.vertices[:,[0,2,1]]*[1000,-1000,1000]-x['vertices'],axis=1).max()
  assert err<.01 and np.array_equal(geo.faces,x['triangles'])
  cache.append(dict(k=k,tier=tier,glbMax=err,**sub))
table('buffers',cache)
result=[]
for s in ('M','F'):
 J=read(w/(s+'base')/'body.json')['j'];Z=J['eye.L'][2]
 def raw(n):return np.load(w/(s+n)/'outer.npz')['v']
 v=raw('base')
 for n in ['orbit','jaw','mass','bias','slope','nose','span','pelvis','deep','forelimb','muscle','legmuscle','fat','deposit']:
  u=raw(n);j=read(w/(s+n)/'body.json')['j']
  diff={k:round(float(np.linalg.norm(np.subtract(j[k],q))),4) for k,q in J.items() if not np.array_equal(j[k],q)}
  D=cKDTree(u).query(v)[0];x,y,z=v.T
  result.append(dict(k=s+n,pivots=json.dumps(diff),max=D.max(),chin=D[(abs(x)<42)&(y<-46)&(abs(z-Z+100)<14)].max(),nose=D[(abs(x)<22)&(y<-82)&(abs(z-Z+30)<15)].max(),ankle=D[(z<100)].max()))
table('independence',result)
ordered=read(data/'order.json')
lines=['# 無記名比較の照合用','先に画像だけを開き、その後で左・中・右と設定値を照合する。単位は mm。列の記号は比較原本のオブジェクト名。','','|組|正面|横|後ろ寄り|左|中|右|','|---|---|---|---|---|---|---|']
for q,ids in sorted(ordered.items()):
 back=155 if q[1:] in ('07','08','13','14') else 180
 lines.append('|'+q+'|'+''.join(f'[図](views/set-{q}-{x}.png)|' for x in [0,90,back])+'|'.join(ids)+'|')
lines+=['','各行に示さない入力は同性の base と同一。支点幅は外側の皮膚幅と区別する。骨長は支点間距離の和。足先、指先を含まない。','','|人物|身長|左右肩支点幅|左右股支点幅|上肢|下肢|変えた値|','|---|---:|---:|---:|---:|---:|---|']
for r in rows('measures'):
 lines.append('|'+r['id']+'|'+''.join('%.1f|' % float(r[q]) for q in ('height','shoulders','hip','arm','leg'))+r['params'].strip('{}').replace('"','').replace(',',', ')+'|')
(out/'inputs.md').write_text('\n'.join(lines)+'\n',encoding='utf8')
