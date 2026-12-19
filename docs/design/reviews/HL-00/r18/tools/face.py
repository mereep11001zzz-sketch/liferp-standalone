from anatomy import *
from scipy.sparse import coo_matrix
import trimesh
N=80
def rim(r,n):
 eye=n!='mouth';x,y,z=r.j[n];s=np.sign(x);f=r.f
 u=np.arange(N)*2*np.pi/N;c=np.cos(u);b=np.sin(u);w=abs(b)
 if eye:
  dx=c*(13.0 if f else 14.1)
  center=.4+s*dx*(.097 if f else .055)
  dz=center+np.where(b>0,(4.05+.68*f)*(1-.11*s*c),-3.25+.2*s*c)*w**1.48
  dy=np.minimum(-5.4+s*dx*.31,-np.sqrt(np.maximum(6,13.22**2-dx**2-(dz-center)**2)))
  dy=np.minimum(dy,-np.sqrt(np.maximum(4,13.2**2-dx**2)))
  return np.c_[x+dx,y+dy,z+dz]
 dx=c*(23 if f else 25)
 return np.c_[dx,y-6.7+12.8*c*c,z+.96*c*c-.61*G(c,.21)+.42*G(abs(c)-.38,.26)+.11*b]
def cut(r,v,t,n):
 eye=n!='mouth';a=r.j[n];x,y,z=a;s=np.sign(x)
 wx,h=(20.6,14.4) if eye else (32.7,15)
 r2=((v[:,0]-x)/wx)**2+((v[:,2]-z)/h)**2
 remove=(r2<1)&(v[:,1]<-53)
 t=t[~remove[t].any(1)];e=np.c_[t.ravel(),np.roll(t,-1,1).ravel()]
 _,ix,count=np.unique(np.sort(e,1),axis=0,return_index=True,return_counts=True)
 e=e[ix[count==1]];e=e[(r2[e[:,0]]<2.75)&(v[e[:,0],1]<-50)]
 nxt=dict(e);ring=[e[0,0]]
 while nxt[ring[-1]]!=ring[0]:
  ring.append(nxt[ring[-1]]);assert len(ring)<500
 def angle(q):return np.arctan2((q[:,2]-z)/h,(q[:,0]-x)/wx)
 if np.unwrap(angle(v[ring]))[-1]<angle(v[ring])[0]:ring.reverse()
 k=np.argmin(abs(angle(v[ring])));ring=np.roll(ring,-k)
 # Uniform phase on the new inner rings, ordered stitch to the existing boundary.
 start=len(v);target=rim(r,n);m=len(ring);u=np.arange(N)*np.pi*2/N
 p=np.unwrap(angle(v[ring]));p=np.maximum.accumulate(p)
 y0=np.interp(u,p,v[ring,1],period=2*np.pi)
 outer=np.c_[x+wx*np.cos(u),y0,z+h*np.sin(u)]
 faces=[];i=j=0
 while i<m or j<N:
  if i<m and (j==N or (p[i+1] if i+1<m else p[0]+2*np.pi)<=(j+1)*2*np.pi/N):
   faces.append([ring[i],ring[(i+1)%m],start+j%N]);i+=1
  else:
   faces.append([ring[i%m],start+(j+1)%N,start+j%N]);j+=1
 steps=11;strip=[]
 for t0 in np.linspace(.07,1,steps):
  q=target*t0+outer*(1-t0);c=np.cos(u);b=np.sin(u)
  if eye:
   q[:,1]+=1.7*G(t0-.47,.23)*S(b,0,.68)-.85*G(t0-.85,.14)
   q[:,1]=np.minimum(q[:,1],y-np.sqrt(np.maximum(0,13.0**2-(q[:,0]-x)**2-(q[:,2]-z)**2)))
  else:
   q[:,1]-=(1.7+1.1*(b<0))*G(t0-.73,.18)*abs(b)**1.7
   q[:,1]+=.8*G(t0-.38,.17)*S(-b,.15,.94)
  strip.append(q)
 v=np.vstack([v,*strip])
 t=np.vstack([t,faces,start+tri(steps,N,False)]).astype('i')
 idx=np.r_[ring,np.arange(start,start+6*N)]
 # Redistribute irregular boundary samples only. Keep the actual commissure and lid rims fixed.
 e=np.vstack([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]])
 G0=coo_matrix((np.ones(len(e)),e.T),shape=(len(v),)*2).tocsr();B=(G0+G0.T)[idx]
 for _ in range(9):v[idx]=v[idx]*.36+.64*(B@v)/B.sum(1).A
 return v,t,len(v)-steps*N
