from takes import *
def quick(k):
 r=getbody(k,bind=True)
 j=r.j
 for f,a in track(r):
  if f not in [1,90,116,158,174,188,208,214,248,276,308,340,420,444,468,492,544,768]:continue
  if f==544:r.state=Dynamics(r)
  try:p,e,b,_,_=pose(r,a)
  except Exception as err:
   print(k,f,err,flush=True);continue
  np.savez(w/k/f'p{f}.npz',v=p,t=r.t,**e);print(k,f,*(str(t)+':%.3f'%b[t] for t in b if t in ['minPad','gap','target','feet','drift','sole']),flush=True)
if __name__=='__main__':
 for k in sys.argv[1:]:quick(k)
