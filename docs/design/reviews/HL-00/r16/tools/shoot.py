from forms import *
jobs=[]
def add(n,frames,W,H,z,pix=350,y=0,x=0,pitch=0,light=0):
 jobs.append([str(out/'views'/n),[[k,f,t,x,y,z,pitch] for k,f,t in frames],W,H,pix,light])
def views(k,f,name,z=0):
 add(name,[(k,f,t) for t in [0,40,90,180]],995,1930,895,341)
 if z:add(name+'-face',[(k,f,t) for t in [0,40,90]],271,322,z,423)
def save(n='draft'):write(work/(n+'.json'),jobs)
if __name__=='__main__':
 for k in sys.argv[1:]:views(k,'base','trial-'+k,0 if k=='pilot' else 1529 if k.startswith('F') else 1640)
 save()
