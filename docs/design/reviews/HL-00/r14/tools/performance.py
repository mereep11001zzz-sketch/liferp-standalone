"""Controlled OpenGL microbenchmark for r14 baked exteriors.

Use one new process per cell. This is deliberately not a game benchmark.
The timed path imports no anatomy, authoring, Blender or contact-solver code.
"""
from pathlib import Path
from time import perf_counter_ns as tick, process_time_ns as cpu
import argparse, csv, os, sys, hashlib, json, subprocess
import numpy as np
import moderngl as gl
import psutil

KEYS = [1,90,116,158,188,208,276,308,420,444,468,492,544,554,596]
IDS = ['Mbase','Fbase','MA','MB','FA','FB']
SWAPS = [276,308,420,444,468,492,544,554,596,1,90,116,158,188,208]
WIDTH, HEIGHT = 1280,720
VS = """#version 330
in vec3 base;
in vec3 delta;
out vec3 p;
uniform vec2 slot;
void main(){
  p=base+delta;
  gl_Position=vec4(slot+vec2(p.x*.000270,p.z*.000480-.445),p.y*.00087,1.);
}"""
FS = """#version 330
in vec3 p;
out vec4 color;
void main(){
 vec3 n=normalize(cross(dFdx(p),dFdy(p)));
 float light=.43+.54*max(0.,dot(n,normalize(vec3(-.3,-.72,.57))));
 color=vec4(vec3(.92,.91,.89)*light,1.);
}"""
def digest(*chunks):
    h=hashlib.sha256()
    for b in chunks:h.update(b)
    return h.hexdigest()
def unpack(file):
    with np.load(file,allow_pickle=False) as data:return dict(data)
def put(file,data):
    file.write_text(json.dumps(data,indent=1,ensure_ascii=False)+'\n',encoding='utf8')
def read(file):
    return json.loads(file.read_text(encoding='utf-8-sig'))
def table(file,rows):
    with file.open('w',newline='',encoding='utf8') as h:
        wr=csv.DictWriter(h,fieldnames=list(rows[0]))
        wr.writeheader();wr.writerows(rows)
def process_memory():
    m=psutil.Process().memory_info()
    return m.rss,getattr(m,'peak_wset',None)

class Source:
    def __init__(self,d,tier):
        self.key=d.name
        body=unpack(d/(tier+'.npz'));state=unpack(d/'state.npz')
        assert set(body)=={'vertices','triangles','delta'}
        assert set(state)=={'frames','joints','landmarks','fields','status'}
        order=[list(state['frames']).index(k) for k in KEYS]
        self.base=np.ascontiguousarray(body['vertices'],dtype='f')
        self.tri=np.ascontiguousarray(body['triangles'],dtype='u2')
        self.delta=np.ascontiguousarray(body['delta'][order],dtype='f')*.05
        self.joints=state['joints'][order];self.status=state['status'][order]
        self.fields=list(state['fields'])
        assert self.delta.shape==(len(KEYS),*self.base.shape)
        assert np.isfinite(self.delta).all() and self.tri.max()<len(self.base)
        assert np.isfinite(self.joints).all()
        self.payload_bytes=sum(v.nbytes for v in [self.base,self.tri,self.delta,self.joints,self.status])
    def upload(self,ctx):
        self.b=ctx.buffer(self.base.tobytes());self.t=ctx.buffer(self.tri.tobytes())
        self.gpu_bytes=self.b.size+self.t.size
    def free(self):
        self.b.release();self.t.release()

