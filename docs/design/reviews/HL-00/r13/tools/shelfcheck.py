from reach import *
import csv
for k in ['Mbase','Fbase']:
 r=getbody(k,bind=True)
 replay=[]
 for frame,a in read(w/k/'commands.json').items():
  if a['kind']!='reach':continue
  q,o,data=reach(r,a['amount'])
  path=w/k/'motion'/(frame+'.npy')
  before=np.load(path);mask=(r.v[:,2]<r.j['root'][2]+100)&~r.hands
  report=dict(frame=frame,pre=np.linalg.norm((before-r.v)[mask],axis=1).max(),post=np.linalg.norm((q-r.v)[mask],axis=1).max(),gap=data['gap'])
  assert report['post']<.05,report
  np.save(path,q)
  replay.append(report)
 with (out/'data'/(k+'-reach.csv')).open('w',newline='') as fp:
  writer=csv.DictWriter(fp,fieldnames=list(report));writer.writeheader();writer.writerows(replay)
 print(replay[13])
