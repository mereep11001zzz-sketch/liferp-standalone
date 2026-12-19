from forms import *
import ctypes as ct
from scipy.ndimage import gaussian_filter,map_coordinates
from skimage.measure import marching_cubes
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
import fast_simplification as fs
def steps(rows):
 return np.concatenate([np.linspace(i,j,round((j-i)/q),endpoint=False) for (i,q),(j,*_) in zip(rows,rows[1:])]).astype('f')
def lattice(r,d):
 H=r.eye;W=r.j['wrist.L'][2];dx=r.j['wrist.L'][0]
 x=steps([(0,min(1.12,d)),(93,d),(dx-69,min(1.6,d)),(dx+74,4),(520,)])
 y=steps([(-268,2.7),(-138,1.12),(-63,1.8),(51,d),(226,)])
 z=steps([(-18,1.75),(97,d),(W-185,1.99),(W+31,d),(H-129,1.55),(H-83,.96),(H+36,1.7),(H+154,)])
 return np.r_[-x[:0:-1],x],y,z
def draw(field,xyz,p,engine):
 frame=np.array(p['frame'],'f');v=p['v'].reshape(-1,3);b=p['b'];h=p['p']
 bounds=[]
 for axis,i in zip(xyz,v.T):
  lo,hi=axis.searchsorted([i.min()-b-h-14,i.max()+b+h+14])
  if lo>=hi:return
  bounds.extend([lo,hi])
 bounds=np.array(bounds+[len(xyz[0]),len(xyz[1])],'i')
 q=p['v']@frame.T;cen=q.mean(1);local=q-cen[:,None,:]
 assert np.all(np.diff(cen[:,2])>.00001)
 rad=norm(local[:,:,:2]);angle=np.arctan2(local[:,:,1],local[:,:,0]);n=rad.shape[1];sample=np.arange(n)*np.pi*2/n
 if np.max(abs(np.sin(angle-sample)))>.001:rad=np.stack([np.interp(sample,u,l,period=np.pi*2) for u,l in zip(angle,rad)])
 info=np.ascontiguousarray(np.c_[cen[:,2],cen[:,:2],rad],'f')
 engine(*[a.ctypes.data for a in (field,*xyz,bounds,frame,info)],len(q),n,b,h,int(p['op']==-1))
def metric(f,coords,sigma):
 target=[np.linspace(x[0],x[-1],round(np.ptp(x)/min(3,sigma*.37))+1) for x in coords]
 def sample(f,old,new):
  return map_coordinates(f,np.array(np.meshgrid(*[np.interp(x,y,np.arange(len(y))) for x,y in zip(new,old)],indexing='ij'),dtype='f'),order=1,mode='nearest')
 g=sample(f,coords,target);g=gaussian_filter(g,[sigma/(x[1]-x[0]) for x in target],truncate=2.7)
 return sample(g,target,coords)
def medial(r,xyz,field,external):
 # Individual medial fasciae and facing mantles. Preserve two boundaries under compression.
 x,y,z=xyz;h=r.h
 i,j=z.searchsorted([h-362,h+7]);a,b=x.searchsorted([-92,92]);u,v=y.searchsorted([-150,150])
 X=abs(x[None,None,a:b]);Y=y[None,u:v,None];H=h-z[i:j,None,None]
 back=Y+6-.14*(H-110)
 saddle=97-4*r.f+6*G(back-8,42)-.0018*back**2
 tissue=field[i:j,u:v,a:b]
 pocket=.34+.00017*(H-179)**2+.00235*(back+.05*H)**2*(1-.83*S(Y,27,114))+(0 if external else 6)
 pocket+=1.5*G(H-110,27)+S(H,210,344)*10
 vertical=H-saddle-.04*X*X+.12*S(back,35,90)*back+(0 if external else 6)
 soft=np.minimum(pocket-X,vertical)-np.maximum(0,10-abs(pocket-X-vertical))**2/40
 w=S(H,354,299)*S(X,90,66)*S(abs(Y),150,134)*S(H,0,34)
 tissue+=w*(np.maximum(tissue,soft)+np.maximum(0,13-abs(tissue-soft))**2/52-tissue)
