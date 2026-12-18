from field import *
from scipy.spatial import cKDTree
def compare(folder,stage,step):
 r=load(folder);o=np.load(folder/'outer.npz');v,t=o['v'],o['t']
 stat={}
 for kind in ['clean','changed','return']:
  g=load(folder/kind)
  delta={k:float(abs(g.items[k]['v']-q['v']).max()) for k,q in r.items.items()}
  diff={k:d for k,d in delta.items() if d>.0001}
  print(kind,len(diff),list(diff.items())[:4],flush=True)
  assert g.j==r.j
  assert set(diff)==({'Pectoralis.L'} if kind=='changed' else set())
  u,tt=generate(g,stage,step)
  tree=cKDTree(u);D=tree.query(v)[0]
  J=r.j['ac.L'][2];affected=(v[:,0]>20)&(v[:,0]<155)&(v[:,1]<-60)&(abs(v[:,2]-J+105)<112)
  far=(v[:,0]<-42)|(v[:,2]<J-322)|(v[:,2]>J+98)
  stat[kind]=dict(parts=diff,points=len(u),surfaceMax=float(D.max()),target=float(D[affected].max()),far=float(D[far].max()),sameTopology=bool(np.array_equal(t,tt)))
  if kind=='changed':np.savez(folder/'edit.npz',v=u,t=tt)
  else:assert stat[kind]['surfaceMax']<.05
  print(stat[kind],flush=True)
 write(out/'data'/(stage+folder.name+'-edit.json'),stat)
if __name__=='__main__':compare(w/sys.argv[1],sys.argv[2],float(sys.argv[3]))
