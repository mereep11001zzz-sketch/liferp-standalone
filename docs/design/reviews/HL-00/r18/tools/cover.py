from core import *
import ctypes as ct
from skimage.measure import marching_cubes
from scipy.ndimage import gaussian_filter
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
import fast_simplification as fs
def lattice(r,regional):
 J,H,T=r.J,r.H,r.I;w=r.j['wrist.L'][0];h=r.j['wrist.L'][2]
 def lines(seq):
  return np.concatenate([np.linspace(i,j,max(1,round((j-i)/a)),endpoint=False) for (i,a),(j,_) in zip(seq,seq[1:])]).astype('f')
 if regional:return (np.arange(-425,426,2.45,dtype='f'),np.arange(-227,215,2.2,dtype='f'),np.arange(H-75,J+106,2.35,dtype='f'))
 x=lines([(0,1.35),(98,3.05),(w-65,1.68),(w+92,1)])
 y=lines([(-265,3.3),(-124,1.32),(-65,2.2),(97,3.1),(220,1)])
 z=lines([(-15,1.5),(104,3.3),(h-186,2.15),(h+51,3.05),(T-129,1.35),(T-83,.90),(T+46,1.95),(T+162,1)])
 return np.r_[-x[:0:-1],x],y,z
def signed(r,xyz):
 engine=ct.CDLL(str(work/'join.dll')).raster
 engine.argtypes=[ct.c_void_p]*7+[ct.c_int]*2+[ct.c_float]*2+[ct.c_int];engine.restype=None
 F=np.full(tuple(map(len,xyz[::-1])),88,'f')
 def stamp(part):
  l,role,b,M,v=part;v=v.astype('f');M=np.ascontiguousarray(M,'f')
  q=v@M.T;ctr=q.mean(1);R=q-ctr[:,None,:]
  n,m=v.shape[:2];p=np.ascontiguousarray(np.c_[ctr[:,2],ctr[:,:2],length(R[:,:,:2])],'f')
  assert np.all(np.diff(ctr[:,2])>0)
  bbox=[]
  for axis,i in zip(xyz,v.reshape(-1,3).T):
   a,c=axis.searchsorted([i.min()-b-28,i.max()+b+28])
   if c<=a:return
   bbox+=[a,c]
  box=np.array(bbox+[len(xyz[0]),len(xyz[1])],'i')
  engine(*[arr.ctypes.data for arr in (F,*xyz,box,M,p)],n,m,b,0,int(role<0))
 for part in r.m.values():
  if part[1]==1:stamp(part)
 return F,stamp
def surface(F,xyz,limit,primary=True):
 v,t,_,_=marching_cubes(F,0,allow_degenerate=False)
 v=np.stack([np.interp(u,np.arange(len(axis)),axis) for u,axis in zip(v.T[::-1],xyz)],1).astype('f')
 if primary:
  _,label=connected_components(coo_matrix((np.ones(t.size),(t.ravel(),np.roll(t,1,1).ravel())),shape=(len(v),)*2),directed=False)
  keep=label==np.bincount(label).argmax()
  v=v[keep];t=keep.cumsum()[t[keep[t[:,0]]]]-1
 v,t=fs.simplify(v,t,target_count=min(len(t)-2,limit))
 return v.astype('f'),t[:,::-1].astype('i')
def margin(F,r,xyz,inside):
 x,y,z=xyz;H=r.H
 i,j=z.searchsorted([H-346,H+26]);a,b=x.searchsorted([-88,88]);h=H-z[i:j,None,None];X=abs(x[None,None,a:b]);Y=y[None,:,None]
 crown=99-3*r.f-0.001*Y**2+.035*X**2
 distance=.46+.00026*(h-162)**2+.0018*(Y+6)**2*(1-.83*S(Y,35,112))
 span=distance-X+(7 if inside else 0);vert=h-crown+(6 if inside else 0)
 bound=np.minimum(span,vert)-np.maximum(0,9-abs(span-vert))**2/36
 q=F[i:j,:,a:b];q+=S(h,345,272)*S(h,0,55)*S(X,86,63)*(np.maximum(q,bound)+np.maximum(0,13-abs(q-bound))**2/52-q)
def sheath(F,r,xyz,regional):
 x,y,z=xyz
 # Transition widths are different around costal wall, head and tendons.
 for low,hi,x1,x2,sigma in [(r.H-217,r.J+90,-300,300,7.8),(r.H-382,r.H-96,-190,190,5.5),(r.I-124,r.I+136,-111,111,3.7),(129,r.j['knee.L'][2]-14,-181,181,6)]:
  i,j=z.searchsorted([low,hi]);a,b=x.searchsorted([x1,x2])
  if j-i<6:continue
  v=F[i:j,:,a:b];dev=[sigma/np.median(np.diff(k)) for k in (z[i:j],y,x[a:b])]
  fil=gaussian_filter(v.clip(-26,26),dev,truncate=2.7)
  influence=S(z[i:j,None,None],hi,hi-45)*S(z[i:j,None,None],low,low+36)*S(x[a:b],x1,x1+32)*S(x[a:b],x2,x2-32)
  v+=S(abs(v),17,8)*influence*(fil-v)
 if not regional:
  margin(F,r,xyz,True)
  from scipy.ndimage import distance_transform_edt
  for low,high,xmax,w in [(r.I+56,r.I+160,97,9),(r.H-193,r.H+165,212,20),(r.J-122,r.J+89,300,13),(r.I-128,r.I-23,89,5.3),(r.J-355,r.J-185,420,7)]:
   i,j=z.searchsorted([low,high]);a,b=x.searchsorted([-xmax,xmax]);q=F[i:j,:,a:b]
   scale=[np.mean(np.diff(k)) for k in (z[i:j],y,x[a:b])]
   f=gaussian_filter(q.clip(-38,38),[w/s for s in scale])
   mix=S(z[i:j,None,None],low,low+43)*S(z[i:j,None,None],high,high-38)*S(abs(x[a:b]),xmax,xmax-32)
   if low==r.I-128:mix=mix*S(y[None,:,None],-99,-76)
   if low==r.J-355:mix=mix*S(abs(x[a:b]),194,240)
   q+=mix*S(abs(q),22,9)*(f-q)
