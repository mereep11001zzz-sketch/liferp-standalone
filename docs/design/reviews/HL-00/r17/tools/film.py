from shoot import *
import subprocess as sp
spec={'lift':(0,20,26,1870,2040,900,596),'legs':(20,60,77,1150,1870,898,496),'hand':(60,100,104,272,303,0,464),'face':(100,140,28,277,313,0,498),'axilla':(0,20,30,800,735,0,530)}
def shot(n,i,k):
 lo,hi,yaw,W,H,z,pix=spec[n];r=models[k]
 x=0;y=0
 if n=='hand':x,y,z=r.j['wrist.L']+[-17,-12,-79]
 if n=='face':z=r.eye-10
 if n=='axilla':z=r.joint-124
 return [k,'pose/%03d'%i,yaw,x,y,z,0]
if 'encode' in sys.argv:
 for n in spec:
  sp.run([os.environ['HLFF'],'-y','-v','error','-framerate','10','-i',str(work/n/'%03d.png'),'-an','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',str(out/'motion'/(n+'.mp4'))],check=True)
else:
 models={k:load(work/k) for k in ['Mz','Fz']}
 for n,(lo,hi,yaw,W,H,z,pix) in spec.items():
  (work/n).mkdir(exist_ok=True)
  for i in range(lo,hi):jobs.append([str(work/n/('%03d'%(i-lo))),[shot(n,i,k) for k in models],W,H,pix])
  for k in models:
   ids=dict(lift=[0,4,8,14,19],legs=[20,24,28,44,48,54,59],hand=[60,64,76,86,90,99],face=[100,103,114,116,127,130,139],axilla=[0,4,8,15])[n]
   jobs.append([str(out/'views'/(k[0]+'-'+n+'-strip')),[shot(n,i,k) for i in ids],W,H,379])
   if n=='face':
    for angle in (0,90):jobs.append([str(out/'views'/(k[0]+'-express'+str(angle))),[[p,q,angle,*u] for p,q,y,*u in [shot(n,i,k) for i in ids]],W,H,404])
 save('film')
