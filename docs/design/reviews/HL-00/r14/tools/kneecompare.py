"""Blind frontal and side test, matching mid-femoral perimeter before comparing shape."""
from kneetest import *
from skimage.measure import find_contours
from scipy.optimize import brentq
from scipy.spatial import ConvexHull
import random
def slice_at(s,k,hfrac=.5):
 r=shinbody(s,k);D=r.j['knee.L'];H=r.j['hip.L']
 z=(1.-hfrac)*D[2]+hfrac*H[2]
 xx=np.arange(6,209,1.);yy=np.arange(-124,135,1.)
 gr=Field([xx,yy,[z]]);curves=[]
 for n,q in r.items.items():
  if q['op']!=0 or not (q['v'][:,:,2].min()<=z<=q['v'][:,:,2].max()) or q['v'][:,:,0].mean()<=0:continue
  gr.sample(q)
  g=Field([xx,yy,[z]]);g.sample(q)
  for a in find_contours(g.d[0],0):curves.append([q['layer'],n,a[:,::-1]+[xx[0],yy[0]]])
 shapes=find_contours(gr.d[0],0);contour=max(shapes,key=len)[:,::-1]+[xx[0],yy[0]]
 lengths=np.linalg.norm(np.diff(contour,axis=0),axis=1)
 assert np.linalg.norm(contour[0]-contour[-1])<.01,contour[:2]
 return dict(h=float(z),perimeter=float(sum(lengths)),width=float(np.ptp(contour[:,0])),depth=float(np.ptp(contour[:,1])),skin=contour,curves=curves)
def run_one(s):
 muscle=dict(thigh=17.)
 a=slice_at(s,muscle)
 def error(k):return slice_at(s,dict(legfat=k))['perimeter']-a['perimeter']
 value=round(brentq(error,0,21,xtol=.025),2)
 labels={'reference':{},'frame':dict(pelvis=22,pdepth=8,tilt=-3.),'quad':muscle,'fat':dict(fat=1.62),'shift':dict(dist=1.),'subcutaneous':dict(legfat=value)}
 selected=[]
 for tag,settings in labels.items():
  key=s+tag
  rec=cycle(key,s,settings,'')
  sec=slice_at(s,settings)
  write(w/(key+'.json'),sec)
  rec['perimeter_band']=rec['perimeter'];del rec['perimeter']
  rec.update({k:v for k,v in sec.items() if k not in ('curves','skin')})
  selected.append(rec)
 return selected
def run():
 jobs=[];records={};groups={}
 with fu.ProcessPoolExecutor(max_workers=2) as pool:
  for seq in pool.map(run_one,'MF'):
   s=seq[0]['id'][0];records[s]=seq
   for group,tags in [('mass',['quad','subcutaneous']),('bone',['reference','frame']),('fat',['reference','fat','shift'])]:
    random.Random(154+len(tags)*13+ord(s)).shuffle(tags)
    groups[s+group]=[s+n for n in tags]
    for yaw in [0,90]:
     for f in [1,544] if group=='mass' else [1]:
      slots=[[s+n,f,yaw,0,0 if f==1 else -12,(667 if s=='M' else 625) if f==1 else 470,0] for n in tags]
      jobs.append([str(out/'knee'/(s+group+str(yaw)+'-'+str(f))),slots,477 if f==1 else 858,773,485])
 write(out/'knee'/'measurements.json',records)
 write(out/'knee'/'columns.json',groups)
 write(w/'knee-cases.json',jobs)
if __name__=='__main__':run()
