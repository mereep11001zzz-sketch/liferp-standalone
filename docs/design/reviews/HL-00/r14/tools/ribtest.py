from torso import *
from motion import *
from concurrent.futures import ProcessPoolExecutor
par={'plain':{},'sizeS':{'bust':-.83},'sizeL':{'bust':.79},'strong':{'upper':.98},'plus':{'fat':1.65},'belt':{'dist':1.},'wide':{'span':23,'depth':13,'rib':15}}
def worker(key):
 p=w/key;p.mkdir(exist_ok=True)
 r=chest(key[0],**par[key[1:]])
 v,t=generate(r,'chest',3.4)
 np.savez(p/'1.npz',v=v,t=t)
 if key.endswith(('plain','sizeL','sizeS')):
  attach(v,t,r)
  for f in [90,116]:
   angle=next(a for a in read(Path(os.environ['HL12'])/'data'/key[0]/'kinematics.json') if a['frame']==f)
   np.savez(p/(str(f)+'.npz'),v=raise2(v,r,angle['armL'],angle['plane']),t=t)
 print(key,len(v),flush=True)
if __name__=='__main__':
 with ProcessPoolExecutor(3) as pool:list(pool.map(worker,sys.argv[1:]))
