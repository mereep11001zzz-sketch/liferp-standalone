"""Topological boundaries of eyelids and vermilion anchored on the orbits / dental arch."""
from forms import *
import trimesh
def mask(k):
 d=work/k;r=load(d);g=np.load(d/'base.npz');v,t=g['v'],g['t'][:,::-1]
 H=r.eye;f=r.f;X,Y,H=r.j['eye.L'];parts={}
 def ring(name,cx,cz,rx,rz,rx0,lip):
  nonlocal v,t
  x,y,z=v.T;R=np.hypot((x-cx)/rx,(z-cz)/rz)
  remove=(R<1)&(y<-49)
  kept=t[~remove[t].any(1)]
  edges=np.stack([kept.ravel(),np.roll(kept,-1,axis=1).ravel()],axis=1)
  # Only one exterior loop is open per patch. Exclude previously inset rims.
  edges=edges[(R[edges].max(1)<1.68)&(y[edges].max(1)<-47)]
  _,i,n=np.unique(np.sort(edges,axis=1),axis=0,return_index=True,return_counts=True)
  rim=edges[i[n==1]];boundary=dict(rim);q=[rim[0,0]]
  for _ in range(len(rim)):
   b=boundary[q[-1]]
   if b==q[0]:break
   q.append(b)
  assert len(q)==len(rim),(name,len(q),len(rim))
  q=np.array(q);uv=v[q][:,[0,2]]-[cx,cz]
  angle=np.unwrap(np.arctan2(uv[:,1]/rz,uv[:,0]/rx))
  if angle[-1]<angle[0]:q=q[::-1];angle=angle[::-1]
  angles=np.arange(80)*np.pi/40
  start=np.argmin(abs(np.angle(np.exp(1j*angle))))
  q=np.roll(q,-start);ang=np.unwrap(np.roll(angle,-start));ang-=np.round(ang[0]/(2*np.pi))*np.pi*2
  from scipy.ndimage import gaussian_filter1d
  ang=gaussian_filter1d(ang-np.linspace(0,2*np.pi,len(ang),endpoint=False),1.15,mode='wrap')+np.linspace(0,2*np.pi,len(ang),endpoint=False)
  # Snap only the cut boundary, maintaining connection to the skin.
  v[q,0]=cx+rx*np.cos(ang);v[q,2]=cz+rz*np.sin(ang)
  rear=gaussian_filter1d(v[q,1],2.6,mode='wrap')
  v[q,1]=.5*rear+.5*v[q,1];base=np.interp(angles,ang,rear,period=2*np.pi)
  old=len(v);j=0;i=0;fan=[]
  while i<len(q) or j<80:
   if j==80 or (i<len(q) and (ang[i+1] if i<len(q)-1 else ang[0]+2*np.pi)<(j+1)*np.pi/40):
    fan.append([q[i%len(q)],q[(i+1)%len(q)],old+j%80]);i+=1
   else:fan.append([q[i%len(q)],old+(j+1)%80,old+j%80]);j+=1
  parts[name]=dict(center=[cx,cz],r=[rx,rz,rx0],offset=old,outer=base)
  z=patch(parts[name],Y,lip)
  t=np.vstack([kept,fan,grid(10,80)+old]).astype('i')
  v=np.vstack([v,z])
  select=np.zeros(len(v),bool);select[q]=1
  targets=t[select[t].any(1)]
  g=np.unique(targets);row=np.searchsorted(g,targets.ravel());col=targets[:,[1,2,0]].ravel()
  for _ in range(7):
   a=v[col];w=np.bincount(row)
   v[q]=.47*v[q]+.53*(np.stack([np.bincount(row,weights=x)/w for x in a.T],1)[np.searchsorted(g,q)])
 for s in [-1,1]:ring('eye'+str(s),s*X,H,19.22,12.9,12.65,False)
 ring('mouth',0,r.j['mouth'][2],29.4,11.4,21 if f else 24,True)
 # Preserve branch vertices and polygon order, weld no extra islands.
 use=np.unique(t);v=v[use];t=np.searchsorted(use,t)
 for u in parts.values():u['offset']=int(np.searchsorted(use,u['offset']))
 mesh=trimesh.Trimesh(v,t,process=False);assert mesh.is_winding_consistent
 t=np.array(mesh.faces,dtype='i')
 write(d/'boundaries.json',parts)
 np.savez(d/'rest.npz',v=v.astype('f'),t=t)
 return r,v,t,parts
def patch(p,Y,lip=False,blink=0,smile=0,jaw=0):
 cx,cz=p['center'];a,b,l=p['r'];base=np.array(p['outer']);sgn=np.sign(cx)
 u=np.arange(80)*np.pi/40;c=np.cos(u);s=np.sin(u);i=np.linspace(.1,1,10)[:,None];weight=S(i,0,1)
 x=c*(a*(1-i)+l*i);z=b*s
 if not lip:
  arch=abs(s)**1.42
  edge=sgn*c*.84+(-.62+smile*.36)*s*s+(1-blink)*arch*np.where(s>0,7.1,-1.82+smile*.88)+.013*s
  z=z*(1-i)+edge*i
  front=Y-np.sqrt(np.maximum(8.8,13.28**2-.91*x*x-.97*z*z))
  y=base*(1-weight)+front*weight-0.8*np.sin(i*np.pi)
  y+=S(np.hypot(x,z),14.4,11.6)*np.minimum(front-.17-y,0)
  y+=.25*G(i-.53,.12)*np.maximum(s,0)
 else:
  d=.67*G(abs(c)-.31,.18)-.24*G(c,.13)-.58*c*c
  z=z*(1-i)+i*(d+.025*s-jaw*abs(s)**.86*np.where(s>0,1.,11.2))
  y=base*(1-weight)+(-96+8*c*c)*weight-2.21*np.sin(i*np.pi)*abs(s)
  x+=2.8*smile*c*i;z+=smile*(5*c*c-1)*weight
  y+=jaw*weight*np.maximum(-s,0)*3.5
 return np.stack([cx+x,y,cz+z],-1).reshape(-1,3)
def extras(r,jaw=0):
 pieces=[];t=[];b=0
 for name,q in r.parts.items():
  if not(name.startswith('Globe') or q['layer']==5):continue
  u=q['v'];f=closed(*u.shape[:2]);x=u.reshape(-1,3)
  if name.startswith(('Lower','Tongue')):x=r.j['jaw']+Rot.from_rotvec([jaw*.171,0,0]).apply(x-r.j['jaw'])
  pieces.append(x);t.append(f+b);b+=len(x)
 return dict(v1=np.vstack(pieces),t1=np.vstack(t))
if __name__=='__main__':
 for k in sys.argv[1:]:
  r,v,t,p=mask(k);np.savez(work/k/'portrait.npz',v=v,t=t,**extras(r))
