from build import *
from concurrent.futures import ProcessPoolExecutor
faceframes=list(range(150,227,2))
extra={k+i:(f,float(smooth(i/9))) for k,f in [(80,90),(106,116),(410,420),(482,492),(534,544)] for i in range(1,9)}
# Compare arm directions independently. The recording at 90 and 116 is always the measured reference input.
def buildone(item):
 s,i=item
 if i in extra:
  f,x=extra[i];r=make(s,f,amount=x);r.frame=i
 elif i in faceframes:
  r=Body(s,i);head(r)
  # A local motion cache, assembled with unchanged rest solids by the .blend writer.
 else:r=make(s,i)
 r.save(s);return s,i
def frames():
 return sorted([1,90,116,420,492,544]+list(extra)+faceframes)
if __name__=='__main__':
 with ProcessPoolExecutor(max_workers=3) as pool:
  for name in pool.map(buildone,[(s,i) for i in frames() for s in 'MF' if 'refresh' in sys.argv or not (w/s/(str(i)+'.npz')).exists()]):print(*name,flush=True)
