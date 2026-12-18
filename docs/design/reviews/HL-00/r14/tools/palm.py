from kinetics import *
from scipy.optimize import brentq
class Palm:
 def __init__(self,r,s):
  self.s=s;self.tag='.L' if s==1 else '.R';self.base=r.j['wrist'+self.tag];self.scale=(.924 if r.f else 1.)
  self.factor=np.array([s,1,1])*self.scale
  self.sel=(r.v[:,0]*s>211)&(r.v[:,2]<self.base[2]+100)
  p=(r.v[self.sel]-self.base)/self.factor;self.p=p
  x,y,z=p.T
  self.thumb=S(-y,16,46)*S(-x,2,23)*S(-z,25,73)
  self.thumb[-y>47]=np.maximum(self.thumb[-y>47],S(-x[-y>47],12,26))
  self.thumb*=1-S(-z,96,116)*S(y,-56,-44)
  self.finger=np.argmin(abs(y[:,None]-np.array([-33,-10,13,34])),axis=1)
  self.D=np.interp(y,[-33,-10,13,34],[94,99,95,87])
  ids=np.full(len(r.v),-1,'i');ids[self.sel]=np.arange(len(p));tri=ids[r.t];self.t=tri[(tri>=0).all(1)]
  self.index=(self.finger==0)&(self.thumb<.2)&(-z>122)
  self.tip=self.thumb>.92
  self.wrap=(self.thumb<.1)&(-z>112)
 def world(self,q):return self.base+q*self.factor
 def local(self,amount,tw=0,kind='wrap',spread=0):
  p=self.p;x,y,z=p.T
  q=p.copy()
  d=-z-self.D
  gain=1-self.thumb
  u=np.arange(-27,110,.125)
  j=1.05*S(u,-23,21)+1.02*S(u,18,47)+.72*S(u,42,71)
  angle=amount*j
  X=5-.125*np.cumsum(np.sin(angle));Z=-27+.125*(np.cumsum(np.cos(angle))-1)
  a=np.interp(d,u,angle)
  mask=S(d,-27,-23)*(1-S(self.thumb,.12,.63))
  if kind=='pinch':mask*=S(-y,14+6*S(-z,98,126),32-8*S(-z,98,126))
  q[:,0]+=mask*(np.interp(d,u,X)+(x-5)*np.cos(a)-x)
  q[:,2]+=mask*(-self.D-np.interp(d,u,Z)-(x-5)*np.sin(a)-z)
  q[:,1]+=spread*S(d,-8,67)*y*.49*(1-self.thumb)
  if tw:
   # Oppose from the thumb carpometacarpal joint. The palm and web share the turn.
   axis=vec(.92,.04,-.36) if kind=='pinch' else vec(.18,.86,-.41)
   # The intermetacarpal web moves less than the distal pad.
   # Spread first-ray contact over the thenar without a cut across y=-47.
   shaft=S(-y,16,46)*S(-x,2,23)*S(-z,25,73)
   capture=S(-y,40,57)*S(-x,12,26)
   ray=(shaft+(1-shaft)*capture)*(1-S(-z,96,116)*S(y,-56,-44))
   gain=ray if kind=='pinch' else self.thumb*(1-.49*S(z,-107,-70))
   q+=turn(p,vec(-10,-21,-47),unit(axis)*tw,gain)-p
  return q
 def gap(self,q,part,point,R,cyl=False):
  rel=q-point
  d=np.linalg.norm(rel[:,[0,2]],axis=1)-R if cyl else np.linalg.norm(rel,axis=1)-R
  if cyl:d=np.maximum(d,np.abs(rel[:,1])-42)
  if isinstance(part,slice):return d.min()
  threshold=d[part].min()
  if threshold>3 or threshold<-3:return threshold
  sel=part&(d<threshold+1.8)
  triangles=self.t[sel[self.t].any(1)&part[self.t].all(1)]
  if not len(triangles):return threshold
  u,v=np.triu_indices(14);v=v-u
  basis=np.stack([u,v,13-u-v],1)/13.
  aa=(basis@rel[triangles]).reshape(-1,3)
  if cyl:
   d=np.maximum(np.linalg.norm(aa[:,[0,2]],axis=1)-R,np.abs(aa[:,1])-42)
  else:d=np.linalg.norm(aa,axis=1)-R
  return min(d.min(),threshold)
 def place(self,v,q):
  v[self.sel]=self.world(q)
def test(s):
 r=getbody(s);p=Palm(r,1)
 for k,pt,radius in [('pinch',[-38,-45,-125],7.5),('wrap',[-40,0,-95],17)]:
  cyl=k=='wrap';ix=p.wrap if cyl else p.index
  for a in (0,.25,.5,.75,1.,1.18):
   q=p.local(a,a,k)
   print(s,k,a,'gap',*[round(p.gap(q,I,pt,radius,cyl),2) for I in [ix,p.tip,slice(None)]])
if __name__=='__main__':
 test('Mbase')