def fat(r,X,Y,Z):
 h=r.H;J=r.J;w=r.j['wrist.L'][2];p=r.p
 basic=np.interp(Z,[0,40,122,278,440,510,h-120,h+25,h+139,J-190,J-61,J+30,J+90,r.I-88,r.I-22,r.I+36,r.I+108],[1,2,3.1,6,4,3.8,12,13,9,7.3,5,4.8,3,3,1.6,1.5,2.4])
 basic=basic+G(Z-h+70,196)*(4.5 if r.f else 1.3)+G(Z-305,102)*1.4*r.f
 arm=S(abs(X),190,249)*S(Z,J+65,J-33)
 basic=basic*(1-arm)+arm*np.interp(Z,[w-168,w-79,w,w+90,J-220,J-121],[.55,1.35,1.55,3.2,4.5+2.8*r.f,4.5+2*r.f])
 radius=abs(X)-r.sp-(J-Z)*.39
 sleeve=G(radius,91)*S(abs(X),r.sp-34,r.sp+23)*S(Z,J+2,J-103)*S(Z,r.j['elbow.L'][2]-21,r.j['elbow.L'][2]+56)
 abdomen=S(abs(X),178,140)*S(Z,h-27,h+79)*S(Z,J-136,J-228)
 return basic+14*p['armCoat']*sleeve+19*p['waistCoat']*abdomen*(.61+.56*S(-Y,6,74))
def generate(r,regional=False):
 ts=time.perf_counter();r.write();d=r.root;xyz=lattice(r,regional);x,y,z=xyz
 F,stamp=signed(r,xyz);sheath(F,r,xyz,regional)
 v,t=surface(F,xyz,66000 if regional else 119000,not regional);np.savez(d/'bed.npz',v=v,t=t)
 for i in range(0,len(z),18):
  X=x[None,None,:];Y=y[None,:,None];Z=z[i:i+18,None,None]
  q=F[i:i+18];q-=fat(r,X,Y,Z)+1.22+3.4*S(Z,22,9)
  np.maximum(q,-Z,out=q)
 # Thickness-dependent softening is confined to the abdominal and arm mantles.
 for lo,hi,left,right,amount in [(r.H-8,r.J-117,-188,188,r.p['waistCoat'])]+[(r.J-320,r.J-18,s*228-64,s*228+64,r.p['armCoat']) for s in [-1,1]]:
  if amount<=0:continue
  i,j=z.searchsorted([lo,hi]);a,b=x.searchsorted([left,right]);q=F[i:j,:,a:b]
  s=4+amount*9;fil=gaussian_filter(q.clip(-46,46),[s/np.mean(np.diff(k)) for k in (z[i:j],y,x[a:b])])
  q+=S(z[i:j,None,None],lo,lo+69)*S(z[i:j,None,None],hi,hi-69)*S(x[a:b],left,left+32)*S(x[a:b],right,right-32)*amount*S(abs(q),21,9)*(fil-q)
 # Skin follows the soft tissue normal, not the last loft station.
 if r.f or r.p['chest']>0:
  from scipy.ndimage import distance_transform_edt
  i,j=z.searchsorted([r.J-302,r.J-14]);a,b=x.searchsorted([-183,183]);c=y.searchsorted(-18)
  t=F[i:j,:c,a:b];scale=[np.mean(np.diff(g)) for g in [z[i:j],y[:c],x[a:b]]]
  inside=t<0;dist=distance_transform_edt(~inside,sampling=scale)-distance_transform_edt(inside,sampling=scale)
  soft=gaussian_filter(dist,[8/s for s in scale])
  t+=S(abs(t),16,6)*S(abs(x[a:b]),177,130)*S(-y[None,:c,None],64,99)*S(z[i:j,None,None],r.J-300,r.J-222)*S(z[i:j,None,None],r.J-17,r.J-90)*(soft-t)
 if not regional:
  margin(F,r,xyz,False)
  i=z.searchsorted(r.I+76);Z=z[i:,None,None];Y=y[None,:,None];X=x[None,None,:]
  top=max(r.m['Vault'][-1][:,:,2].ravel())+3.6;cap=Z-top+(X**2/171+(Y-19)**2/224)
  q=F[i:];q+=S(Z,top-64,top-19)*S((X/71)**2+((Y-19)/84)**2,1,.46)*(cap-q)
  for p in r.m.values():
   if p[1]<0:stamp(p)
 v,t=surface(F,xyz,62000 if regional else 173000,not regional)
 np.savez(d/'base.npz',v=v,t=t)
 print(r.k,len(v),len(t),v.min(0),v.max(0),round(time.perf_counter()-ts,2),flush=True)