def core(r,xyz):
 engine=ct.CDLL(str(work/'join.dll')).raster
 engine.argtypes=[ct.c_void_p]*7+[ct.c_int]*2+[ct.c_float]*2+[ct.c_int]
 engine.restype=None
 field=np.full(tuple(map(len,xyz[::-1])),75,'f')
 for p in r.parts.values():
  if p['op']==1:draw(field,xyz,p,engine)
 # Physical transition width by region. Keep lids, fingers and bony landmarks local.
 x,y,z=xyz
 for lo,hi,radius,width in [(r.h-210,r.joint+52,9.3,258),(r.j['knee.L'][2]-109,r.h-96,4.3,211),(r.joint+21,r.eye-87,3.7,130),(r.eye-132,r.eye+140,2.8,102)]:
  i,j=z.searchsorted([lo-9,hi+9]);A,B=x.searchsorted([-width,width]);sub=field[i:j,:,A:B]
  sigma=[radius/np.mean(np.diff(a)) for a in (z[i:j],y,x[A:B])]
  m=metric(sub.clip(-26,26),[z[i:j],y,x[A:B]],radius)
  u=(S(z[i:j],lo-7,lo+27)*S(z[i:j],hi+7,hi-31))[:,None,None]*S(abs(x[A:B]),width,width-33)
  sub+=u*S(abs(sub),18,9)*(m-sub)
 # Regional fascial sheaths, preserve thin features at wrist and ankles.
 for s in (1,-1):
  for L,U,x1,x2,sig in [(r.j['wrist.L'][2]+18,r.j['elbow.L'][2]+46,205,430,6.9),(135,r.j['knee.L'][2]-14,33,189,5.6),(r.joint-72,r.joint+125,0,165,8)]:
   i,j=z.searchsorted([L,U]);a,b=x.searchsorted(sorted([s*x1,s*x2]))
   t=field[i:j,:,a:b];n=metric(t.clip(-32,32),[z[i:j],y,x[a:b]],sig)
   t+=S(z[i:j,None,None],L,L+36)*S(z[i:j,None,None],U,U-33)*S(abs(x[a:b]),x2,x2-27)*S(abs(t),16,6)*(n-t)
 for p in r.parts.values():
  if p['op']==-1:draw(field,xyz,p,engine)
 medial(r,xyz,field,False)
 return field
def thickness(r,x,y,z,q=1.):
 f=r.f;g=r.c['adipose'];h=r.h;j=r.joint;H=r.eye;w=r.j['wrist.L'][2]
 b=np.interp(z,[0,30,80,140,280,385,462,500,604,h-76,h+6,h+128,j-199,j-71,j+15,j+87,H-84,H-47,H-14,H+22,H+101],[.8,2,3,4,6,5,4,4,8,12,13,10,7,5,5,4,3,2,1.1,1.3,3.1])
 if f:b=b+3.6*G(z-h+54,196)+1.5*G(z-320,96)
 thigh=S(z,520,650)*S(z,h+61,h-70)*S(abs(x),195,161)
 b=b+r.c['inner']*8.5*G(z-h+162,93)*S(abs(x),143,56)
 b=b+(r.c['thigh']+3.3*G(x,165)*S(y,6,66))*thigh
 trunk=S(abs(x),184,142)*S(z,h-77,h+46)*S(z,j-140,j-264)
 b=b*(1+.29*trunk*S(-y,0,82))
 arm=S(abs(x),186,254)*S(z,j+40,j-40)
 b=b*(1-arm)+arm*np.interp(z,[w-165,w-90,w,w+112,j-155,j-60],[.95,1.6,2.3,3.6,4.8+f,4.4])
 scale=S(z,36,143)*S(z,j+54,j-19)*(1-arm*S(z,w+128,w-18))
 adip=b*(1+(g-1)*scale)
 # abdominal reservoir, change only between the iliac and lower costal landmarks
 factor=r.c['lower'];target=S(z,h-70,h+31)*S(z,h+345,h+212)*S(abs(x),171,140)
 return adip*(1+target*(q*(1+factor*2.15*G(z-h-61,96)*S(-y,20,82)*G(x,117))-1))
