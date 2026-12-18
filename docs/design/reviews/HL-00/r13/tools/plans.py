from produce import *
from concurrent.futures import ProcessPoolExecutor
spec={'base':{},'1':{},'0':{},'':{},'u':dict(upper=1.),'f':dict(fat=1.65),'d':dict(dist=1),'s':dict(bust=-.76),'l':dict(bust=.82)}
def run(arg):
 k,step,part,d=arg;build(k,step,part,**d)
if __name__=='__main__':
 with ProcessPoolExecutor(max_workers=4) as pool:
  for _ in pool.map(run,[(name,float(sys.argv[1]),sys.argv[2],spec[name[1:]]) for name in sys.argv[3:]]):pass
