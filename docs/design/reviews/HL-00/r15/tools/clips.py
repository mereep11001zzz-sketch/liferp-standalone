from display import *
from timeline import faceframes
import subprocess
root=out/'motion'
jobs=[]
def cycle(a):
 z=[1,*range(a+1,a+9),a+10]
 return z+[z[-1]]*3+z[-2::-1]
def show(n,seq,func):
 d=w/n;d.mkdir(exist_ok=True)
 for i,f in enumerate(seq):
  filename=d/('%03d'%i)
  if 'encode' not in sys.argv:jobs.append([str(filename)]+func(f,i))
 if 'encode' in sys.argv:
  subprocess.run([os.environ['HLFF'],'-v','error','-y','-framerate','10','-i',str(d/'%03d.png'),'-an','-vf','pad=ceil(iw/2)*2:ceil(ih/2)*2','-pix_fmt','yuv420p','-c:v','libx264','-crf','15','-movflags','+faststart',str(root/(n+'.mp4'))],check=True)
def pair(f,z,cam,cut,zone,width,height,cy=0,delta=90):
 a=[]
 for s in 'MF':
  code=stage(s,f,cut,zone)
  a.append([s,code,cam,0,cy,z-(delta if s=='F' else 0),0])
 return [a,width,height,438]
show('face',faceframes,lambda f,i:pair(f,1570,28,5,'head',236,248,-21))
show('mouth',faceframes,lambda f,i:pair(f,1554,81,5,'head',254,229,-25))
show('chest',cycle(80)+cycle(106),lambda f,i:pair(f,1270,32,3 if i<22 else 5,'chest',790,635,0,84))
show('knee',cycle(482)+cycle(534),lambda f,i:pair(f,480,86,1 if i<22 else 3,'legs',620,586,-96,24))
show('whole',cycle(410)+cycle(482)+cycle(534),lambda f,i:pair(f,856,0 if i<22 else 62,3,'all',1170,1840,0,0))
show('abdomen',range(42),lambda f,i:[[['F'+p,'skin',77*np.sin(i*np.pi/41)**2,0,-73,950,0] for p in 'UWV'],390,383,324])
show('lids',faceframes,lambda f,i:[[['F','lids%d-%d'%(f,n),0,0,-76,1503,0] for n in [1,2,4]],112,49,379])
if 'encode' not in sys.argv:(w/'clips.json').write_text(json.dumps(jobs))
