from sections import *
def body(k):
 s=k[0];r=load(k);T=[k,k+'Near',k+'Far']
 for name,i,a,w,h,z,x in [('neutral',0,41,885,1870,901,0),('shut',93,30,224,259,r.I,0),('joint',148,65,782,1144,522,0),('up',11,21,510,566,r.J-39,117)]:
  view(s+'-lod-'+name,[(key,'poses/%03d'%i,a) for key in T],w,h,z,469,x)
 for n in ['','s','t','r','m','f']:
  q=load(k+n);G=np.load(q.root/'skin.npz');v=G['v']
  data.append([k+n,np.ptp(v[:,2]),q.J,q.H,q.rib,q.D,q.sp,q.B,length(q.j['elbow.L']-q.j['shoulder.L']),length(q.j['knee.L']-q.j['hip.L']),*np.ptp(v,axis=0)])
 view(s+'-angles',[(k,'poses/%03d'%i,a)for i in [0,83,93,108,119]for a in [0,90]],271,342,r.I-13,294)
 view(s+'-load',[(k+'f','poses/%03d'%i,a)for a in [0,68]for i in [0,6,11,148]],904,1875,902,313)
 view(s+'-sphere',[(k,'grip%d'%i,a)for a in [-56,41] for i in [60,64,68,79]],220,266,r.j['wrist.L'][2]-58,296,r.j['wrist.L'][0]-24,-55)
 board([k,k+'m',k+'f'],['chest','52','abs'],s+'-full-cuts.png')
data=[]
for k in ['Mz','Fz']:body(k)
with (base/'data/people.csv').open('w',newline='')as f:
 c=csv.writer(f);c.writerow('key height shoulderZ hipZ halfRib halfDepth halfSC halfHip upperArm thigh span depth stature'.split());c.writerows(data)
flush('compare')
