"""Remove numerically unstable sliver edges at the lateral cheek, preserving keys by index."""
from field import *
def cheek(v,t):
 n=np.roll(t,1,1)
 lengths=np.linalg.norm(v[t]-v[n],axis=2)
 thin=(lengths.max(1)/np.maximum(lengths.min(1),1e-9)>270)
 zone=(np.abs(v[t,0]).min(1)>50)&(v[t,1].max(1)<-20)&(v[t,2].min(1)>v[:,2].max()-225)
 i,j=np.where((thin&zone)[:,None]&(lengths<.015))
 index=np.arange(len(v))
 for a,b in zip(t[i,j],n[i,j]):
  a,b=index[a],index[b]
  index[index==max(a,b)]=min(a,b)
 u=index[t];f=u[np.all(u!=np.roll(u,1,1),axis=1)]
 keep=np.unique(f)
 assert len(t)-len(f)==2*(len(v)-len(keep))
 return keep,np.searchsorted(keep,f).astype('i')
if __name__=='__main__':
 for key in sys.argv[2:]:
  d=w/key
  f=d/'228000.npz'
  z=dict(np.load(f));v,t=z['v'],z['t']
  ix,tri=cheek(v,t)
  if len(ix)<len(v):
   print(key,'sliver edges',len(v)-len(ix),flush=True)
   if sys.argv[1]=='apply':
    f.rename(d/'pre-cheek.npz')
    np.savez(f,v=v[ix],t=tri)
    for g in (d/'motion').glob('*.npy'):
     p=np.load(g);np.save(g,p[ix])