def finish(k):
 r=load(k);d=r.root;g=np.load(d/'base.npz');v,t=g['v'],g['t'];info={}
 for n in ['eye.L','eye.R','mouth']:
  v,t,i=cut(r,v,t,n);info[n]=i
 idx,t=np.unique(t.ravel(),return_inverse=True);v=v[idx];t=t.reshape(-1,3)
 info={n:int(np.searchsorted(idx,i))for n,i in info.items()};save(d/'border.json',info)
 tm=trimesh.Trimesh(v,t,process=False)
 print(k,len(v),tm.volume,tm.is_winding_consistent,flush=True)
 assert tm.is_winding_consistent
 aux=[];triangles=[];bones=[]
 for n,(l,_,_,M,w) in r.m.items():
  if l==5:
   triangles.append(tri(*w.shape[:2])+len(bones));aux.append(w.reshape(-1,3))
   bn='Eye'+n[-2:] if 'Globe' in n else 'Cranium' if 'Upper' in n else 'Mandible'
   bones+=[bn]*len(aux[-1])
 np.savez(d/'skin.npz',v=v.astype('f'),t=t.astype('i'),v1=np.vstack(aux),t1=np.vstack(triangles),bones=bones)
def driven(r,v,weights,shapes):
 x,y,z=v.T;dz=z-r.I;u=abs(x);m=r.j['mouth'][2]-r.I
 jaw=S(-dz,56,90)*S(y,12,-46)
 head=weights['Neck']*S(dz,-134,-64)
 weights['Neck']-=head
 shapes['jaw']=np.zeros_like(v)
 shapes['blink']=np.zeros_like(v)
 a=G(dz+29,23)*G(u-39,24)*S(y,-25,-71)
 shapes['smile']=np.c_[1.3*np.sign(x)*a,-2.2*a,4.2*a]
 phase=np.tile(np.arange(N)*np.pi*2/N,11);c=np.cos(phase);b=np.sin(phase);w=np.repeat(np.linspace(.07,1,11),N)
 for n,i in json.loads((r.root/'border.json').read_text()).items():
  sl=slice(i,i+11*N);q=v[sl]
  if n=='mouth':
   # Mandible drives lower lip with a gradual handoff to fixed cheeks.
   jaw[sl]=(1-w)*jaw[sl]+w*S(-b,-.09,.33)*(1-.48*c**4)
   shapes['jaw'][sl,2]=1.9*S(b,0,.8)*w
   shapes['smile'][sl]=np.c_[2.25*c**3,1.5*c**2,4.2*c**4+.6]*w[:,None]
  else:
   cx,cy,cz=r.j[n]
   end=cz+.4+np.sign(cx)*(q[:,0]-cx)*(.097 if r.f else .055)-1.1*abs(b)**1.6+.016*b
   shapes['blink'][sl,2]=np.tile((end-q[:,2])[-N:],11)*w**1.58
   shapes['blink'][sl,1]=-.33*abs(b)**2*w
   shapes['smile'][sl]*=(1-w[:,None]);shapes['smile'][sl,2]+=w*(1.36-.53*c**2)
 weights['Mandible']=head*jaw;weights['Cranium']=head*(1-jaw)
if __name__=='__main__':
 for k in sys.argv[1:]:finish(k)

