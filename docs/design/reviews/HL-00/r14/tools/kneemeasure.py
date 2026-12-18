from field import *
import csv
rows=[]
for sex,items in read(out/'knee'/'measurements.json').items():
 def metric(a):
  p=a['anchors']
  lengths=[np.linalg.norm(np.subtract(p[q+s],p[t+s])) for s in ['.L','.R'] for q,t in [('hip','knee'),('knee','ankle')]]
  return np.array(lengths),np.array(list(p.values()))
 ref,span=metric(items[0])
 for item in items:
  l,x=metric(item)
  d=w/item['id'];z=np.load(d/'1.npz');v=z['v']
  seat=np.load(d/'544.npz')['v']
  floor=v[:,2]<.5
  touch=(seat[:,1]>=80)&(seat[:,1]<=510)&(abs(seat[:,0])<=270)&(v[:,2]>item['anchors']['hip.L'][2]-308)
  row=dict(key=item['id'],perimeter=item['perimeter'],width=item['width'],depth=item['depth'],maxJointMotion=float(np.max(np.linalg.norm(x-span,axis=1))),boneChange=float(np.max(abs(ref-l))),seatMin=float(seat[touch,2].min()-405),floorMin=float(seat[:,2].min()),soleShift=float(np.linalg.norm((seat-v)[floor,:2],axis=1).max()),front544=item['544']['front'],back544=item['544']['back'])
  rows.append(row)
with (out/'knee'/'readings.csv').open('w',newline='') as f:
 wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
