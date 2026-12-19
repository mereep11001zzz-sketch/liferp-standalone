from boards import *
from scipy.spatial import ConvexHull
from PIL import Image,ImageDraw
import csv,fast_simplification as fs
def plane(v,t,center,M):
 z=(v-center)@M[2];u=z[t]>0
 e=t[u.any(1)&(~u).any(1)]
 if len(e)==0:return np.empty((0,2,2))
 i=e.ravel();j=np.roll(e,-1,1).ravel();use=(z[i]>0)!=(z[j]>0);i=i[use];j=j[use]
 q=v[i]-(v[j]-v[i])*(z[i]/(z[j]-z[i]))[:,None]
 return ((q-center)@M[:2].T).reshape(-1,2,2)
def cut(r,code):
 d=r.root
 a=r.j['shoulder.L'];b=r.j['elbow.L']
 if code in ['25','52','78']:return a+(b-a)*float(code)/100,frame(a-b),176
 return dict(abs=(A(0,0,r.H+152),np.eye(3),446),chest=(A(0,-15,r.J-145),np.eye(3),560),knee=(r.j.get('knee.L'),np.eye(3),206),eye=(A(0,0,r.I),np.eye(3),255),foot=(A(0,-16,51),np.eye(3),491))[code]
def board(keys,sites,path):
 px=480;im=Image.new('RGB',(px*len(keys),px*len(sites)),'#253648');g=ImageDraw.Draw(im);rows=[]
 for i,k in enumerate(keys):
  r=load(k);d=r.root
  for j,site in enumerate(sites):
   c,M,L=cut(r,site)
   def dump(v,t,m):
    q=plane(v,t,c,M);q=q[(abs(q)<L*.498).all((1,2))]
    for edge in q:g.line([(px*(i+.5+x/L),px*(j+.5-y/L)) for x,y in edge],fill=['#FFFFFF','#FFCF86','#ED7865','#79BCDD','#FF9D31','#FFF08F','#B8E693'][m],width=4 if m in (0,5) else 2)
    return q.reshape(-1,2)
   for n,(layer,role,_,_,v) in sorted(r.m.items(),key=lambda s:-s[1][0]):
    dump(v.reshape(-1,3),tri(*v.shape[:2]),min(layer,4))
   for file,m in [('bed',5),('base' if k[1]=='p' else 'skin',0),('reduced',6)]:
    if not (d/(file+'.npz')).exists():continue
    f=np.load(d/(file+'.npz'));q=dump(f['v'],f['t'],m)
    if not len(q):continue
    if site=='abs':q=q[abs(q[:,0])<186]
    rows.append([k,site,file,*np.ptp(q,axis=0),-q[:,1].min(),ConvexHull(q).area])
   g.line([(px*(i+.5-20/L),px*(j+1)-12),(px*(i+.5+20/L),px*(j+1)-12)],fill='white',width=3)
 im.save(base/'views'/path);return rows
def proof():
 rows=[];reg={}
 for s in 'MF':
  keys=[s+t for t in ['p','pm','pf','pmf','ph','pl']];r=load(keys[0]);q=load(keys[-1])
  diff=[n for n in r.m if not np.array_equal(r.m[n][-1],q.m[n][-1])]
  reg[s]=dict(changed=diff,unchanged=len(r.m)-len(diff),attachments=max(length(q.m[n][-1][[0,-1]]-r.m[n][-1][[0,-1]]).max() for n in diff),pivot=max(length(r.j[n]-q.j[n]) for n in r.j))
  for k in keys:
   for f in [0,28,168]:
    g=np.load(work/k/'poses'/('%03d.npz'%f));v,t=fs.simplify(g['v'],g['t'],target_count=14200)
    np.savez(work/k/('reduced'+(str(f) if f else '')+'.npz'),v=v,t=t)
  rows+=board(keys[:5],['25','52','78','abs'],s+'-experiment.png')
  rows+=board([keys[0],keys[-1]],['25','52','78'],s+'-left.png')
  for y in [0,90]:
   for name,frames in [('rest',0),('flex',28),('bend',168)]:
    view(s+'-trial-'+name+str(y),[(k,'poses/%03d'%frames,y) for k in keys[:5]],807,790,r.J-238,441)
  for f in [0,28,168]:
   view(s+'-transfer'+str(f),[(k,q,50) for k in [s+'p',s+'ph',s+'pmf'] for q in ['poses/%03d'%f,'reduced'+(str(f) if f else '')]],800,831,r.J-230,352)
  view(s+'-isolated',[(k,'poses/%03d'%f,36) for f in [0,28,39] for k in [s+'p',s+'pl']],560,518,r.J-147,326,x=r.sp+44)
 save(base/'data/isolated.json',reg)
 with (base/'data/cuts.csv').open('w',newline='') as f:
  w=csv.writer(f);w.writerow('case station mesh width depth anterior tape'.split());w.writerows(rows)
 flush('trials')
if __name__=='__main__':proof()