def cover(r,xyz,field,inner=False):
 x,y,z=xyz;h=r.h;f0=field.copy() if inner else None
 # measure amount on fixed material region using voxel widths, before adding dermis.
 i,j=z.searchsorted([h-70,h+345]);A,B=x.searchsorted([-171,171])
 Z,Y,X=np.meshgrid(z[i:j],y,x[A:B],indexing='ij',sparse=True)
 vol=np.gradient(z)[i:j,None,None]*np.gradient(y)[None,:,None]*np.gradient(x)[A:B]
 if r.c['adipose']>1.8:
  # Outside the fascia, measure distance in mm instead of extrapolating a truncated signed field.
  from scipy.ndimage import distance_transform_edt
  l,g=z.searchsorted([h-226,h+436]);a,b=x.searchsorted([-265,265]);src=field[l:g,:,a:b]
  axes=[z[l:g],y,x[a:b]]
  uni=[np.linspace(t[0],t[-1],round(np.ptp(t)/2.25)) for t in axes]
  def interp(image,old,new):
   return map_coordinates(image,np.array(np.meshgrid(*[np.interp(t,p,np.arange(len(p))) for p,t in zip(old,new)],indexing='ij'),dtype='f'),order=1,mode='nearest')
  edt=distance_transform_edt(interp(src,axes,uni)>0,sampling=[u[1]-u[0] for u in uni])
  layer=interp(edt,uni,axes)
  blend=S(src,1.5,8)*S(abs(x[a:b]),211,171)*S(z[l:g,None,None],h-142,h-70)*S(z[l:g,None,None],h+415,h+345)
  src+=blend*(layer-src)
 sub=field[i:j,:,A:B];mat=S(sub,-1,1)
 def measure(q):return np.sum(mat*S(sub-thickness(r,X,Y,Z,q),1,-1)*vol,dtype=float)*.001
 amount=r.c['lower'];r.c['lower']=0;ref=measure(1);r.c['lower']=amount
 q=1.
 if amount:
  lo=.17;hi=1.2
  for _ in range(11):
   q=(lo+hi)/2
   if measure(q)>ref:hi=q
   else:lo=q
 value=measure(q)
 for ix in range(0,len(z),24):
  Z=z[ix:ix+24,None,None];X=x[None,None,:];Y=y[None,:,None]
  a=field[ix:ix+24]
  dose=thickness(r,X,Y,Z,q)
  a-=dose+1.12+4.5*S(Z,31,18)
  # underside limited by a common floor
  np.maximum(a,-Z,out=a)
 # Fat diffuses the relief of the loaded compartment, never a global vertex filter.
 a=field[i:j,:,A:B];m=metric(a.clip(-50,50),[z[i:j],y,x[A:B]],13)
 a+=S(abs(a),21,9)*S(abs(X[:,:,A:B]),170,106)*S(z[i:j,None,None],h-68,h+52)*S(z[i:j,None,None],h+345,h+257)*S(r.c['adipose'],.5,2.1)*.95*(m-a)
 # Spread subcutaneous thickness across the convex front of the gland, in physical space.
 if r.f:
  i,j=z.searchsorted([r.joint-284,r.joint-19]);u,v=x.searchsorted([-164,164]);k=y.searchsorted(-21)
  a=field[i:j,:k,u:v]
  from scipy.ndimage import distance_transform_edt
  inside=a<0
  temp=distance_transform_edt(~inside,sampling=(3.5,1.24,1.12))-distance_transform_edt(inside,sampling=(3.5,1.24,1.12))
  near=metric(temp,[z[i:j],y[:k],x[u:v]],6)
  # replace only at the anterior pole, away from the axillary boundary
  a+=S(-y[None,:k,None],89,126)*S(abs(a),17,7)*(near-a)
 # Adipose over the pubic and gluteal bases rolls into two medial mantles.
 i,j=z.searchsorted([r.h-228,r.h+162]);a,b=x.searchsorted([-229,229])
 t=field[i:j,:,a:b];m=metric(t.clip(-38,38),[z[i:j],y,x[a:b]],10.)
 t+=S(abs(t),20,8)*S(abs(x[a:b]),226,168)*S(z[i:j,None,None],r.h-215,r.h-85)*S(z[i:j,None,None],r.h+160,r.h+106)*S(abs(x[a:b])+S(y[None,:,None],63,123)*22+S(-y[None,:,None],42,78)*26,8,32)*(m-t)
 # Avoid applying two contact saddles across the posterior cleft.
 medial(r,xyz,field,True)
 # The naris continues into the vestibule beyond the thickness of the outer covering.
 # Re-evaluate the anatomical negative volumes in the final tissue field to keep both lumina open.
 engine=ct.CDLL(str(work/'join.dll')).raster
 engine.argtypes=[ct.c_void_p]*7+[ct.c_int]*2+[ct.c_float]*2+[ct.c_int]
 engine.restype=None
 for n,p in r.parts.items():
  if n.startswith('Naris'):draw(field,xyz,p,engine)
 # Pericranial sheet follows the sagittal and coronal curvature over the terminal vault.
 i=z.searchsorted(r.eye+65);a=field[i:]
 from scipy.ndimage import distance_transform_edt
 cut=a<0;spacing=(1.7,1.85,1.12)
 h=distance_transform_edt(~cut,sampling=spacing)-distance_transform_edt(cut,sampling=spacing)
 levels=metric(h,[z[i:],y,x],9.1)
 a+=S(z[i:,None,None],r.eye+70,r.eye+92)*S(abs(a),18,10)*(levels-a)
 return dict(ref_cc=ref,actual_cc=value,ratio=q)
