from anatomy import *
import moderngl as gl,psutil,csv,subprocess
from time import perf_counter_ns as ticks
root=base/'data'
pid=psutil.Process()
def vram():
 return int(subprocess.check_output(['nvidia-smi','--query-gpu=memory.used','--format=csv,noheader,nounits'],creationflags=subprocess.CREATE_NO_WINDOW).splitlines()[0])
def mem():return round(pid.memory_info().rss/2**20,1)
before=vram();t0=ticks()
ctx=gl.create_standalone_context(require=330);display=ctx.simple_framebuffer((1280,720));display.use();ctx.enable(gl.DEPTH_TEST)
shader=ctx.program(vertex_shader="""#version 330
in vec3 a;in vec3 b;in float number;uniform float blend;
out vec3 p;
void main(){
 p=mix(a,b,blend);
 vec2 cell=vec2(mod(number,16.)+.5,floor(number/16.)+.5);
 gl_Position=vec4((cell+vec2(p.x,(p.z-901.)*.90)/1900.)/vec2(8.,4.)-1.,p.y/2200.,1.);
}""",fragment_shader="""#version 330
in vec3 p;out vec4 color;
void main(){vec3 n=normalize(cross(dFdx(p),dFdy(p)));color=vec4(vec3(.48+.35*dot(n,normalize(vec3(-.2,-.9,.45)))),1.);}
""")
cold={'gpu':ctx.info['GL_RENDERER'],'api':ctx.info['GL_VERSION'],'setupMs':(ticks()-t0)*1e-6,'vramBefore':before,'rssBefore':mem()}
banks={};files=[0,3,6,9,11,9,6,3,0,24,28,24,0,144,148,144]
def loadbank(k):
 t=ticks();d=work/k
 # Upload only the bakes of the two outer mesh objects. No tissue volumes.
 pos={}
 for i in sorted(set(files)):
  q=np.load(d/('poses/%03d.npz'%i))
  pos[i]=ctx.buffer(np.vstack([q['v'],q['v1']]).astype('f').tobytes())
 inds=ctx.buffer(np.vstack([q['t'],len(q['v'])+q['t1']]).astype('i').tobytes())
 slot=ctx.buffer(reserve=128*4)
 banks[k]=(slot,[ctx.vertex_array(shader,[(pos[i],'3f','a'),(pos[j],'3f','b'),(slot,'1f/i','number')],inds)for i,j in zip(files,files[1:]+files[:1])])
 ctx.finish();cold[k]=[(ticks()-t)*1e-6,len(q['v'])+len(q['v1']),sum(a.size for a in pos.values())+inds.size+slot.size]
for k in ['MzNear','MzFar','FzNear','FzFar']:loadbank(k)
cold['vramLoaded']=vram();cold['rssLoaded']=mem()
def bench(n,hidden,types,mode):
 ids=np.arange(n+hidden);catalog=(ids%types)*2+(ids>=4);src=catalog.copy();frames=[];ts=ctx.query(time=True)
 for i in range(-9,128):
  tic=ticks()
  if mode=='one' and i==64:catalog[3]^=2
  if mode=='swap' and i==64:catalog[:n]^=2
  visible=ids<n
  step=i%64
  with ts:
   display.clear(.15,.18,.21)
   shader['blend']=step%4/4.
   for b,(buf,mesh) in enumerate(banks.values()):
    use=ids[visible&(catalog==b)]
    if len(use):
     buf.write(use.astype('f').tobytes())
     mesh[step//4].render(instances=len(use))
  submit=ticks()
  ctx.finish();gpu=ts.elapsed/1e6
  frames.append([(submit-tic)/1e6,gpu,(ticks()-tic)/1e6])
 if mode=='one':assert np.array_equal(np.where(src!=catalog)[0],[3])
 if len(out)==0:
  cold['firstFrame']=frames[0]
  from PIL import Image
  Image.frombytes('RGB',display.size,display.read(components=3)).transpose(Image.Transpose.FLIP_TOP_BOTTOM).save(base/'views/draw.png')
 warm=np.array(frames[9:])
 return [n,hidden,types,mode,*frames[0],*np.percentile(warm,[50,95,99,100],axis=0).ravel(),*warm[64],mem(),pid.memory_info().peak_wset/2**20]
out=[]
for a in [(128,0,2,'steady'),(1,0,1,'steady'),(16,0,1,'steady'),(16,128,1,'steady'),(16,1024,1,'steady'),(64,0,1,'steady'),(128,0,1,'steady'),(128,0,2,'one'),(128,0,2,'swap')]:
 row=bench(*a);out.append(row);print(a,row[-7:],flush=True)
cold['vramEnd']=vram()
save(root/'cold.json',cold)
with (root/'frames.csv').open('w',newline='')as file:
 wr=csv.writer(file);wr.writerow(['visible','offscreen','types','event']+[n+'_'+m for n in ['first','p50','p95','p99','max','frame64']for m in ['submit','GPU','wall']]+['RSS','peakRSS']);wr.writerows(out)
