from facemotion import *
import fast_simplification as ft
from scipy.spatial import cKDTree
dest=out/'face';dest.mkdir(exist_ok=True)
def one(k,opt,ver):
 r=Model(k[0],**opt);face(r);H=cfg(r)['H']
 folder=w/(k+ver);folder.mkdir(exist_ok=True)
 grid=Field([np.arange(-104,104,1.26),np.arange(-141,142,1.25),H+np.r_[np.arange(-145,-70,1.52),np.arange(-70,-53,.46),np.arange(-53,-13,1.26),np.arange(-13,13,.63),np.arange(13,147,2.)]])
 for a in r.items.values():grid.sample(a)
 facial_seams(grid,r)
 V,T=grid.extract()
 v,t=ft.simplify(V,T,target_count=62000)
 r.v=v.astype('f');r.t=t.astype('i')
 print(k,ver,len(V),len(T),len(v),len(t),flush=True)
 np.savez(folder/'full.npz',v=V,t=T)
 for i,(smile,jaw,blink) in enumerate([(0,0,0),(1,0,0),(0,1,0),(0,0,1),(.5,0,0),(0,.5,0),(0,0,.5),(1,.7,0),(1,0,1),(.53,.31,.8)]):
  p=expression(r,smile,jaw,blink);a,b=oral(r,jaw)
  np.savez(folder/f'{i}.npz',v=p,t=r.t,v4=a,t4=b)
 return r
if __name__=='__main__':
 for k in sys.argv[2:]:one(k,{},sys.argv[1])
