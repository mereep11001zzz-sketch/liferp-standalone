from field import *
import csv
rows=[]
def check(k):
 d=out/'runtime'/k;J=read(w/k/'body.json')['j']
 b=read(w/k/'trace.json')
 for tier in ['near','far']:
  a=dict(np.load(d/(tier+'.npz')));t=a['triangles'].astype(int)
  v=a['vertices']
  for i,f in enumerate(np.load(d/'state.npz')['frames']):
   if f not in [276,308,340]:continue
   q=v+.05*a['delta'][i].astype('f')
   for hand in b[str(f)]:
    s=hand['side'];c=hand['point'];rad={276:7,308:17,340:19}[f]
    p=(v-np.array(J['wrist.L' if s>0 else 'wrist.R']))/([1,.924][k[0]=='F']*np.array([s,1,1]))
    finger=(p[:,2]<(-122 if f==276 else -112))&(p[:,1]>-46)
    local=q-c
    use=t[(np.linalg.norm(local[t],axis=2)<(28 if f==276 else 55)).all(1)]
    a0,a1=np.triu_indices(25);a1=a1-a0;W=np.stack([a0,a1,24-a0-a1],1)/24.
    r=W@local[use]
    dist=np.linalg.norm(r,axis=2)-rad if f==276 else np.maximum(np.linalg.norm(r[:,:,[0,2]],axis=2)-rad,abs(r[:,:,1])-42*(.924 if k[0]=='F' else 1))
    m=dist.min(1)
    ids=finger[use].sum(1)>=2
    rows.append(dict(k=k,tier=tier,f=f,side=s,gap=m.min(),finger=m[ids].min(initial=99),opposing=m[~ids].min(initial=99)))
for k in ['Mbase','Fbase','MA','MB','FA','FB']:check(k)
with (out/'data'/'lod-gap.csv').open('w',newline='') as file:
 wr=csv.DictWriter(file,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
for tier in ['near','far']:
 for key in ['gap','finger','opposing']:
  a=[r[key] for r in rows if r['tier']==tier];print(tier,key,min(a),max(a),sum(x>.35 for x in a))
