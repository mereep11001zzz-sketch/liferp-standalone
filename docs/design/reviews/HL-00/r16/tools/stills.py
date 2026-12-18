from shoot import *
def layers(k):
 d=work/k;r=load(d);group={}
 for n,p in r.parts.items():
  if p['op']<0:continue
  idx=[0,3,4,6,5,7][p['layer']]
  v,t,j=group.setdefault(idx,[[],[],[0]])
  a=p['v'];v.append(a.reshape(-1,3));t.append(closed(*a.shape[:2])+j[0]);j[0]+=a.size//3
 data={}
 for i in [3,4,7,6,5]:
  if i not in group:continue
  v,t,j=group[i];data['v'+str(i)]=np.vstack(v);data['t'+str(i)]=np.vstack(t)
  if i in [3,4]:np.savez(d/('s%d.npz'%i),**data)
 g=np.load(d/'base.npz')
 np.savez(d/'s5.npz',v5=g['v'],t5=g['t'][:,::-1])
 np.savez(d/'support.npz',**data)
 s=k[0]
 for n,t in [('front',0),('profile',90),('three',36),('back',180)]:
  add(s+'-'+n,[(k,'portrait',t)],865,1880,902,920)
 for n,t in [('layers',18),('cross',90)]:
  add(s+'-'+n,[(k,x,t) for x in ['s3','s4','s5','portrait']],880,1880,902,565)
 add(s+'-face',[(k,'portrait',i) for i in [0,43,90,157]],262,328,r.eye-12,581)
 add(s+'-head',[(k,x,31) for x in ['s3','s4','support','portrait']],262,328,r.eye-12,469)
 add(s+'-light',[(k,'portrait',i) for i in [0,36,90,180]],865,1880,902,468,light=1.9)
 add(s+'-anterior',[(k,x,0) for x in ['s3','s4','support','portrait']],674,847,r.joint-304,523)
for k in ['Mz','Fz']:layers(k)
add('overview',[(k,'portrait',0) for k in ['Mz','Fz']],848,1880,901,715)
save('still')
