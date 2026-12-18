from display import *
from patch import abdomen_panel,eyelid
import csv,trimesh
from timeline import faceframes
rt=out/'exports';rt.mkdir(exist_ok=True)
def dump(n,v,t):
 mesh=trimesh.Trimesh(v[:,[0,2,1]]*[.001,.001,-.001],t,process=False)
 b=mesh.export(file_type='glb')
 (rt/(n+'.glb')).write_bytes(b)
 reload=trimesh.load(rt/(n+'.glb'),force='mesh',process=False)
 assert np.array_equal(reload.faces,t) and np.max(abs(mesh.vertices-reload.vertices))<.000001
def skin(k):
 data,m=read(k);h=m['anchors']['root'][2];d={n:v for n,(_,v,t) in data.items()}
 v,t=abdomen_panel(d,h)
 np.savez(w/k/'skin.npz',v=v,t=t)
 dump(k,*abdomen_panel(d,h,2))
def measure():
 stats=[];jobs=[]
 for s in 'MF':
  h=833 if s=='F' else 887
  for p in ['','U','V','W','Y']:skin(s+p)
  for a in [0,42,86]:
   jobs.append(plate(s+'-bare'+str(a),[(s+p,'skin') for p in 'YWUV'],402,372,h+113,a,417,-79))
  for step in [1,2,4]:
   frames=[];motion=[]
   for f in faceframes:
    d,m=read(s,f);data={k:v for k,(_,v,t) in d.items()}
    pieces=[];tris=[];count=0
    for tag in ['.L','.R']:
     globe=np.array(m['anchors']['eye'+tag]);lids=[]
     for word in ['Upper','Lower']:
      n=word+' tarsal support'+tag
      v,t=eyelid(data,n,step)
      mesh=trimesh.triangles.closest_point(v[t],np.tile(globe,(len(t),1)))
      clearance=np.linalg.norm(mesh-globe,axis=1).min()-12.05
      pieces.append(v);tris.append(t+count);count+=len(v)
      lids.append((v[:(64//step+1)],clearance))
     edge=np.linalg.norm(lids[0][0]-lids[1][0],axis=1)
     stats.append([s,f,tag,step,len(edge),edge.min(),edge.max(),lids[0][1],lids[1][1]])
    v=np.vstack(pieces);t=np.vstack(tris);motion.append(v);frames.append(f)
    if True:
     eyes=[];it=[];off=0
     for tag in ['.L','.R']:
      _,a,b=d['Globe'+tag];eyes.append(a);it.append(b+off);off+=len(a)
     np.savez(w/s/('lids%d-%d.npz'%(f,step)),v=v,t=t,v1=np.vstack(eyes),t1=np.vstack(it))
   if step>1:
    dump(s+'eye'+str(step),motion[0],t)
    np.savez_compressed(rt/(s+'eye'+str(step)+'.npz'),frames=frames,triangles=t,positions=motion)
  for f in [150,174,208]:jobs.append(plate(s+'-eye'+str(f),[(s,'lids%d-%d'%(f,n)) for n in [1,2,4]],112,49,1503 if s=='F' else 1593,0,455,-78))
 with open(out/'data'/'margins.csv','w',newline='') as fp:
  a=csv.writer(fp);a.writerow(['s','frame','side','stride','stations','minGap','maxGap','upperClear','lowerClear']);a.writerows(stats)
 (w/'panel.json').write_text(json.dumps(jobs))
if __name__=='__main__':measure()