def surface(field,xyz):
 v,t,_,_=marching_cubes(field,0,gradient_direction='descent',allow_degenerate=False)
 v=np.stack([np.interp(h,np.arange(len(g)),g) for h,g in zip(v.T[::-1],xyz)],1).astype('f')
 i,j=t[:,:2].T
 _,ids=connected_components(coo_matrix((np.ones(t.size),(t.ravel(),np.roll(t,1,1).ravel())),shape=(len(v),)*2),directed=False)
 q=np.bincount(ids)
 if len(q)>1:
  keep=ids==q.argmax();t=keep.cumsum()[t[keep[t[:,0]]]]-1;v=v[keep]
 return v,t.astype('i'),q.tolist()
def simplify(v,t,size):
 a,b=fs.simplify(v,t,target_count=min(size,len(t)-2))
 return a.astype('f'),b.astype('i')
def bake(r,key,step=3.8,full=False):
 start=time.perf_counter();d=work/key;r.persist(d);xyz=lattice(r,step)
 f=core(r,xyz)
 if full:
  v,t,_=surface(f,xyz);v,t=simplify(v,t,145000);np.savez(d/'bed.npz',v=v,t=t)
 state=cover(r,xyz,f)
 v,t,pieces=surface(f,xyz)
 np.savez(d/'dense.npz',v=v,t=t)
 v,t=simplify(v,t,202000)
 np.savez(d/'base.npz',v=v,t=t)
 state.update(id=key,raw=pieces,tri=len(t),height=v[:,2].max(),bottom=v[:,2].min(),duration=time.perf_counter()-start)
 write(d/'result.json',state);print(state,flush=True)
