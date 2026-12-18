"""Local outer surfaces only. These routines are also called from Blender."""
import numpy as np
def grid(a,b):
 m,n=a.shape[:2];q=np.arange(m*n).reshape(m,n)
 f=np.stack([q[:-1,:-1],q[:-1,1:],q[1:,1:],q[1:,:-1]],axis=2).reshape(-1,4)
 v=a.reshape(-1,3);t=np.vstack([f[:,[0,1,2]],f[:,[0,2,3]]])
 if b:t=t[:,::-1]
 return v.astype('f'),t.astype('i')
def abdomen_panel(data,root,step=1):
 v=data['Subcutaneous trunk'].reshape(2,127,181,3)
 z=v[0,:,90,2]-root
 i=np.flatnonzero((z>=-20)&(z<=255));m=v[1,i,65:116].copy()
 norm=np.cross(np.gradient(m,axis=1),np.gradient(m,axis=0))
 m+=1.34*norm/np.maximum(np.linalg.norm(norm,axis=-1,keepdims=True),.0001)
 return grid(m[np.unique(np.r_[np.arange(0,len(m),step),len(m)-1])][:,::step],False)
def eyelid(data,name,step=1):
 p=data[name].reshape(2,10,65,3)[1].copy()
 # thickness forward of the tarsal plate, retaining both canthi and shared edge
 p[:,:,1]-=.49
 return grid(p[np.unique(np.r_[np.arange(0,10,step),9])][:,::step],name.startswith('Lower')!=name.endswith('.R'))
def rebuild():
 import bpy
 sc=bpy.context.scene
 data={}
 for n in ['Subcutaneous trunk']+[side+' tarsal support'+tag for side in ['Upper','Lower'] for tag in ['.L','.R']]:
  ob=sc.objects[n];q=np.empty(3*len(ob.data.vertices),'f')
  ob.data.vertices.foreach_get('co',q);T=np.array(ob.matrix_world)
  data[n]=(q.reshape(-1,3)@T[:3,:3].T+T[:3,3])*1000
 v,_=abdomen_panel(data,sc['hip_mm']);skin=sc.objects['Abdominal sample'];skin.data.vertices.foreach_set('co',(v*.001).ravel());skin.data.update()
 for n in list(data)[1:]:
  v,_=eyelid(data,n);m=sc.objects['Margin '+n].data
  m.vertices.foreach_set('co',(v*.001).ravel())
  if m.shape_keys:m.shape_keys.key_blocks[0].data.foreach_set('co',(v*.001).ravel())
  m.update()
 print('R15 | Rest panels regenerated')
if __name__=='__main__':rebuild()
