from facemotion import *
import shutil
for label in sys.argv[2:]:
 k=label[0];d=w/label;fn=w/(k+sys.argv[1]);fn.mkdir(exist_ok=True)
 r=Model(k);face(r);src=np.load(d/'0.npz')
 r.v=src['v'];r.t=src['t']
 for i,(smile,jaw,blink) in enumerate([(0,0,0),(1,0,0),(0,1,0),(0,0,1),(.5,0,0),(0,.5,0),(0,0,.5),(1,.7,0),(1,0,1),(.53,.31,.8)]):
  p=expression(r,smile,jaw,blink);a,b=oral(r,jaw)
  np.savez(fn/f'{i}.npz',v=p,t=r.t,v4=a,t4=b)
