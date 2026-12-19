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
  parts[name]=dict(profile=r.profile,center=[cx,cz],r=[rx,rz,rx0],offset=old,outer=base)
  z=patch(parts[name],Y,lip)
  t=np.vstack([kept,fan,grid(10,80)+old]).astype('i')
  v=np.vstack([v,z])
  select=np.zeros(len(v),bool);select[q]=1
  targets=t[select[t].any(1)]
  g=np.unique(targets);row=np.searchsorted(g,targets.ravel());col=targets[:,[1,2,0]].ravel()
  for _ in range(7):
   a=v[col];w=np.bincount(row)
   v[q]=.47*v[q]+.53*(np.stack([np.bincount(row,weights=x)/w for x in a.T],1)[np.searchsorted(g,q)])
 for s in [-1,1]:ring('eye'+str(s),s*X,H,20.7,14.2,r.profile['span'],False)
 ring('mouth',0,r.j['mouth'][2],31.5,12.0,r.profile['half'],True)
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
  m=p['profile'];t=(1+c*sgn)*.5;d=np.linspace(0,1,7)
  line=np.interp(t,[0,1],m['canthi'])
  up=P(d,m['eyeU'])(t);low=P(d,m['eyeL'])(t)
  seam=.73*low+.27*up
  arch=abs(s)**1.42
  edge=line+blink*seam+(1-blink)*np.where(s>0,up,low)+smile*arch*(.58-.36*np.sign(s)*(1-blink))+.014*s
  z=z*(1-i)+edge*i
  # In the final phase both lids occupy a common chart. Its rim is parameterized by x, not the angle on the outer ring.
  d0=.5*(m['canthi'][0]+m['canthi'][1]);slope=(m['canthi'][1]-m['canthi'][0])*.5
  xcoord=x*sgn/l
  close=d0+slope*xcoord-.66*(1-xcoord*xcoord)+smile*.33*(1-xcoord*xcoord)
  joined=close+b*s*(1-i)+.018*np.tanh(21*s)
  z+=S(blink,0,.50)*S(i,.56,.88)*(d0+slope*xcoord-line*i)
  z+=S(blink,.35,1.)*S(i,.19,.78)*(joined-z)
  front=Y-np.sqrt(np.maximum(8.8,13.10**2-(.80-.08*S(blink,0,.5))*x*x-.96*z*z))-G(abs(c)-.97,.32)*(1.8-1.*c*sgn)
  y=base*(1-weight)+front*weight-0.8*np.sin(i*np.pi)
  y+=S(np.hypot(x,z),15.2,11.6)*np.minimum(front-.17-y,0)
  y+=.61*G(i-.47,.14)*np.maximum(s,0)*(1-blink)-.44*G(i-.82,.15)*abs(s)
  shell=Y-np.sqrt(np.maximum(5.,13.32**2-(.79-.07*S(blink,0,.5))*x*x-.96*z*z))-.58-.082*(xcoord-1)**2
  y+=S(blink,.57,1)*S(i,.41,.84)*(shell-y)
 else:
  m=p['profile'];d=P([0,.26,.51,.75,1],m['angle'][::-1])(abs(c))
  z=z*(1-i)+i*(d+.025*s-jaw*abs(s)**.86*np.where(s>0,1.,11.2))
  y=base*(1-weight)+(m['arch']-m['depth']+4.95*c*c)*weight-np.where(s>0,m['thickness'][0],m['thickness'][1])*G(i-.74,.223)*abs(s)**1.65
  y-=0.82*G(i-.75,.21)*G(abs(c)-.28,.24)*np.maximum(s,0)
  x+=2.2*smile*c*i;z+=smile*(4.1*c*c-.76)*weight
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
