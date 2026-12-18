from kneetest import *
def toe(s):
 from whole import grids
 r=shinbody(s,{})
 r.j['eye.L']=[0,0,(1593 if s=='M' else 1503)]
 x,y,z=grids(r,'adult',3.8)
 f=Field([x,y,z[z<186]])
 for q in r.items.values():
  if q['v'][:,:,2].min()<225:f.sample(q)
 tension(f,r)
 for i,h in enumerate(f.coords[-1]):
  if h>4:break
  np.maximum(f.d[i],-h,out=f.d[i])
 f.d[-1]=1
 v,t=f.extract()
 print(s,len(v)-.5*len(t))
 np.savez(w/f'{s}sole.npz',v=v,t=t)
if __name__=='__main__':
 jobs=[]
 for s in 'MF':
  toe(s)
  for angle in [0,31,88]:
   jobs.append([str(w/(s+'view'+str(angle))),[['.',s+'sole',angle,0,-86,74,51]],483,320,465])
 write(w/'soles.json',jobs)