class Actor:
    def __init__(self,ctx,shader,asset):
        self.shader=shader;self.asset=asset
        self.offset=ctx.buffer(reserve=asset.b.size,dynamic=True)
        self.va=ctx.vertex_array(shader,[(asset.b,'3f','base'),(self.offset,'3f','delta')],asset.t,index_element_size=2)
    def draw(self,i,j):
        self.i=i
        self.logic=(self.asset.joints[i],self.asset.status[i])
        self.offset.write(self.asset.delta[i].tobytes())
        self.shader['slot'].value=((j%3-1)*2/3,.5-(j//3))
        self.va.render()
    def signature(self):
        return digest(self.asset.key.encode(),self.asset.b.read(),self.asset.t.read(),self.offset.read(),*self.logic)
    def free(self):
        self.va.release();self.offset.release()
def warm_capture(fbo,ctx,group,k):
    fbo.clear(.095,.13,.16,1.,depth=1.)
    for j,a in enumerate(group):a.draw((k+j)%len(KEYS),j)
    ctx.finish()
def pixels(fbo,n):
    out=[]
    for i in range(n):
        x0=WIDTH*(i%3)//3;x1=WIDTH*(i%3+1)//3
        out.append(digest(fbo.read(viewport=(x0,HEIGHT//2*(1-i//3),x1-x0,HEIGHT//2))))
    return out

def run_cell(root,dest,tier,flow,n,mode):
    ctx=gl.create_standalone_context(require=330)
    fbo=ctx.simple_framebuffer((WIDTH,HEIGHT));fbo.use();ctx.enable(gl.DEPTH_TEST)
    shader=ctx.program(vertex_shader=VS,fragment_shader=FS)
    fbo.clear();ctx.finish()
    platform={k:ctx.info[k] for k in ('GL_VENDOR','GL_RENDERER','GL_VERSION')}
    tag='-'.join((tier,str(n),flow,mode));records=[];checks=[]
    people=IDS[:n] if flow=='varied' else [IDS[0]]*n
    rss0,_=process_memory()
    for f in range(-21,120+len(SWAPS)):
        first=f==-21;change=f>=120
        if change:
            k=KEYS.index(SWAPS[f-120])
            warm_capture(fbo,ctx,group,k)
            previous=[a.signature() for a in group]
            old_pixels=pixels(fbo,n)
            change_to='MA' if group[0].asset.key=='Mbase' else 'Mbase'
        else:k=max(0,f)%len(KEYS)
        timer=ctx.query(time=True)
        new={}
        t0=tick();tc=cpu()
        if first:
            new={key:Source(root/key,tier) for key in dict.fromkeys(people)}
        elif change and mode=='sync':
            new[change_to]=Source(root/change_to,tier)
        loaded=tick()
        with timer:
            for a in new.values():a.upload(ctx)
            if first:
                group=[Actor(ctx,shader,new[key]) for key in people]
            elif change:
                if mode=='prepared':
                    group[0],pending=pending,group[0]
                else:
                    prior=group[0];prior.free()
                    if not any(a.asset is prior.asset for a in group[1:]):prior.asset.free()
                    group[0]=Actor(ctx,shader,new[change_to])
                    del prior
            fbo.clear(.095,.13,.16,1.,depth=1.)
            for j,a in enumerate(group):a.draw((k+j)%len(KEYS),j)
        sent=tick();ctx.finish();stop=tick();tc1=cpu()
        if not first and f<0:continue
        gpu_ms=timer.elapsed*1e-6
        rss,peak=process_memory()
        live=group+([pending] if mode=='prepared' and not first else [])
        unique=set(o.asset for o in live)
        meta=dict(tier=tier,N=n,flow=flow,method=mode)
        records.append(dict(**meta,phase='initial' if first else 'swap' if change else 'steady',i=f,frame=KEYS[k],id0=group[0].asset.key,
            decode_ms=(loaded-t0)*1e-6,submit_ms=(sent-t0)*1e-6,cpu_process_ms=(tc1-tc)*1e-6,gpu_ms=gpu_ms,wall_ms=(stop-t0)*1e-6,
            rss_B=rss,peak_process_B=peak,assets=len(unique),payload_B=sum(a.payload_bytes for a in unique),
            buffers_B=sum(a.gpu_bytes for a in unique)+sum(o.offset.size for o in live)))
        if first:
            preload=None
            if mode=='prepared':
                p0=tick();a=Source(root/'MA',tier);a.upload(ctx)
                pending=Actor(ctx,shader,a);ctx.finish()
                preload=(tick()-p0)*1e-6
        if f==0 and n==6 and mode=='sync' and os.environ.get('HLFF'):
            subprocess.run([os.environ['HLFF'],'-loglevel','error','-y','-f','rawvideo','-s','1280x720','-pix_fmt','rgb24',
                '-i','-','-vf','vflip',str(dest/(tier+'-'+flow+'.png'))],input=fbo.read(),check=True)
        if change:
            after=[a.signature() for a in group]
            new_pixels=pixels(fbo,n)
            asset=group[0].asset
            expected=digest(change_to.encode(),asset.base,asset.tri,asset.delta[k],asset.joints[k],asset.status[k])
            assert after[0]==expected and after[0]!=previous[0]
            assert after[1:]==previous[1:] and old_pixels[1:]==new_pixels[1:]
            # Keep only small validation counters. Source reread and proximity are done after timing in the parent process.
            checks.append(dict(**meta,frame=KEYS[k],new=asset.key,gpu_sha=after[0],changed=old_pixels[0]!=new_pixels[0],others=n-1))
        # Drop references used for measurement before any further replacement.
        del unique,live
    return dict(tag=tag,driver=platform,base_RSS_B=rss0,preload_ms=preload,records=records,checks=checks)

def pad_gap(asset,idx,hand,ball):
    # Closest sampled regions on actual runtime triangles. y is the cylinder axis.
    v=asset.base+asset.delta[idx];t=asset.tri.astype('i')
    c=np.array(hand['point']);d=v-c
    m=np.linalg.norm(d,axis=1)<(28 if ball else 55)
    tri=t[m[t].all(1)]
    b,c1=np.triu_indices(25);c1=c1-b;coeff=np.stack([b,c1,24-b-c1],1)/24.
    samples=coeff@d[tri]
    radius=7 if ball else 17
    gap=np.linalg.norm(samples,axis=2)-radius if ball else np.maximum(np.linalg.norm(samples[:,:,[0,2]],axis=2)-17,abs(samples[:,:,1])-42)
    # Both swapped assets are male. Their local hand scale is 1.0.
    wrist=asset.joints[0][4 if hand['side']==1 else 5]
    local=asset.base-wrist
    part=(local[:,2]<(-122 if ball else -112))&(local[:,1]>-46)
    ids=part[tri].sum(1)>=2
    return [float(gap[keep].min(initial=999.)) for keep in (ids,~ids)]

def check_all(root,data,checks):
    lod={(r['person'],r['tier'],int(r['frame'])):r for r in csv.DictReader((data/'lod.csv').open(encoding='utf-8-sig'))}
    for level in ['near','far']:
        for name in ['MA','Mbase']:
            obj=Source(root/name,level)
            trace=read(data/(name+'-trace.json'))
            for row in checks:
                if row['tier']!=level or row['new']!=name:continue
                f=row['frame'];i=KEYS.index(f);v=obj.base+obj.delta[i]
                assert digest(name.encode(),obj.base,obj.tri,obj.delta[i],obj.joints[i],obj.status[i])==row['gpu_sha']
                info=lod[(name,level,f)]
                state=dict(zip(obj.fields,obj.status[i]))
                row['sole']=float(v[:,2].min())
                row['collisions']=int(info['selfHits'])+int(info['objectHits'])
                row.update(chair='',min_pad='',max_pad='')
                ok=(row['collisions']==0 and -.2<=row['sole']<=.5)
                if f in [544,554]:
                    inside=(v[:,1]>=80)&(v[:,1]<=510)&(abs(v[:,0])<=270)&(obj.base[:,2]>620)
                    row['chair']=float(v[inside,2].min(initial=999.)-405.)
                    ok=ok and -.2<=row['chair']<=.5 and state['contact']>0
                if f in [276,308]:
                    pads=sum([pad_gap(obj,i,h,f==276) for h in trace[str(f)]],[])
                    row['min_pad']=min(pads);row['max_pad']=max(pads)
                    ok=ok and 0<=min(pads)<=max(pads)<=.35 and 0<=state['minPad']<=state['maxPad']<=.35
                row['contact_ok']=bool(ok)

def main():
    ap=argparse.ArgumentParser()
    base=Path(os.environ.get('HL13',Path(__file__).resolve().parents[1]))
    ap.add_argument('--root',type=Path,default=base)
    ap.add_argument('--dest',type=Path)
    ap.add_argument('--cell',nargs=4)
    a=ap.parse_args();root=a.root.resolve();dest=a.dest.resolve() if a.dest else root/'performance'
    dest.mkdir(exist_ok=True,parents=True)
    if a.cell:
        tier,flow,n,mode=a.cell
        result=run_cell(root/'runtime',dest,tier,flow,int(n),mode)
        print(json.dumps(result,separators=(',',':')))
        return
    records=[];checks=[];report={}
    for tier in ['near','far']:
        for n in [1,6]:
            for flow in ['shared','varied']:
                for mode in ['sync','prepared']:
                    run=subprocess.run([sys.executable,str(Path(__file__).resolve()),'--root',str(root),'--dest',str(dest),
                        '--cell',tier,flow,str(n),mode],capture_output=True,text=True,encoding='utf8')
                    if run.returncode:raise RuntimeError(run.stderr[-1800:])
                    cell=json.loads(run.stdout.strip().splitlines()[-1])
                    records.extend(cell.pop('records'));checks.extend(cell.pop('checks'))
                    report[cell.pop('tag')]=cell
                    print(tier,n,flow,mode,flush=True)
    table(dest/'frames.csv',records)
    check_all(root/'runtime',root/'data',checks)
    table(dest/'contacts.csv',checks)
    summary=[]
    for tag,cell in report.items():
        tier,n,flow,mode=tag.split('-')
        for phase in ('initial','steady','swap'):
            sub=[r for r in records if (r['tier'],r['N'],r['flow'],r['method'],r['phase'])==(tier,int(n),flow,mode,phase)]
            case=dict(test=tag,phase=phase,count=len(sub),preload_ms=cell['preload_ms'])
            for key in ['submit_ms','gpu_ms','wall_ms','cpu_process_ms']:
                for q,t in [(50,'median'),(95,'p95'),(100,'max')]:
                    case[key+'_'+t]=float(np.percentile([row[key] for row in sub],q))
            for key in ['rss_B','buffers_B','peak_process_B','payload_B']:
                case[key]=max((row[key] for row in sub if row[key]!=None),default=None)
            case['over_16_67']=sum(r['wall_ms']>16.67 for r in sub)
            summary.append(case)
    table(dest/'summary.csv',summary)
    put(dest/'settings.json',dict(width=WIDTH,height=HEIGHT,keys=KEYS,swap=SWAPS,ids=IDS,warmup=20,steady=120,
        trials=report,contacts=len(checks),failed_contacts=sum(not r['contact_ok'] for r in checks),
        unaffected_checks=sum(r['others'] for r in checks),different_output=sum(r['changed'] for r in checks)))
    print('contacts',len(checks),'flagged',sum(not r['contact_ok'] for r in checks))

if __name__=='__main__':main()
