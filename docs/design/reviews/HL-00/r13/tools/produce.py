from torso import *
def build(k,step,part='chest',**params):
 t=time.perf_counter()
 if part=='chest':r=chest(k[0],**params)
 else:
  from whole import body
  r=body(k[0],**params)
 folder=w/k;r.save(folder)
 r=load(folder);v,f=generate(r,part,step)
 np.savez(folder/'outer.npz',v=v,t=f)
 print(k,len(v),len(f),v.min(0),v.max(0),round(time.perf_counter()-t,3),flush=True)
if __name__=='__main__':
 for k in sys.argv[3:]:build(k,float(sys.argv[1]),sys.argv[2])
