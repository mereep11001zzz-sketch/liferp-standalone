from structure import *
from timeline import frames
import csv,hashlib
def norm(x):return float(np.linalg.norm(x))
rows=[]
for s in 'MF':
 rest,m=read(s);A={k:np.array(v) for k,v in m['anchors'].items()}
 for f in frames():
  d,z=read(s,f)
  for q in ['.L','.R']:
   def centroid(n):return d[n+q][1].mean(0)
   def travel(n):return norm((d[n+q][1]-rest[n+q][1]).mean(0))
   line=[s,f,q]
   if 'shoulder'+q in z['trace']:
    t=z['trace'];a,b,c,D,E,H,tip,u=t['shoulder'+q];a,b,c,D,E,H,tip=np.array([a,b,c,D,E,H,tip])
    h,k,l,pat,flex=t['leg'+q];h,k,l,pat=np.array([h,k,l,pat])
    line.extend([norm(b-a),norm(c-b),norm(E-D),norm(H-E),norm(k-h),norm(l-k),np.rad2deg(flex),norm(pat-k),min(float(d[n][1][:,2].min()) for n in d if n.startswith(('Heel cushion','Toe pad')))])
   else:line+=['']*9
   line.extend([travel(n) for n in ['Globe','Malar fat','Lower tarsal support','Mandible','Dental arch 1','Dental arch 0','Lower vermilion','Zygomaticus']])
   rows.append(line)
with open(out/'data'/'markers.csv','w',newline='') as fp:
 wr=csv.writer(fp);wr.writerow(['s','frame','side','arm','fore','clavicle','ACoffset','femur','tibia','kneeBend_deg','patellarR','padZ','globe','malar','lowerLid','mandible','lowerTeeth','upperTeeth','lowerLip','zygomaticus']);wr.writerows(rows)
for s in 'MF':
 a=np.array([[float(n) for n in line[3:12]] for line in rows if line[0]==s and line[3]!=''])
 print(s,'range',np.ptp(a,axis=0).round(4),'min',a.min(0).round(4))
for s in 'MF':
 for tier in (2,4):
  cache=np.load(out/'exports'/(s+'eye'+str(tier)+'.npz'))
  assert set(cache.files)=={'frames','triangles','positions'}
  print(s,tier,cache['positions'].shape,cache['triangles'].shape)
  assert np.array_equal(cache['positions'][0],cache['positions'][-1])
