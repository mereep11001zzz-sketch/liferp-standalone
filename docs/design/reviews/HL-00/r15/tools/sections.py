from structure import *
from PIL import Image,ImageDraw,ImageFont
def section(data,axis,plane,C,extent,A=650,limit=5):
 # Exact line segments between the plane and each triangle. No projected silhouettes.
 img=Image.new('RGB',(A,A),'#f3f2ef');g=ImageDraw.Draw(img)
 axes=[[1,2],[0,2],[0,1]][axis]
 for name,(k,v,t) in sorted(data.items(),key=lambda h:-h[1][0]):
  if k>limit and k!=6:continue
  p=v[:,axis]-plane
  if p.min()>0 or p.max()<0:continue
  t=t[(p[t].min(1)<0)&(p[t].max(1)>=0)]
  a=t.flatten();b=np.roll(t,1,axis=1).flatten();idx=(p[a]<0)!=(p[b]<0);a,b=a[idx],b[idx]
  x=v[a]+(v[b]-v[a])*(p[a]/(p[a]-p[b]))[:,None]
  q=(x[:,axes]-C)*np.array([1,1 if axis==2 else -1])*A/extent+A/2
  color=['#243245','#79572c','#568483','#c5442f','#de9316','#367abb','#443b7a'][k]
  for x,y in q.reshape(-1,2,2):g.line([tuple(x),tuple(y)],fill=color,width=2)
 g.line((25,A-25,25+(10 if extent<250 else 50)*A/extent,A-25),fill='#172539',width=4)
 return img
def table(ims,path):
 W,H=ims[0][0].size;F=Image.new('RGB',((W+6)*len(ims[0]),(H+6)*len(ims)),'white')
 for i,row in enumerate(ims):
  for j,t in enumerate(row):F.paste(t,(j*(W+6),i*(H+6)))
 F.save(out/'views'/(path+'.png'))
if __name__=='__main__':
 for s in 'MF':
  j=1304 if s=='F' else 1388;h=833 if s=='F' else 887
  m=[read(k)[0] for k in (s+'14',s)]
  for n,ax,p,c,d in [('skull',2,j+205.1,[0,-27],217),('ribs',2,j-123.5,[0,-12],456),('abd',2,h+184.5,[0,0],362),('pelvis',2,h+24.1,[0,0],401),('leg',2,h-193.5,[102,0],218)]:
   table([[section(x,ax,p,c,d,505,b) for b in [1,3,5]] for x in m],s+'-section-'+n)
  table([[section(read(s,f)[0],0, (93 if s=='F' else 95)+7.5,[-11 if f==1 else -177 if f==492 else -212,455],290,506) for f in (1,492,544)]],s+'-sagittal')
