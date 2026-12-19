from pathlib import Path
import csv
root=Path(__file__).resolve().parents[1]/'data'
def rows(p):
 with (root/(p+'.csv')).open() as fp:return list(csv.DictReader(fp))
body=[x for name in ('auditMz','auditFz') for x in rows(name) if float(x['frame'])<100]
allrows=sorted(body+rows('mouthFinal'),key=lambda x:(x['case'],float(x['frame'])))
assert len(set((r['case'],r['frame']) for r in allrows))==368
with (root/'motionFinal.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(allrows[0]));w.writeheader();w.writerows(allrows)
print(len(allrows),'maxima',dict((n,max(abs(float(r[n])) for r in allrows)) for n in ['eyesTeeth','self','soleDelta','minZ']))
