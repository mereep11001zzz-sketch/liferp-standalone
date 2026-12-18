from field import *
import fast_simplification as fast
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
def main(k):
 folder=w/k;d=np.load(folder/'outer.npz');v,t=d['v'],d['t']
 edges=coo_matrix((np.ones(len(t)),(t[:,0],t[:,1])),shape=(len(v),len(v)))+coo_matrix((np.ones(len(t)),(t[:,1],t[:,2])),shape=(len(v),len(v)))
 n,x=connected_components(edges,directed=False);ids=np.bincount(x).argsort()[::-1]
 print(k,n,len(v),len(t),len(v)-len(t)/2,flush=True)
 for id in ids[:8]:
  q=v[x==id]
  print(len(q),q.min(0).round(1),q.max(0).round(1),flush=True)
 sel=x[t[:,0]]==ids[0]
 print('components',np.bincount(x).max(),sel.sum())
 for count in (228000,39800,9800):
  a,b=fast.simplify(v,t[sel],target_count=count)
  print('decim',len(a),len(b),len(a)-len(b)/2,a.min(0),flush=True)
  np.savez(folder/str(count),v=a.astype('f'),t=b.astype('i'))
if __name__=='__main__':
 for k in sys.argv[1:]:main(k)
