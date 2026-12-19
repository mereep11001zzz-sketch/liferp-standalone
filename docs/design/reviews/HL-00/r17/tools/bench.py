"""Offscreen, synchronized render test. Separate process per cohort."""
from pathlib import Path
import numpy as np,time,json,moderngl as gl,psutil,sys,platform
out=Path(__file__).resolve().parent.parent
proc=psutil.Process();a=sys.argv[1];now=time.perf_counter
ctx=gl.create_standalone_context(require=330)
fb=ctx.simple_framebuffer((1280,720));fb.use();ctx.enable(gl.DEPTH_TEST)
shader=ctx.program(vertex_shader="""#version 330
in vec3 v;uniform float shift;
void main(){gl_Position=vec4(v.x/1900.+shift,v.z/1070.-.89,v.y/1700.,1.);}""",fragment_shader="""#version 330
out vec4 c;
void main(){c=vec4(.7,.7,.7,1.);}""")
def load(s):
 g=dict(np.load(out/'exports'/(s+'-near.npz')))
 return [np.concatenate([g['v'+str(i)],g['o'+str(i)]]).astype('f') for i in g['f']],np.vstack([g['t'],g['oralT']+len(g['v0'])]).astype('i')
def inst(p):
 v,t=p;b=ctx.buffer(v[0]);ibo=ctx.buffer(t)
 return v,b,ctx.vertex_array(shader,[(b,'3f','v')],ibo)
def draw(i):
 fb.clear(.05,.05,.05,depth=1)
 for j,(v,b,m) in enumerate(items):
  b.write(v[i]);shader['shift'].value=(j-.5*(len(items)-1))*.91;m.render()
 ctx.finish()
def report(vals):
 return [round(float(np.mean(vals)),4),round(float(np.percentile(vals,95)),4),round(max(vals),4)]
t=now();pool={k:load(k) for k in set(a)}
items=[inst(pool[k]) for k in a];draw(0);loadms=1000*(now()-t)
wall=[];gpu=[];cpu=[]
for i in range(100):
 q=ctx.query(time=True);p=time.process_time();t=now()
 with q:draw(i%15)
 wall.append((now()-t)*1000);cpu.append((time.process_time()-p)*1000);gpu.append(q.elapsed/1e6)
other=items[-1][1].read() if len(a)>1 else None
updates=[]
for i in range(6):
 t=now();items[0]=inst(load('F' if i%2==0 else 'M'));draw(9);updates.append(1000*(now()-t))
 assert len(items)==1 or other==items[1][1].read()
 assert abs(items[0][0][9][:,2].min())<=1
cached=[]
swaps=[inst(load(s)) for s in 'FM']
for i in range(6):
 t=now();items[0]=swaps[i%2];draw(9);cached.append(1000*(now()-t))
 assert len(a)==1 or other==items[1][1].read()
 assert abs(items[0][0][9][:,2].min())<=1
stats=dict(cached_ms=cached,id=a,device=ctx.info['GL_RENDERER'],cpu=platform.processor(),initial_ms=loadms,wall_ms=report(wall),process_ms=report(cpu),gpu_ms=report(gpu),update_ms=updates,peak_process_bytes=proc.memory_info().peak_wset,otherBufferUnchanged=len(a)>1)
print(stats);(out/'data'/('bench-'+a+'.json')).write_text(json.dumps(stats,indent=1))
