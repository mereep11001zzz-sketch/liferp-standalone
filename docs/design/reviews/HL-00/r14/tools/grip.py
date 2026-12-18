from palm import *
import trimesh as tr
def first(fn):
 u=0
 for i in np.linspace(.01,1.2,44):
  if fn(i)<0:return brentq(fn,u,i)
  u=i
 raise ValueError('No pad contact')
def setup(r,side,kind):
 if not hasattr(r,'grips'):r.grips={}
 k=(side,kind)
 if k in r.grips:return r.grips[k]
 p=Palm(r,side)
 ball=kind=='pinch';ix=p.index if ball else p.wrap
 radius=7 if ball else (17 if kind=='rod' else 19)
 D=radius/p.scale
 pt=np.array([-38.,-45.,-125.]) if ball else np.array([-49.,9.,-87.5])
 target=.26/p.scale
 a=first(lambda a:p.gap(p.local(a,0,kind),ix,pt,D,not ball)-target)
 t=first(lambda t:p.gap(p.local(a,t,kind),~ix,pt,D,not ball)-target)
 if ball:g=tr.creation.icosphere(subdivisions=3,radius=D)
 else:
  g=tr.creation.cylinder(radius=D,height=84,sections=80)
  g.apply_transform(tr.transformations.rotation_matrix(np.pi/2,[1,0,0]))
 if ball:
  a=first(lambda a:p.gap(p.local(a,t,kind),ix,pt,D,False)-target)
 else:
  a=[first(lambda j:p.gap(p.local(j,t,kind),ix&(p.finger==i),pt,D,True)-target) for i in range(4)]
 r.grips[k]=p,a,t,g,pt
 return p,a,t,g,pt
def gesture(r,kind,amount,spread=0,travel=0):
 v=r.v.copy();parts=[];faces=[];N=0;log=[]
 for s in [1,-1]:
  if kind in ('free','fist'):
   p=Palm(r,s);q=p.local(amount*1.04,amount*.24,spread=spread);p.place(v,q);continue
  p,a,t,g,pt=setup(r,s,kind)
  if kind=='pinch':q=p.local(amount*a,amount*t,kind)
  else:
   q=p.local(amount*min(a),amount*t,kind)
   for i,j in enumerate(a):
    c=p.local(amount*j,amount*t,kind)
    q+=((p.finger==i)*S(-p.p[:,2],103,115))[:,None]*(c-p.local(amount*min(a),amount*t,kind))
  p.place(v,q)
  axis=p.world(pt)
  u=p.world(np.array(g.vertices)+pt)
  if travel:
   a0=r.j['elbow'+p.tag]
   mask=(s*r.v[:,0]>187)&(r.v[:,2]<a0[2]+88)
   wt=S(a0[2]-r.v[mask,2],-55,85)*S(s*r.v[mask,0],196,231)
   rv=vec(-.22*travel,0,0)
   v[mask]=turn(v[mask],a0,rv,wt)
   u=rot(u-a0,rv)+a0
   axis=rot(axis-a0,rv)+a0
  parts.append(u);faces.append(np.array(g.faces)[:,::s]+N);N+=len(u)
  ix=p.index if kind=='pinch' else p.wrap
  gaps=[p.scale*p.gap(q,mask,pt,(7 if kind=='pinch' else 17 if kind=='rod' else 19)/p.scale,kind!='pinch') for mask in (ix,~ix,p.tip)]
  log.append(dict(side=s,angle=a,thumb=t,point=axis,gap=gaps))
 return v,(np.vstack(parts),np.vstack(faces)) if N else None,log
if __name__=='__main__':
 for n in sys.argv[1:]:
  r=getbody(n)
  for kind in ['pinch','rod','thick','fist']:
   try:
    v,o,m=gesture(r,kind,1);save(r,kind,v,o);print(n,kind,m[:1])
   except ValueError as exc:print('MISS',n,kind,exc)
