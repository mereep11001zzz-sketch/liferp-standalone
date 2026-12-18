from motion import *
from compare import plane
from PIL import Image,ImageDraw
from scipy.spatial import cKDTree
def check(k):
 r=load(work/k);d=work/k
 track=json.loads((out/'data'/(k+'-pivots.json')).read_text())
 stat=[]
 for arm,ids in [(True,[0,4,8,15,19]),(False,[20,24,28,44,48])]:
  sheet=Image.new('RGB',(2450,628),'#213545');draw=ImageDraw.Draw(sheet)
  for col,i in enumerate(ids):
   name,u,mark=track[str(i)];points=np.array(mark['.L']);g=np.load(d/'pose'/('%03d.npz'%i))
   def render(P,t,color):
    l,c,y,mag=(1,181,r.joint-50,1.06) if arm else (0,-125,458,1.07)
    cut=-12 if arm else points[1,0]
    for edge in plane(P,t,cut,l):
     pts=[((v[1-l]-c)*mag+245+490*col,301-(v[2]-y)*mag) for v in edge]
     if all(490*col+3<x<490*(col+1)-3 and 3<z<625 for x,z in pts):draw.line(pts,fill=color,width=4)
   render(g['v'],g['t'],'#F1F4EF')
   if arm:
    A,E,SC,AC=[r.j[x+'.L'] for x in ('shoulder','elbow','SC','AC')]
    def clav(q):return spin(q,SC,a(-.03,-.21,.075),u)
    def blade(q):return spin(q,AC,a(-.135,-.39,-.04),u)+points[4]-AC
    def hum(q):return spin(q,A,align(E-A,points[1]-points[0]))+points[0]-A
    stat.append(dict(frame=i,ACgap=norm(clav(AC)-blade(AC)),GHgap=norm(blade(A)-hum(A))))
    fun={'Clavicle':clav,'Scapula':blade,'Acromial arch':blade,'Humeral head':hum,'Humerus':hum}
   else:
    H,K,D=[r.j[n+'.L'] for n in ('hip','knee','ankle')]
    a1=align(K-H,points[1]-points[0]);a2=align(D-K,points[2]-points[1])
    def bend(q):return spin(q,K,a1)+points[1]-K
    def shin(q):return spin(q,K,a2)+points[1]-K
    def pat(q):return spin(q,K,a1*.51+a2*.49)+points[1]-K+a(0,-3*u,-6*u)
    fun={'Femur':bend,'Condyle1':bend,'Condyle-1':bend,'Tibia':shin,'Fibula':shin,'Patella':pat}
    P=pat(r.j['patella.L'])
    stat.append(dict(frame=i,patella=P,nearestSurfaceVertex=cKDTree(g['v']).query(P)[0]))
   for n,fn in fun.items():
    q=r.parts[n+'.L']['v'];render(fn(q.reshape(-1,3)),closed(*q.shape[:2]),'#FFBF58' if n!='Patella' else '#74E8C0')
  sheet.save(out/'views'/(k[0]+'-joint'+('Arm' if arm else 'Leg')+'.png'))
 write(out/'data'/(k+'-joint.json'),stat)
for k in ['Mz','Fz']:check(k)
