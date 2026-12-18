from structure import *
def stage(k,f,cut=5,zone='all'):
 d=w/k;dst=d/f'{f}_{cut}_{zone}.npz'
 obj,meta=read(k,f)
 groups={};h=1503 if k.startswith('F') else 1593
 for name,(layer,v,t) in obj.items():
  if layer>cut and not (layer==6 and cut==5):continue
  if zone=='head' and v[:,2].max()<h-120:continue
  if zone=='chest' and (v[:,2].max()<h-525 or v[:,2].min()>h-120):continue
  if zone=='belly' and (v[:,2].max()<h-783 or v[:,2].min()>h-290 or abs(v[:,0].mean())>190):continue
  if zone=='legs' and (v[:,2].min()>h-520 or abs(v[:,0].mean())>174):continue
  slot={1:3,2:7,3:4,4:5,5:6,6:0}[layer]
  a,b,m=groups.setdefault(slot,[[],[],0]);a.append(v);b.append(t+m);groups[slot][2]+=len(v)
 z={}
 for slot,(a,b,_) in groups.items():
  z['v'+str(slot)]=np.vstack(a);z['t'+str(slot)]=np.vstack(b)
 np.savez(dst,**z)
 return dst.stem
def plate(n,items,width,height,z,yaw,pix=425,cy=0,cx=0):
 return [str(out/'views'/n),[[k,i,yaw,cx,cy,z,0] for k,i in items],width,height,pix]
def compare(s,zone,angles):
 h=1503 if s=='F' else 1593
 W,H,z={'all':(908,1860,846),'head':(273,285,h+4),'chest':(580,478,h-300),'legs':(505,805,h-882),'belly':(432,512,h-535)}[zone]
 jobs=[]
 for i in (1,3,5):
  ids=[(k,stage(k,1,i,zone)) for k in [s+'14',s]]
  for angle in angles:jobs.append(plate(s+zone+str(i)+'-'+str(angle),ids,W,H,z,angle))
 return jobs
if __name__=='__main__':
 jobs=[]
 for s in 'MF':
  for zone in sys.argv[1:]:jobs+=compare(s,zone,[0,42,90])
 (w/'draft.json').write_text(json.dumps(jobs))
