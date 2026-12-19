from boards import *
for k in ['Mz','Fz']:
 r=load(k)
 view(k+'test',[(k,'base',a)for a in [0,42,90,180]],890,1860,901,365)
 view(k+'head',[(k,'base',a)for a in [0,45,90]],211,285,r.I,360)
flush('look')
