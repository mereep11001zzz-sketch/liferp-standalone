from field import *
from skimage.measure import find_contours
import trimesh
def cuts(s,h):
 r=load(w/s)
 curves=[]
 xx=np.arange(-356,357,.7);yy=np.arange(-193,185,.7)
 for key,a in r.items.items():
  if a['op']!=0 or not (a['v'][:,:,2].min()<=h<=a['v'][:,:,2].max()):continue
  g=Field([xx,yy,[h]])
  g.sample(dict(a,coat=0))
  for c in find_contours(g.d[0],0):
   curves.append([a['layer'],key,np.round(c[:,::-1]*.7+[-356,-193],2).tolist()])
 for ver in ['outer','edit']:
  q=np.load(w/s/(ver+'.npz'));m=trimesh.Trimesh(q['v'],q['t'],process=False)
  cut=m.section(plane_origin=[0,0,h],plane_normal=[0,0,1])
  for a in cut.discrete:curves.append([ver,'Skin',a[:,:2].round(3).tolist()])
 return sorted(curves,key=lambda q:['soft','muscle','fat','tendon','bone','edit','outer'].index(q[0]))
for s in 'MF':
 h=1304 if s=='F' else 1388
 write(w/(s+'-slice.json'),[cuts(s+"base",h-d) for d in (65,155)])
