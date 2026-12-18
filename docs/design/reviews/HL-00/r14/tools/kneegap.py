"""Sagittal line probes through the actual posed triangles. Positive Y along posterior bisector."""
from kneetest import *
from motion import align
def gap(v,t,y0):
 x,y,z=v.T;y=y-y0
 it=(x[t].min(1)<=0)&(x[t].max(1)>=0)&(y[t].min(1)<=0)&(y[t].max(1)>=0)
 q=t[it]
 ax=np.stack([x[q],y[q],np.ones_like(y[q])],1)
 inv=np.linalg.inv(ax)
 weights=inv[:,:,2]
 inside=(weights>=-1e-6).all(1)
 cuts=np.sort((weights*z[q]).sum(1)[inside])
 assert len(cuts)>=4
 a=cuts[cuts<0].max();b=cuts[cuts>0].min()
 return dict(back_shank=float(a),back_thigh=float(b),gap=float(b-a))
def test(s):
 r=shinbody(s,{});r.j={k:np.array(q) for k,q in r.j.items()}
 sid=s+'final';base=np.load(w/sid/'1.npz')
 r.v=base['v'];r.t=base['t'];r.hands=np.zeros(len(r.v),bool);r.control=np.zeros(len(r.v))
 _,b=kinetics.support(r,'sit',1.,7)
 h,d,c=b['1'];H,D,C=[r.j[j+'.L'] for j in ('hip','knee','ankle')]
 M=Rotation.from_rotvec(.5*(align(D-H,d-h)+align(C-D,c-d))).inv()
 rows={}
 for x in ['old544','544']:
  q=np.load(w/sid/(x+'.npz'))['v'];u=M.apply(q-d)
  rows[x]={y:gap(u,r.t,y) for y in (84,90,96)}
 print(s,rows['old544'][90]['gap'],rows['544'][90]['gap'])
 return rows
if __name__=='__main__':
 write(out/'knee'/'gap.json',{s:test(s) for s in 'MF'})
 jobs=[]
 for s in 'MF':
  sid=s+'final'
  for light in [0,2.1]:
   jobs.append([str(out/'knee'/(s+'oblique'+str(int(light)))),[[sid,n,58,0,-160,425,0] for n in ['old544','544']],510,498,500,light])
  jobs.append([str(out/'knee'/(s+'sole')),[[sid,1,a,0,-71,59,y] for a,y in [(0,74),(65,0),(0,-68)]],458,310,422])
 write(w/'side.json',jobs)
