from forms import *
import csv
rows=[]
for k in ['Mz','Fz']:
 d=work/k;r=load(d);q=np.load(d/'rest.npz');v=q['v'];t=q['t']
 seg=np.unique(np.sort(np.stack([t.ravel(),t[:,[1,2,0]].ravel()],1),1),axis=0)
 x,y,z=v[seg].mean(axis=1).T;x=abs(x);h=r.h;j=r.joint;kn=r.j['knee.L'][2]
 for name,mask,frames in [('axilla',(x>r.sp-54)&(x<r.sp+74)&(z>j-172)&(z<j-54),[0,4,8,15,19]),('belly',(x<100)&(y<0)&(z>h)&(z<h+230),[20,24,28,44,48,59]),('anterior',(abs(z-kn)<70)&(y<-30),[20,24,28,44,48,59]),('posterior',(abs(z-kn)<70)&(y>12),[20,24,28,44,48,59]),('lips',(x<35)&(abs(z-r.j['mouth'][2])<14)&(y<-65),[100,114,116,126,130,139])]:
  e=seg[mask];length=lambda a:norm(a[e[:,1]]-a[e[:,0]])
  L=length(v);valid=L>.8
  for f in frames:
   w=np.load(d/'pose'/('%03d.npz'%f))['v'];vals=length(w)[valid]/L[valid]
   rows.append([k,name,f,len(vals),*np.percentile(vals,[0,5,50,95,100])])
with (out/'data/strain.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('case site frame edges min p05 p50 p95 max'.split());w.writerows(rows)
