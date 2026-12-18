"""Replace commands of one kind, carrying a full history from the start of each take."""
from takes import *
import shutil
from concurrent.futures import ProcessPoolExecutor
def part(k):
 r=getbody(k,bind='reach' in kinds);folder=w/k
 controls=read(folder/'commands.json');data=read(folder/'trace.json')
 with (out/'data'/(k+'-motion.csv')).open() as fp:rows=list(csv.DictReader(fp))
 last=None;before=None
 for row in rows:
  fs=row['frame'];a=controls[fs]
  if a['kind'] not in kinds:continue
  p,ext,m,b,mask=pose(r,a)
  if mask is not None and last is not None and (mask&last).any():m['slide']=float(np.linalg.norm((before-p)[mask&last,:2],axis=1).max())/2
  if (not a.get('amount',1) and not a.get('spread') and a['kind']!='sit') or a['kind']=='face' and not sum(a[q] for q in ['smile','jaw','blink']):m['reset']=float(np.linalg.norm(p-r.v,axis=1).max())
  last=mask;before=p;row.update(m);data[fs]=b
  np.save(folder/'motion'/fs,p.astype('f'))
  if ext:np.savez(folder/'props'/fs,**ext)
 write(folder/'trace.json',data);write(out/'data'/(k+'-trace.json'),data);store(out/'data'/(k+'-motion.csv'),rows)
 print('updated',k,flush=True)
kinds=sys.argv[1].split(',')
if __name__=='__main__':
 with ProcessPoolExecutor(3) as pool:list(pool.map(part,sys.argv[2:]))
