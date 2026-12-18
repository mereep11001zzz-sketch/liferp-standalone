from field import *
import secrets
jobs=[];views=out/'views';order=read(out/'data'/'order.json')
def part(n,x):
 v=[];t=[];m=0
 for k,q in x.items():
  if q['layer']!=n:continue
  a=q['v'];I,J,_=a.shape;v.append(a.reshape(-1,3))
  idx=np.arange(I*J).reshape(I,J)+m
  for p,j,b,c in [(idx[:-1],np.roll(idx[:-1],-1,1),idx[1:],np.roll(idx[1:],-1,1))]:
   t.extend([np.stack(x,-1).reshape(-1,3) for x in [(p,j,c),(p,c,b)]])
  m+=I*J
 return np.vstack(v),np.vstack(t).astype('i')
for s in ('M','F'):
 k=s+'base';a=load(w/k);D={};slots=[]
 for num,(layer,palette) in enumerate([('bone',5),('muscle',2),('tendon',6),('soft',7),('fat',3)]):
  v,t=part(layer,a.items)
  D['v'+str(palette)]=v;D['t'+str(palette)]=t
  if num in [0,2,4]:
   name='layer'+str(num);np.savez(w/k/(name+'.npz'),**D);slots.append([k,name,28,0,0,855,0])
 slots.append([k,'@1',28,0,0,855,0])
 jobs.append([str(views/f'layers-{s}'),slots,761,1820,431])
 for index,labels in [('11',['span','deep','base']),('12',['forelimb','base','pelvis'])]:
  name=s+index
  if name not in order:order[name]=[s+x for x in secrets.SystemRandom().sample(labels,3)]
  for yaw in (0,90,180):
   jobs.append([str(views/('set-'+name+'-'+str(yaw))),[[x,228000,yaw,0,0,865,0] for x in order[name]],850,1830,480])
 for f,yaw,x,y,z,width,h in [(1,25,0,0,862,871,1840),(158,33,0,0,1569-90*(s=='F'),241,285),(276,-47,301-29*(s=='F'),-43,771-52*(s=='F'),213,245),(544,57,0,0,720,940,1590),(116,32,0,0,1260-84*(s=='F'),1240,1080),(768,65,0,-215,931,1230,1990)]:
  jobs.append([str(views/f'lod-{s}-{f}'),[[k,x1+str(f),yaw,x,y,z,0] for x1 in ['@','near','far']],width,h,511])
 for person in [s+'A',s+'B']:
  jobs.append([str(views/f'lod-{person}'),[[person,x1+'492',42,0,0,760,0] for x1 in ['@','near','far']],960,1600,472])
write(out/'data'/'order.json',order)
write(w/'extra-plates.json',jobs)
