from anatomy import *
import csv,shutil
from scipy.sparse import coo_matrix,diags
def repeat(k,mode):
 path=base/('data/'+k+'-test.csv')
 if not path.exists():return
 failures=list(csv.DictReader(path.open()))
 if not any(int(row['shoulder']) for row in failures):return
 shutil.copyfile(path,base/('history/'+k+'-fold'+mode+'.csv'))
 d=work/k;g=np.load(d/'skin.npz');v=g['v'];t=g['t']
 for i in [6,11]:shutil.copyfile(d/('poses/%03d.npz'%i),d/('trial'+mode+str(i)+'.npz'))
 if mode=='1':
  shutil.copyfile(d/'bind.npz',d/'raw.npz')
  r=load(k);inputs=dict(np.load(d/'bind.npz'));ix=inputs['indices'];w=inputs['weights'];x,y,z=v.T
  full=np.zeros((len(v),int(ix.max()+1)));np.put_along_axis(full,ix,w,axis=1)
  a,b=t.ravel(),np.roll(t,1,1).ravel();q=1/np.maximum(.35,length(v[a]-v[b]))
  mask=S(abs(x),r.sp-97,r.sp-37)*S(abs(x),r.sp+131,r.sp+60)*S(r.J-z,4,53)*S(r.J-z,207,152)
  area=np.where(mask>0)[0];mask=mask[area,None]
  B=coo_matrix((q,(a,b)),shape=(len(v),len(v))).tocsr()[area];B=diags(1/B.sum(1).A1)@B
  for _ in range(14):full[area]+=mask*.70*(B@full-full[area])
  ix=np.argsort(full,axis=1)[:,-5:];w=np.take_along_axis(full,ix,axis=1)
  inputs.update(indices=ix.astype('i'),weights=(w/w.sum(1,keepdims=True)).astype('f'));np.savez(d/'bind.npz',**inputs)
 elif mode=='2':
  from rig import bind
  bind(k,12)
 print(k,mode)
if __name__=='__main__':
 for k in sys.argv[2:]:repeat(k,sys.argv[1])
