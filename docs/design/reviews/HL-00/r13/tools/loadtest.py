"""Standalone Windows OpenGL test. No authoring dependency or application window."""
import os,moderngl as gl,numpy as np,psutil,time,sys,json,subprocess,hashlib,csv
from pathlib import Path
out=Path(os.environ['HL13']);root=out/'runtime';clock=time.perf_counter_ns
ctx=gl.create_standalone_context(require=330)
fbo=ctx.simple_framebuffer((1280,720));fbo.use();ctx.enable(gl.DEPTH_TEST)
pr=ctx.program(vertex_shader="""#version 330
in vec3 base;
in vec3 delta;
out vec3 p;
uniform vec2 slot;
void main(){
 p=base+delta;
 gl_Position=vec4(slot+vec2(p.x*.000129,(p.z-935.)*.00023),p.y*.00087,1.);
}""",fragment_shader="""#version 330
in vec3 p;
out vec4 color;
void main(){
 vec3 n=normalize(cross(dFdx(p),dFdy(p)));
 float light=.43+.54*max(0.,dot(n,normalize(vec3(-.3,-.72,.57))));
 color=vec4(vec3(.92,.91,.89)*light,1.);
}""")
class Person:
 def __init__(self,k,level):
  self.state=dict(np.load(root/k/'state.npz'))
  a=dict(np.load(root/k/(level+'.npz')))
  self.delta=np.ascontiguousarray(a['delta'].astype('f')*.05)
  self.b=ctx.buffer(a['vertices'].astype('f').tobytes());self.d=ctx.buffer(reserve=self.b.size,dynamic=True)
  self.t=ctx.buffer(a['triangles'].astype('u2').tobytes())
  self.size=self.b.size+self.d.size+self.t.size
  self.va=ctx.vertex_array(pr,[(self.b,'3f','base'),(self.d,'3f','delta')],self.t,index_element_size=2)
 def step(self,f,slot,visible=True):
  i=(f+slot)%len(self.delta)
  self.logic=(self.state['frames'][i],self.state['joints'][i],self.state['status'][i])
  if not visible:return
  self.d.write(self.delta[i].tobytes())
  pr['slot'].value=(-.75+.5*(slot%4),.75-.5*(slot//4));self.va.render()
 def free(self):
  for i in [self.va,self.b,self.d,self.t]:i.release()
def record(p):
 return b''.join(x.tobytes() for x in p.logic)
cache='--prepared' in sys.argv
label='load-prepared' if cache else 'load'
info={k:ctx.info[k] for k in ('GL_VENDOR','GL_RENDERER','GL_VERSION')}
info['state']={}
for k in sorted(p.name for p in root.iterdir() if p.is_dir()):
 a,b=Person(k,'near'),Person(k,'far')
 for f in range(2*len(a.delta)):
  a.step(f,0);r=record(a);b.step(f,0);assert record(b)==r
  b.step(f,0,False);assert record(b)==r
 info['state'][k]=2*len(a.delta);a.free();b.free()
ctx.finish();rows=[]
for tier in ['near','far']:
 for n in [1,16]:
  group=[Person('Mbase',tier) for i in range(n)]
  if cache:
   tx=clock();pending=Person('MA',tier);ctx.finish()
   info['preload_ms_'+tier+str(n)]=(clock()-tx)/1e6
  for f in range(-20,130):
   swap=f>=120;timer=ctx.query(time=True)
   start=clock()
   if swap:
    if cache:group[0],pending=pending,group[0]
    else:group[0].free();group[0]=Person('MA' if f%2==0 else 'Mbase',tier)
   with timer:
    fbo.clear(.095,.13,.16,1.,depth=1.)
    for i,p in enumerate(group):p.step(f,i)
   sent=clock();ctx.finish();end=clock()
   if f<0:continue
   rows.append(dict(tier=tier,N=n,f=f,swap=swap,cpu_ms=(sent-start)/1e6,gpu_ms=timer.elapsed/1e6,wall_ms=(end-start)/1e6,rss=psutil.Process().memory_info().rss,buffer=sum(p.size for p in group)+(pending.size if cache else 0)))
   if not cache and f==0 and n==16:
    subprocess.run([os.environ['HLFF'],'-v','error','-y','-f','rawvideo','-s','1280x720','-pix_fmt','rgb24','-i','-','-vf','vflip',str(out/'views'/('bench-'+tier+'.png'))],input=fbo.read(),check=True)
  if cache:pending.free()
  for p in group:p.free()
  for swap in [False,True]:
   g=[x for x in rows if x['tier']==tier and x['N']==n and x['swap']==swap]
   info[tier+str(n)+('update' if swap else '')]={k:np.percentile([x[k] for x in g],[50,95,100]).round(5).tolist() for k in ['cpu_ms','gpu_ms','wall_ms','rss','buffer']}
with (out/'data'/(label+'.csv')).open('w',newline='') as file:
 wr=csv.DictWriter(file,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
(out/'data'/(label+'.json')).write_text(json.dumps(info,indent=1))
print(info['GL_RENDERER'])
