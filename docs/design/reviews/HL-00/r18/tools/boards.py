from anatomy import *
jobs=[]
def view(name,slots,w,h,z,px=436,x=0,y=0,pitch=0,light=0):
 jobs.append([str(base/'views'/name),[[k,f,angle,x,y,z,pitch] for k,f,angle in slots],w,h,px,light])
def flush(n):save(work/(n+'.json'),jobs)
if __name__=='__main__':
 for s in ['M','F']:
  r=load(s+'p')
  for y in [0,68]:
   view(s+'-start'+str(y),[(s+i,'base',y)for i in ['p','pm','pf','pmf','ph']],787,793,r.J-236,423)
 flush('pilot')
