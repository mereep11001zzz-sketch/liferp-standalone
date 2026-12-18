"""Rebuild both isolated distal limbs, same sample grid as whole body around fingers."""
from hands import *
from grip import *
import fast_simplification as ft
def limb(sex):
 r=Model(sex,arm=0,fat=1.,dist=0.,bias=0.)
 for side,label in [(1,'.L'),(-1,'.R')]:
  a=vec(180*side,8,1388) if not r.f else vec(153*side,5,1304)
  b=a+vec((86 if r.f else 89)*side,9,-269 if r.f else -289)
  c=b+vec((68 if r.f else 74)*side,-42,-231 if r.f else -249)
  r.j.update({'ac'+label:a,'elbow'+label:b,'wrist'+label:c})
 hands(r)
 return r
def build(sex):
 r=limb(sex);W=r.j['wrist.L'];E=r.j['elbow.L']
 def seq(v):
  return np.concatenate([np.linspace(u[0],b[0],round((b[0]-u[0])/u[1]),endpoint=False) for u,b in zip(v,v[1:])])
 x=seq([(0,1.52),(84,3.8),(232,2.18),(448,)])
 x=x[x>160]
 y=seq([(-258,2.5),(-137,1.53),(-64,2.45),(75,3.8),(213,)])
 z=seq([(W[2]-207,2.32),(W[2]+35,3.8),((1593 if sex=='M' else 1503)-115,)])
 v=[];t=[]
 for s in [1,-1]:
  g=Field([x if s>0 else -x[::-1],y[(y>-153)&(y<110)],z[z<E[2]+75]])
  for n,a in r.items.items():
   if n.endswith('.L' if s>0 else '.R'):g.sample(a)
  q,b=g.extract();t.append(b+sum(len(u) for u in v));v.append(q)
 v,t=ft.simplify(np.vstack(v),np.vstack(t),target_count=43000)
 folder=w/sex;r.save(folder)
 np.savez(folder/'228000.npz',v=v.astype('f'),t=t.astype('i'))
 print(sex,len(v),len(t),np.unique(tr.graph.connected_component_labels(tr.Trimesh(v,t,process=False).edges)).size,flush=True)
def draw(sex,version):
 r=getbody(sex);folder=w/sex;z=r.j['wrist.L'][2];x=r.j['wrist.L'][0]
 todo=[];stats=[]
 def emit(file,v,o=None):
  def crop(q,t):
   ids=q[:,0]>0
   ix=ids.cumsum()-1
   return q[ids],ix[t[ids[t].all(1)]]
  u,tri=crop(v,r.t);extra={}
  if o:extra['v1'],extra['t1']=crop(*o)
  np.savez(folder/(file+'.npz'),v=u,t=tri,**extra)
 fig=out/'hand'
 emit('rest',r.v)
 for kind in ('pinch','rod','thick','fist'):
  p=Palm(r,1);ball=kind=='pinch';pt=[-38,-45,-125] if ball else [-49,9,-87.5];R=(7 if ball else (17 if kind=='rod' else 19))/p.scale
  try:
   v,o,b=gesture(r,kind,1.)
   print(sex,kind,b[:1],flush=True)
  except ValueError as exc:
   print(sex,kind,exc,flush=True)
   for a in np.linspace(0,1.2,7):
    q=p.local(a,a,kind)
    print(round(a,2),[round(p.gap(q,ix,pt,R,not ball),2) for ix in (p.index,p.tip,p.wrap,slice(None))])
   continue
  for j,a in enumerate([0.,.25,.5,.75,1.,.75,.5,.25,0.]):
   v,o,b=gesture(r,kind,a)
   emit(kind+str(j),v,o)
   if b:
    for m in b:stats.append(dict(person=sex,kind=kind,phase=j,amount=a,side=m['side'],finger=m['gap'][0],opposing=m['gap'][1],tip=m['gap'][2],reset=float(abs(v-r.v).max()) if a==0 else None))
  todo.append([str(fig/(version+'-'+sex+'-'+kind)),[[sex,kind+'4',a,x-17,-35,z-85,8] for a in [-96,-42,0,49,92]],172,234,300])
 todo.append([str(fig/(version+'-'+sex+'-rest')),[[sex,'rest',a,x-14,-35,z-81,0] for a in [-96,-42,0,49,92]],167,277,321])
 todo.append([str(fig/(version+'-'+sex+'-forearm')),[[sex,'rest',a,x-41,0,z+72,0] for a in [-96,-42,0,49,92]],223,552,261])
 write(fig/(version+'-'+sex+'.json'),stats)
 return todo
if __name__=='__main__':
 if 'build' in sys.argv:
  for sex in 'MF':build(sex)
 write(w/'report.json',draw('M',sys.argv[1])+draw('F',sys.argv[1]))
