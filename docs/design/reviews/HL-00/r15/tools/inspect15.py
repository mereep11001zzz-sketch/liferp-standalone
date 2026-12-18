import bpy,numpy as np,sys,csv,os,json
from pathlib import Path
from mathutils.bvhtree import BVHTree
from mathutils import Vector
sys.path.insert(0,str(Path(__file__).parent))
out=Path(__file__).resolve().parent.parent
w=Path(os.environ['HLW'])
def read(k,f):
 with np.load(w/k/(str(f)+'.npz')) as z:
  v=z['vertices'];t=z['triangles'];return {n:(a,v[b:b+c],t[d:d+e]-b) for n,(a,b,c,d,e) in json.loads(str(z['spec'])).items()},json.loads(str(z['meta']))
rows=[]
for k in 'MF':
 for f in ([1,90,116,420,492,544,158,174,188,208,214,226] if sys.argv[-1]!='intermediate' else [*range(150,227,2)]+[i+j for i in (80,106,410,482,534) for j in range(1,9)]):
  obj,m=read(k,f);trees={}
  def tree(n):
   if n not in trees:
    _,v,t=obj[n];trees[n]=BVHTree.FromPolygons(v,t,all_triangles=True)
   return trees[n]
  def pair(a,b):
   hits=tree(a).overlap(tree(b));v=obj[a][1];ids=np.linspace(0,len(v)-1,min(200,len(v))).astype(int)
   vals=[tree(b).find_nearest(co)[-1] for co in v[ids]]
   rows.append([k,f,a,b,len(hits),round(min(vals),4)])
  for tag in ['.L','.R']:
   def match(a,b):pair(a+tag,b+tag)
   if f in [1,90,116] or f<120:
    for a,b in [('Clavicle','Acromion'),('Glenoid','Humeral head'),('Pectoral tendon','Humerus'),('Pectoral fan','Humerus'),('Pectoral fan','Pectoral tendon'),('Deltoid tendon','Humerus'),('Pectoral fan','Prepectoral fat'),('Clavicle','Humeral head'),('Glenoid','Scapular blade'),('Pectoral fan','Rib 04'),('Pectoral fan','Rib 06')]:match(a,b)
   if f in [1,420,492,544] or f>400:
    for a,b in [('Iliac fan','Femoral head'),('Patella','Patellar ligament'),('Patella','Quadriceps tendon'),('Patellar ligament','Tibia'),('Patella','Femur'),('Patella','Tibia'),('Patella','Condyle1'),('Patella','Condyle-1'),('Rectus femoris','Femur'),('Vastus lateralis','Femur'),('Biceps femoris','Femur'),('Semitendinosus','Femur'),('Adductor','Femur'),('Femur','Tibia'),('Condyle-1','Tibia'),('Condyle1','Tibia')]:match(a,b)
   if f==1 or 150<=f<=226:
    for a,b in [('Globe','Upper tarsal support'),('Globe','Lower tarsal support'),('Globe','Orbital walls'),('Globe','Maxilla'),('Globe','Malar fat'),('Globe','Frontal process'),('Globe','Upper orbicularis'),('Upper vermilion','Lower vermilion'),('Lower vermilion','Lower arch')]:
     if b=='Lower arch':b='Dental arch 1'
     match(a,b)
    for side in ['Upper','Lower']:
     v=obj[side+' tarsal support'+tag][1];x=v[:65]
     if side=='Upper':a=x
     else:
      gap=np.linalg.norm(x-a,axis=1);rows.append([k,f,'Lid margin'+tag,'65 lanes',round(float(gap.max()),5),round(float(gap.min()),5)])
   if f==1:
    for i in range(1,8):pair('Costal cartilage %02d'%i+tag,'Sternum')
  if f==1:
   for i in range(4):pair('Rectus '+str(i)+'.L','Subcutaneous trunk')
with (out/'data'/(sys.argv[-1]+'.csv')).open('w',newline='') as fp:
 wr=csv.writer(fp);wr.writerow(['adult','F','a','b','trianglePairs_or_maxLidGap','sampleMin']);wr.writerows(rows)
print(len(rows))
