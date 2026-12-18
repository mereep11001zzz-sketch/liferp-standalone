from field import *
def features(r,v):
 # Examples of persistent material coordinates. Default clay is left unchanged.
 x,y,z=v.T;a=np.array(r.j['elbow.L'])
 spot=G(x-a[0]-14,43)*G(z-a[2]+55,75)*S(-y,0,16)
 scar=spot*G(x-a[0]-13+.42*(z-a[2]+52),4)*G(z-a[2]+52,25)
 grain=.5+.5*np.sin(x*1.7+z*.63)*np.sin(y*2.1+z*.55)
 return {'pigment':.25+spot*.64,'grain':grain,'scar':scar,'rest_line':G(z-a[2]-5,5.)*G(x-a[0],39)*S(-y,0,21)}
def transient(v,q,t):
 # Signed local change of edge length. The value is recomputed per pose.
 i,j=np.concatenate([t[:,[0,1]],t[:,[1,2]],t[:,[2,0]]]).T
 dist=np.linalg.norm(v[i]-v[j],axis=1);use=dist>.6
 x=np.clip(np.linalg.norm(q[i]-q[j],axis=1)/np.maximum(.6,dist)-1,-.8,.8)
 return np.bincount(i,weights=x*use,minlength=len(v))/np.maximum(1.,np.bincount(i,weights=use,minlength=len(v)))
