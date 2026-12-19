from compare import *
from PIL import Image,ImageDraw
def sheet(k):
 d=work/k;r=load(d);s=k[0];old=work/(s+'a')
 # Same section plane through the same joints; no reprojection to a new apparent surface.
 for view in ('shoulder','bridge'):
  img=Image.new('RGB',(2120,1032),'#263847');pen=ImageDraw.Draw(img)
  colors=['#FFD797','#CEEAF4']
  for row,value in enumerate(([-42,0,42] if view=='shoulder' else [125,160,202])):
   for col,i in enumerate([0,4,8,19] if view=='shoulder' else [0,9,21,31]):
    for offset,source in enumerate([old,d]):
     a=np.load(source/('pose' if view=='shoulder' else 'hip')/('%03d.npz'%i))
     profile=plane(a['v'],a['t'],value if view=='shoulder' else r.h-value,1 if view=='shoulder' else 2)
     for seg in profile:
      if view=='shoulder':pts=[(x-176,r.joint-z-78) for x,y,z in seg]
      else:pts=[(x,-y-111) for x,y,z in seg]
      if all(abs(x)<252 and abs(y)<166 for x,y in pts):
       pen.line([(530*col+265+x,344*row+172+y) for x,y in pts],colors[offset],width=4 if not offset else 2)
  img.save(out/'views'/(s+'-'+view+'Cuts.png'))
 add(s+'-organs',[(k,n,18) for n in ['s3','s4','support','portrait']],890,1880,902,567)
 add(s+'-cuff',[(k,n,36) for n in ['s3','s4','support','portrait']],574,561,r.joint-132,496,x=122)
 add(s+'-jointFocus',[(k,n,23) for n in ['s3','s4','support','portrait']],480,535,r.h-105,486)
for k in ('Mz','Fz'):sheet(k)
save('cutaway')
