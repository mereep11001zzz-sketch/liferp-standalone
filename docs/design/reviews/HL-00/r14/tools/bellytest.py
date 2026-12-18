from field import *
from scipy.spatial import cKDTree
for key in sys.argv[1:]:
 d=w/key;src=load(d/'clean');g=load(d/'belly')
 assert src.j==g.j
 touched=[k for k in src.items if not np.array_equal(src.items[k]['v'],g.items[k]['v'])]
 assert touched==['Pectoralis.L']
 v=np.load(d/'outer.npz')['v'];x,y,z=v.T;J=g.j['ac.L'][2]
 p,t=generate(g,'adult',3.8)
 D=cKDTree(p).query(v)[0]
 results=dict(parts=touched,points=len(p),far=float(D[(x<-42)|(z<J-322)|(z>J+98)].max()),target=float(D[(x>20)&(x<155)&(y<-60)&(abs(z-J+105)<112)].max()))
 np.savez(d/'belly.npz',v=p,t=t)
 print(key,results,flush=True);write(out/'data'/(key+'-belly.json'),results)
