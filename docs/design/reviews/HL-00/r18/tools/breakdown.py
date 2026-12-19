import csv,json
from pathlib import Path
D=Path(__file__).resolve().parents[1]/'data'
def table(p):return list(csv.DictReader(p.open()))
def axis(v,q):return [float(r[q]) for r in v]
summary={}
for p in D.glob('*-test.csv'):
 n=p.stem.split('-')[0];rows=table(p);eyes=[r for r in rows if int(r['frame'])in (83,93)]
 summary[n]=dict(n=len(rows),selfPairs=sum(axis(rows,'crossings')),maxBoneMM=max(axis(rows,'lengthError')),bridge=max(axis(rows,'bridges')),closedGap=max(axis(eyes,'lidMax')),globeClearance=min(axis(rows,'globeMin')),angle=[float(r['angle'])for r in rows if int(r['frame'])in (6,11)],floorRange=[min(axis(rows,'floor')),max(axis(rows,'floor'))],peakSoleDuringSquat=max(axis([r for r in rows if 140<=int(r['frame'])<160],'soleDelta')))
 if len(n)==2:
  half=table(D/(n+'-half.csv'));anchors=table(D/(n+'-anchors.csv'))
  summary[n].update(halfPairs=sum(axis(half,'self')),halfFloor=[min(axis(half,'floor')),max(axis(half,'floor'))],maxAnchor=max(axis(anchors,'errorA')+axis(anchors,'errorB')))
for p in 'MzNear MzFar FzNear FzFar'.split():
 a=[r for r in table(D/'compact.csv') if r['name']==p]
 summary[p]={k:max(axis(a,k))for k in ('total','p95mm','peakmm','boneMax','soleDelta','selfPairs')}
for k,v in summary.items():
 a=[r for r in table(D/'grip.csv') if r['case']==k]
 if a:v['minSphere']=min(axis(a,'any'));v['maxHold']=max(float(r[d])for r in a if r['frame']=='68' for d in ['thumb','index','middle'])
(D/'summary.json').write_text(json.dumps(summary,indent=1,sort_keys=True))
