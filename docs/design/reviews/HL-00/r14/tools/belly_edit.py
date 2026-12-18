"""Pectoral muscle test preserving its sternal origin and tendon. Compare with the whole diameter edit."""
from pathlib import Path
import sys,bpy
sys.path.insert(0,str(Path(__file__).parent))
from native import *
sc=bpy.context.scene;sc.frame_set(1)
ob=sc.objects['Pectoralis.L']
a=np.empty(3*len(ob.data.vertices),'f');ob.data.vertices.foreach_get('co',a)
b=a.reshape((*ob['grid'],3)).copy()
v=b[:,:,1];x=b[:,:,0]*1000
b[:,:,1]+=.51*S(x,4,50)*S(x,160,112)*(v-v.mean(1)[:,None])
ob.data.vertices.foreach_set('co',b.ravel());ob.data.update()
export(w/sc['id']/'belly')
ob.data.vertices.foreach_set('co',a);ob.data.update()
